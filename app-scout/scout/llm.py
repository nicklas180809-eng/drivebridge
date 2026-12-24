"""Dünne Schicht über der Claude API: Recherche mit Websuche + strukturierte Ausgaben.

Alle Aufrufe laufen über den asynchronen Client, begrenzt durch ein Semaphore,
damit viele kleine Agenten parallel arbeiten, ohne Rate-Limits zu sprengen.
"""

from __future__ import annotations

import asyncio
import random
import typing
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, TypeVar

import anthropic
from pydantic import BaseModel

from . import config

T = TypeVar("T", bound=BaseModel)

MAX_PAUSE_RESUMES = 6


@dataclass
class ResearchResult:
    text: str
    sources: list[str] = field(default_factory=list)


@dataclass
class Usage:
    input_tokens: dict[str, int] = field(default_factory=lambda: defaultdict(int))
    output_tokens: dict[str, int] = field(default_factory=lambda: defaultdict(int))
    web_searches: int = 0
    calls: dict[str, int] = field(default_factory=lambda: defaultdict(int))

    def add(self, model: str, usage: Any) -> None:
        if usage is None:
            return
        self.calls[model] += 1
        self.input_tokens[model] += (
            (getattr(usage, "input_tokens", 0) or 0)
            + (getattr(usage, "cache_read_input_tokens", 0) or 0)
            + (getattr(usage, "cache_creation_input_tokens", 0) or 0)
        )
        self.output_tokens[model] += getattr(usage, "output_tokens", 0) or 0
        stu = getattr(usage, "server_tool_use", None)
        self.web_searches += (getattr(stu, "web_search_requests", 0) or 0) if stu else 0

    def cost_usd(self) -> float:
        total = self.web_searches * config.WEB_SEARCH_USD_PER_REQUEST
        for model, tok in self.input_tokens.items():
            pin, pout = config.PRICES.get(model, (4.0, 20.0))
            total += tok / 1e6 * pin + self.output_tokens[model] / 1e6 * pout
        return total

    def summary(self) -> str:
        lines = [f"  {m}: {self.calls[m]} Aufrufe, {self.input_tokens[m]:,} in / "
                 f"{self.output_tokens[m]:,} out" for m in sorted(self.calls)]
        lines.append(f"  Websuchen: {self.web_searches}")
        lines.append(f"  Geschätzte Kosten: ~{self.cost_usd():.2f} USD")
        return "\n".join(lines)


class RefusalError(RuntimeError):
    pass


class LLM:
    """Echte Claude-API-Anbindung."""

    def __init__(self, concurrency: int = 6, log=print):
        self.client = anthropic.AsyncAnthropic(max_retries=4, timeout=900)
        self.sem = asyncio.Semaphore(concurrency)
        self.usage = Usage()
        self.log = log

    # -- interne Hilfen -------------------------------------------------------
    def _extra(self, model: str) -> dict[str, Any]:
        if model in config.FALLBACK_MODELS:
            return {"betas": [config.FALLBACK_BETA], "fallbacks": "default"}
        return {}

    @staticmethod
    def _check(resp: Any, label: str) -> None:
        if resp.stop_reason == "refusal":
            details = getattr(resp, "stop_details", None)
            raise RefusalError(f"{label}: Anfrage abgelehnt ({getattr(details, 'category', None)})")

    # -- Recherche-Agent mit Websuche ----------------------------------------
    async def research(
        self,
        *,
        label: str,
        model: str,
        system: str,
        prompt: str,
        max_searches: int,
        effort: str = "medium",
    ) -> ResearchResult:
        tools = [
            {"type": "web_search_20260318", "name": "web_search", "max_uses": max_searches},
            {"type": "web_fetch_20260318", "name": "web_fetch", "max_uses": max(2, max_searches // 2)},
        ]
        messages: list[dict[str, Any]] = [{"role": "user", "content": prompt}]
        container_id: str | None = None
        async with self.sem:
            self.log(f"    → {label} ({model})")
            for _ in range(MAX_PAUSE_RESUMES + 1):
                kwargs: dict[str, Any] = dict(
                    model=model,
                    max_tokens=16000,
                    system=system,
                    messages=messages,
                    tools=tools,
                    output_config={"effort": effort},
                    **self._extra(model),
                )
                if container_id:
                    kwargs["container"] = container_id
                resp = await self.client.beta.messages.create(**kwargs)
                self.usage.add(model, resp.usage)
                if getattr(resp, "container", None) is not None:
                    container_id = resp.container.id
                if resp.stop_reason != "pause_turn":
                    break
                messages.append({"role": "assistant", "content": resp.content})
            else:
                self.log(f"    ! {label}: Recherche nach {MAX_PAUSE_RESUMES} Fortsetzungen abgebrochen")
            self._check(resp, label)

        # Alle Antworten (inkl. pausierter) einsammeln
        all_blocks = [b for m in messages[1:] for b in m["content"]] + list(resp.content)
        texts: list[str] = []
        sources: list[str] = []
        for block in all_blocks:
            btype = getattr(block, "type", None)
            if btype == "text":
                texts.append(block.text)
                for c in getattr(block, "citations", None) or []:
                    url = getattr(c, "url", None)
                    if url:
                        sources.append(url)
            elif btype == "web_search_tool_result" and isinstance(block.content, list):
                sources.extend(r.url for r in block.content if getattr(r, "url", None))
        return ResearchResult(text="".join(texts).strip(), sources=list(dict.fromkeys(sources)))

    # -- Strukturierte Ausgabe -----------------------------------------------
    async def structured(
        self,
        *,
        label: str,
        model: str,
        system: str,
        prompt: str,
        schema: type[T],
        effort: str = "medium",
    ) -> T:
        async with self.sem:
            self.log(f"    → {label} ({model})")
            resp = await self.client.beta.messages.parse(
                model=model,
                max_tokens=32000,
                system=system,
                messages=[{"role": "user", "content": prompt}],
                output_format=schema,
                output_config={"effort": effort},
                **self._extra(model),
            )
            self.usage.add(model, resp.usage)
            self._check(resp, label)
            if resp.parsed_output is None:
                raise RuntimeError(f"{label}: keine gültige strukturierte Ausgabe (stop={resp.stop_reason})")
            return resp.parsed_output

    # -- Freitext (Endbericht) -----------------------------------------------
    async def write(self, *, label: str, model: str, system: str, prompt: str, effort: str = "high") -> str:
        async with self.sem:
            self.log(f"    → {label} ({model})")
            async with self.client.beta.messages.stream(
                model=model,
                max_tokens=64000,
                system=system,
                messages=[{"role": "user", "content": prompt}],
                output_config={"effort": effort},
                **self._extra(model),
            ) as stream:
                resp = await stream.get_final_message()
            self.usage.add(model, resp.usage)
            self._check(resp, label)
            return "".join(b.text for b in resp.content if b.type == "text").strip()


# ---------------------------------------------------------------------------
# Offline-Modus: gleiche Schnittstelle, erfundene Daten. Zum Testen der Pipeline
# ohne API-Key und ohne Kosten (python -m scout --dry-run).
# ---------------------------------------------------------------------------
class FakeLLM:
    def __init__(self, concurrency: int = 6, log=print):
        self.usage = Usage()
        self.log = log
        self._n = 0

    async def research(self, *, label: str, model: str, **_: Any) -> ResearchResult:
        self.log(f"    → [dry-run] {label} ({model})")
        await asyncio.sleep(0.01)
        return ResearchResult(text=f"Recherche-Notizen für {label}.", sources=["https://example.com"])

    async def structured(self, *, label: str, model: str, schema: type[T], **_: Any) -> T:
        self.log(f"    → [dry-run] {label} ({model})")
        await asyncio.sleep(0.01)
        return self._fake(schema)

    async def write(self, *, label: str, model: str, **_: Any) -> str:
        self.log(f"    → [dry-run] {label} ({model})")
        return "# Dry-Run-Bericht\n\n(Hier stünde der Endbericht.)"

    def _fake(self, tp: Any) -> Any:
        origin = typing.get_origin(tp)
        if isinstance(tp, type) and issubclass(tp, BaseModel):
            return tp(**{n: self._fake(f.annotation) for n, f in tp.model_fields.items()})
        if origin is list:
            (inner,) = typing.get_args(tp)
            return [self._fake(inner) for _ in range(3)]
        if origin is typing.Literal:
            return random.choice(typing.get_args(tp))
        if tp is int:
            return random.randint(3, 9)
        if tp is bool:
            return True
        self._n += 1
        return f"Idee {self._n}"
