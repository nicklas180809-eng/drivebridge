"""Werkzeuge für den Ideen-Trichter (/app-trichter). Nur Standardbibliothek, keine KI-Tokens.

Nutzung:
  python3 scripts/trichter.py merge   runs/<ordner> [--batch 40]
      1_breit/*.json zusammenführen, Dubletten und bereits geprüfte Ideen (Archiv) entfernen,
      Triage-Pakete nach 2_triage_aufgaben/ schreiben.
  python3 scripts/trichter.py triage  runs/<ordner> [--top 15] [--batch 3]
      2_triage/*.json auswerten, 2_triage.md schreiben, die besten N als Schnellcheck-Pakete
      nach 3_check_aufgaben/ legen.
  python3 scripts/trichter.py check   runs/<ordner> [--top 4]
      3_check/*.json auswerten, 3_check.md schreiben und aus den besten N 2_shortlist.md
      erzeugen (Format wie bei /app-scout, damit Tiefenrecherche, score.py usw. passen).
  python3 scripts/trichter.py archive runs/<ordner> [runs/<ordner> ...]
      Alle Kandidaten eines Laufs mit ihrer letzten Stufe in runs/ideen_archiv.jsonl eintragen.
      Funktioniert auch für ältere /app-scout-Läufe (1_scouts/).
  python3 scripts/trichter.py status  runs/<ordner>
      Zeigt, welche Stufe als Nächstes offen ist.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIV = ROOT / "runs" / "ideen_archiv.jsonl"

# Triage-Kriterien (je 1–5) und Gewichte; Summe der Gewichte = 1.
TRIAGE_WEIGHTS = {
    "vorbild_beleg": 0.20,     # Wie stark ist die Traktion im Ausland belegt?
    "de_luecke": 0.25,         # Wie wahrscheinlich fehlt eine starke DE-Lösung (inkl. Gratis-Angebote)?
    "de_besonderheit": 0.15,   # Braucht es deutsche Besonderheiten, die globale Klone nicht liefern?
    "solo_baubar": 0.15,       # MVP mit KI-Coding in wenigen Wochen?
    "organisch": 0.15,         # Wachstum über TikTok/SEO/Mundpropaganda ohne Budget?
    "zahlung": 0.10,           # Zahlungsbereitschaft?
}
KILL_FLAGS = ("regulierung_hart", "hardware_noetig", "marktplatz_henne_ei", "starke_de_konkurrenz")
SIMILARITY = 0.88  # Namensähnlichkeit, ab der zwei Kandidaten als Dublette gelten


# ---------- Hilfsfunktionen ----------

def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.lower())
    text = text.replace("ß", "ss")
    text = "".join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r"\(.*?\)", "", text)
    text = re.sub(r"[^a-z0-9]+", "-", text).strip("-")
    return "-".join(text.split("-")[:5]) or "idee"


def norm(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", unicodedata.normalize("NFKD", text.lower()))


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as e:
        print(f"! {path.name} übersprungen: {e}")
        return None


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


def load_archiv() -> list[dict]:
    if not ARCHIV.exists():
        return []
    out = []
    for line in ARCHIV.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return out


def vorbilder(c: dict) -> list[str]:
    v = c.get("vorbild") or c.get("original_apps") or []
    return [v] if isinstance(v, str) else list(v)


# Schlagwort-Abgleich: erkennt umbenannte Dubletten ("Co-Parenting-Organizer" ≈ "Umgangsplaner – Co-Parenting …")
STOPWORDS = set("""app apps fur mit und oder der die das den dem des ein eine einer eines einen auf aus bei von zum zur
ohne nach ueber uber sich ihre ihren seine nutzer menschen leute wollen brauchen haben fehlt fehlen einfach schnell
besser taglich digital digitale digitaler deutsch deutsche deutschen deutschland online mobile tool tools plattform
helfen hilft helfer keine kein nicht viele mehr wenig werden wird sind ist alle eigene eigenen tracker tracking scan
scanner privat listing trustmrr verifiziert schwach top
trainer check checker rechner planer planner assistent generator erinnerung organizer manager""".split())
SYNONYME = {"coparent": "umgang", "horosk": "astrol", "sternz": "astrol", "workou": "fitnes", "traini": "fitnes",
            "medita": "achtsa", "journa": "tagebu", "habit": "gewohn", "habits": "gewohn"}
KW_MIN_TREFFER, KW_MIN_ANTEIL = 3, 0.4


def stichworte(c: dict) -> set[str]:
    txt = " ".join([c.get("name", ""), " ".join(vorbilder(c)), c.get("problem", "")])
    txt = unicodedata.normalize("NFKD", txt.lower()).replace("ß", "ss").replace("co-parent", "coparent")
    txt = "".join(ch for ch in txt if not unicodedata.combining(ch))
    out = set()
    for w in re.findall(r"[a-z0-9]+", txt):
        if len(w) >= 4 and w not in STOPWORDS:
            out.add(SYNONYME.get(w[:6], w[:6]))
    return out


def is_duplicate(c: dict, others: list[dict]) -> dict | None:
    name = norm(c.get("name", ""))
    vb = {norm(x) for x in vorbilder(c) if x}
    kw = stichworte(c)
    for o in others:
        kwo = stichworte(o)
        if kw and kwo:
            treffer = len(kw & kwo)
            if treffer >= KW_MIN_TREFFER and treffer / min(len(kw), len(kwo)) >= KW_MIN_ANTEIL:
                return o
        if SequenceMatcher(None, name, norm(o.get("name", ""))).ratio() >= SIMILARITY:
            return o
        # gleiche Vorbild-App + ähnliches Problem → Dublette
        if vb and vb & {norm(x) for x in vorbilder(o) if x}:
            if SequenceMatcher(None, norm(c.get("problem", "")), norm(o.get("problem", ""))).ratio() > 0.5:
                return o
    return None


def unique_slug(base: str, used: set[str]) -> str:
    slug, i = base, 2
    while slug in used:
        slug, i = f"{base}-{i}", i + 1
    used.add(slug)
    return slug


# ---------- merge ----------

def cmd_merge(run: Path, batch: int) -> int:
    files = sorted((run / "1_breit").glob("*.json"))
    if not files:
        print(f"Keine Dateien in {run / '1_breit'}")
        return 1
    archiv = load_archiv()
    kandidaten, dubletten, bekannt, used = [], 0, [], set()
    roh = 0
    for f in files:
        data = load_json(f)
        if not isinstance(data, list):
            continue
        for c in data:
            if not isinstance(c, dict) or not c.get("name"):
                continue
            roh += 1
            c["quelle"] = f.stem
            hit = is_duplicate(c, archiv)
            if hit:
                bekannt.append(f"{c['name']} ≈ {hit.get('name')} ({hit.get('stufe', '?')})")
                continue
            dup = is_duplicate(c, kandidaten)
            if dup:
                dubletten += 1
                dup.setdefault("auch_gefunden_von", []).append(f.stem)
                continue
            c["id"] = unique_slug(slugify(c["name"]), used)
            kandidaten.append(c)

    write_json(run / "2_kandidaten.json", kandidaten)
    out = run / "2_triage_aufgaben"
    for old in out.glob("*.json"):
        old.unlink()
    felder = ("id", "name", "vorbild", "land", "problem", "modell", "beleg", "de_anker", "de_hinweis")
    for i in range(0, len(kandidaten), batch):
        paket = [{k: c.get(k) for k in felder if c.get(k)} for c in kandidaten[i:i + batch]]
        write_json(out / f"paket_{i // batch + 1:02d}.json", paket)
    n_pakete = (len(kandidaten) + batch - 1) // batch
    print(f"Roh: {roh} | Dubletten: {dubletten} | schon im Archiv: {len(bekannt)} | neu: {len(kandidaten)}")
    print(f"Triage-Pakete: {n_pakete} à ≤{batch} in {out}")
    if bekannt:
        print("Im Archiv (übersprungen): " + "; ".join(bekannt[:15]) + (" …" if len(bekannt) > 15 else ""))
    return 0


# ---------- triage ----------

def triage_score(t: dict) -> float:
    s = 0.0
    for k, w in TRIAGE_WEIGHTS.items():
        try:
            s += max(1, min(5, int(t.get(k, 1)))) * w
        except (TypeError, ValueError):
            s += w
    return round(s, 2)


def kills(t: dict) -> list[str]:
    return [k for k in KILL_FLAGS if t.get(k) is True]


def load_triage(run: Path) -> dict[str, dict]:
    res = {}
    for f in sorted((run / "2_triage").glob("*.json")):
        data = load_json(f)
        for t in data if isinstance(data, list) else []:
            if isinstance(t, dict) and t.get("id"):
                res[t["id"]] = t
    return res


def cmd_triage(run: Path, top: int, batch: int) -> int:
    kandidaten = {c["id"]: c for c in load_json(run / "2_kandidaten.json") or []}
    tri = load_triage(run)
    fehlend = [i for i in kandidaten if i not in tri]
    if fehlend:
        print(f"Achtung: {len(fehlend)} Kandidaten ohne Triage (fehlende Pakete?): {', '.join(fehlend[:10])}")
    rows = []
    for cid, t in tri.items():
        c = kandidaten.get(cid, {})
        rows.append({"id": cid, "name": c.get("name", cid), "score": triage_score(t),
                     "kills": kills(t), "grund": t.get("grund", ""), "vorbild": vorbilder(c)})
    rows.sort(key=lambda r: (not r["kills"], r["score"]), reverse=True)

    weiter = [r for r in rows if not r["kills"]][:top]
    lines = [f"# Triage – {len(rows)} Kandidaten bewertet, Top {len(weiter)} gehen in den Schnellcheck",
             "", "| # | Idee | Score (1–5) | K.-o. | Grund |", "|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        mark = " ✅" if r in weiter else ""
        lines.append(f"| {i} | {r['name']}{mark} | {r['score']} | {', '.join(r['kills']) or '–'} | {r['grund'][:120]} |")
    (run / "2_triage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    out = run / "3_check_aufgaben"
    for old in out.glob("*.json"):
        old.unlink()
    felder = ("id", "name", "vorbild", "land", "problem", "modell", "beleg", "de_anker", "de_hinweis")
    for i in range(0, len(weiter), batch):
        paket = []
        for r in weiter[i:i + batch]:
            c = kandidaten.get(r["id"], {})
            item = {k: c.get(k) for k in felder if c.get(k)}
            item["triage_grund"] = r["grund"]
            paket.append(item)
        write_json(out / f"paket_{i // batch + 1:02d}.json", paket)
    print(f"{len(rows)} bewertet, {sum(1 for r in rows if r['kills'])} mit K.-o.-Flag.")
    print(f"Top {len(weiter)} → {(len(weiter) + batch - 1) // batch} Schnellcheck-Pakete à ≤{batch}:")
    for r in weiter:
        print(f"  {r['score']}  {r['id']}")
    return 0


# ---------- check ----------

def check_score(t_score: float, ch: dict) -> float:
    s = t_score
    try:
        s -= 0.6 * max(0, min(3, int(ch.get("de_konkurrenz_staerke", 2))))
    except (TypeError, ValueError):
        s -= 1.2
    s += {"ja": 0.3, "teilweise": 0.0, "nein": -0.6}.get(str(ch.get("beleg_bestaetigt", "teilweise")), 0)
    try:
        s += 0.3 * max(0, min(2, int(ch.get("nachfrage_signal", 0))))
    except (TypeError, ValueError):
        pass
    return round(s, 2)


def cmd_check(run: Path, top: int) -> int:
    kandidaten = {c["id"]: c for c in load_json(run / "2_kandidaten.json") or []}
    tri = load_triage(run)
    checks = {}
    for f in sorted((run / "3_check").glob("*.json")):
        data = load_json(f)
        for ch in data if isinstance(data, list) else []:
            if isinstance(ch, dict) and ch.get("id"):
                checks[ch["id"]] = ch
    if not checks:
        print(f"Keine Ergebnisse in {run / '3_check'}")
        return 1
    rows = []
    for cid, ch in checks.items():
        rows.append({"id": cid, "ch": ch, "c": kandidaten.get(cid, {"name": cid}),
                     "score": check_score(triage_score(tri.get(cid, {})), ch),
                     "weiter": str(ch.get("urteil", "")).lower() == "weiter"})
    rows.sort(key=lambda r: (r["weiter"], r["score"]), reverse=True)
    final = [r for r in rows if r["weiter"]][:top]

    lines = [f"# Schnellcheck – {len(rows)} geprüft, {len(final)} gehen in die Tiefenrecherche", "",
             "| # | Idee | Score | Urteil | DE-Konkurrenz | Grund |", "|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        ch = r["ch"]
        konk = ", ".join(ch.get("de_konkurrenz", [])[:3]) if isinstance(ch.get("de_konkurrenz"), list) else ""
        lines.append(f"| {i} | {r['c'].get('name', r['id'])}{' ✅' if r in final else ''} | {r['score']} | "
                     f"{ch.get('urteil', '?')} | {konk[:80]} | {str(ch.get('grund', ''))[:120]} |")
    (run / "3_check.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    sl = ["# Shortlist (automatisch aus dem Trichter)", ""]
    for r in final:
        c, ch = r["c"], r["ch"]
        sl += [f"### {r['id']}",
               f"**{c.get('name')}** – {c.get('problem', '')}",
               f"- Vorbild: {', '.join(vorbilder(c))} ({c.get('land', '?')}); Beleg: {c.get('beleg', '–')}",
               f"- Modell: {c.get('modell', '–')}",
               f"- DE-Konkurrenz laut Schnellcheck: {', '.join(ch.get('de_konkurrenz', []) or ['keine gefunden'])}",
               f"- Deutscher Ansatz / Lücke: {ch.get('luecke', '–')}",
               f"- Trichter-Score: {r['score']}; Begründung: {ch.get('grund', '')}", ""]
    sl += ["## Im Schnellcheck gestoppt", ""]
    sl += [f"- {r['c'].get('name', r['id'])}: {r['ch'].get('grund', '')}" for r in rows if not r["weiter"]]
    (run / "2_shortlist.md").write_text("\n".join(sl) + "\n", encoding="utf-8")
    for d in ("3_recherche", "4_scorecards", "5_red_team"):
        (run / d).mkdir(exist_ok=True)
    print(f"{len(rows)} geprüft, {sum(r['weiter'] for r in rows)} mit Urteil 'weiter'.")
    print(f"Tiefenrecherche für {len(final)}: " + ", ".join(r["id"] for r in final))
    return 0


# ---------- archive ----------

def run_candidates(run: Path) -> list[dict]:
    if (run / "2_kandidaten.json").exists():
        return load_json(run / "2_kandidaten.json") or []
    out = []
    for f in sorted((run / "1_scouts").glob("*.json")):
        data = load_json(f)
        out += [c for c in data if isinstance(c, dict)] if isinstance(data, list) else []
    return out


def cmd_archive(runs: list[Path]) -> int:
    archiv = load_archiv()
    neu = 0
    with ARCHIV.open("a", encoding="utf-8") as fh:
        for run in runs:
            tri = load_triage(run)
            checks = {}
            for f in (run / "3_check").glob("*.json"):
                for ch in load_json(f) or []:
                    if isinstance(ch, dict):
                        checks[ch.get("id")] = ch
            shortlist = (run / "2_shortlist.md").read_text(encoding="utf-8") if (run / "2_shortlist.md").exists() else ""
            slugs_tief = {p.stem: p for p in (run / "4_scorecards").glob("*.json")}
            red = {p.stem: (load_json(p) or {}).get("verdict") for p in (run / "5_red_team").glob("*.json")}
            for c in run_candidates(run):
                if not c.get("name") or is_duplicate(c, archiv):
                    continue
                cid = c.get("id") or slugify(c["name"])
                stufe, urteil = "breitensuche", ""
                if cid in tri:
                    stufe, urteil = "triage", f"{triage_score(tri[cid])}"
                if cid in checks:
                    stufe, urteil = "schnellcheck", checks[cid].get("urteil", "")
                entry = {"name": c["name"], "vorbild": vorbilder(c), "problem": c.get("problem", ""),
                         "lauf": run.name, "stufe": stufe, "urteil": urteil}
                archiv.append(entry)
                fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
                neu += 1
            # Ideen aus Tiefenrecherche/Red Team (Slugs der Shortlist) zusätzlich erfassen
            for slug in set(slugs_tief) | set(red):
                m = re.search(rf"###\s+{re.escape(slug)}\s*\n(.+)", shortlist)
                name = slug
                if m:
                    title = re.sub(r"[*#]", "", m.group(1))
                    name = re.split(r"\.\s| – |:\s|\(", title)[0].strip()[:60] or slug
                entry = {"name": name, "slug": slug, "vorbild": [], "problem": "", "lauf": run.name,
                         "stufe": "red_team" if slug in red else "tiefenrecherche", "urteil": red.get(slug, "")}
                if not is_duplicate(entry, archiv):
                    archiv.append(entry)
                    fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
                    neu += 1
    print(f"{neu} Ideen neu im Archiv, insgesamt {len(archiv)} ({ARCHIV.relative_to(ROOT)})")
    return 0


# ---------- status ----------

def cmd_status(run: Path) -> int:
    def n(p: str) -> int:
        return len(list((run / p).glob("*.json"))) if (run / p).exists() else 0
    steps = [
        ("1 Breitensuche", n("1_breit") > 0, f"{n('1_breit')} Scout-Dateien"),
        ("2a merge", (run / "2_kandidaten.json").exists(), f"{n('2_triage_aufgaben')} Triage-Pakete"),
        ("2b Triage", n("2_triage") >= max(1, n("2_triage_aufgaben")), f"{n('2_triage')}/{n('2_triage_aufgaben')} Pakete"),
        ("2c Auswahl", (run / "2_triage.md").exists(), ""),
        ("3 Schnellcheck", n("3_check") >= max(1, n("3_check_aufgaben")), f"{n('3_check')}/{n('3_check_aufgaben')} Pakete"),
        ("3b Shortlist", (run / "3_check.md").exists(), ""),
        ("4 Tiefenrecherche", (run / "3_recherche").exists() and any((run / "3_recherche").iterdir()), ""),
        ("5 Scorecards", n("4_scorecards") > 0, f"{n('4_scorecards')}"),
        ("6 Red Team", n("5_red_team") > 0, f"{n('5_red_team')}"),
        ("7 Bericht", (run / "BERICHT.md").exists(), ""),
    ]
    offen = None
    for name, done, info in steps:
        print(f"{'✔' if done else '·'} {name} {info}")
        if not done and offen is None:
            offen = name
    print(f"Nächste offene Stufe: {offen or 'keine – fertig'}")
    return 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["merge", "triage", "check", "archive", "status"])
    p.add_argument("runs", nargs="+", type=Path)
    p.add_argument("--batch", type=int)
    p.add_argument("--top", type=int)
    a = p.parse_args()
    run = a.runs[0]
    if a.cmd == "merge":
        return cmd_merge(run, a.batch or 40)
    if a.cmd == "triage":
        return cmd_triage(run, a.top or 15, a.batch or 3)
    if a.cmd == "check":
        return cmd_check(run, a.top or 4)
    if a.cmd == "archive":
        return cmd_archive(a.runs)
    return cmd_status(run)


if __name__ == "__main__":
    sys.exit(main())
