"""Zentrale Einstellungen: Modelle, Gewichte, Märkte, Kosten."""

from __future__ import annotations

# --- Modelle pro Ebene -------------------------------------------------------
# Kleine, günstige Modelle machen die vielen Websuchen; die großen Modelle
# denken nur dort, wo Urteilskraft zählt (Filtern, Red-Teaming, Endbericht).
MODEL_WORKER = "claude-haiku-5-5"    # Scouts + Dimensions-Recherche + Extraktion
MODEL_ANALYST = "claude-sonnet-5-5"  # Scorecards pro Idee
MODEL_LEAD = "claude-opus-5-5"       # Shortlist, Red Team, Endbericht

# Modelle, für die serverseitige Fallbacks bei Ablehnungen aktiviert werden.
# (Haiku 5.5 hat keinen serverseitigen Fallback.)
FALLBACK_MODELS = {MODEL_ANALYST, MODEL_LEAD}
FALLBACK_BETA = "server-side-fallback-2026-07-01"

# --- Preise (USD pro 1 Mio. Tokens) für die Kostenschätzung ------------------
PRICES = {
    "claude-haiku-5-5": (0.10, 0.50),
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-opus-5-5": (4.00, 20.00),
}
WEB_SEARCH_USD_PER_REQUEST = 0.01  # 10 $ pro 1.000 Suchen

# --- Bewertungsdimensionen und Gewichte (Summe = 1.0) ------------------------
WEIGHTS = {
    "problem_severity": 0.15,   # Wie fundamental/schmerzhaft ist das Problem?
    "demand_de": 0.17,          # Belegbare Nachfrage in Deutschland
    "competition_gap": 0.15,    # 10 = keine ernsthafte DE-Konkurrenz
    "monetization": 0.15,       # Zahlungsbereitschaft, Preis, wiederkehrender Umsatz
    "vibe_codability": 0.13,    # Als Solo-Gründer mit KI-Coding baubar?
    "organic_growth": 0.15,     # Wachstum ohne Werbebudget (SEO, viral, Communities)
    "regulatory_ease": 0.05,    # 10 = kaum Regulierung (DSGVO, BaFin, MDR …)
    "timing": 0.05,             # Warum jetzt?
}
# Unter diesen Werten gilt eine Idee als K.-o.-gefährdet, egal wie gut der Rest ist.
KNOCKOUT_THRESHOLDS = {"vibe_codability": 4, "regulatory_ease": 3, "organic_growth": 3}

# --- Scout-Aufträge ----------------------------------------------------------
# Jeder Eintrag wird ein eigener kleiner Such-Agent. Mischung aus Regionen
# (wo funktioniert etwas?) und Blickwinkeln (wie findet man es?).
SCOUT_MISSIONS = [
    ("USA", "US-App-Store/Google-Play Top-Grossing & Trending in Utility, Finance, Health, "
            "Productivity, Lifestyle; Indie-Apps mit öffentlichem Umsatz (>10k $/Monat)."),
    ("UK & Irland", "Erfolgreiche Consumer- und SMB-Apps aus UK/IE, die in DACH nicht lokalisiert sind."),
    ("Skandinavien & Niederlande", "Apps aus SE, NO, DK, FI, NL mit starker Verbreitung, die "
            "Alltagsprobleme lösen (Familie, Wohnen, Geld, Verwaltung)."),
    ("Frankreich, Spanien, Italien", "Lokale Erfolgs-Apps aus FR/ES/IT, die in DE keine Entsprechung haben."),
    ("Lateinamerika", "Brasilien, Mexiko, Argentinien: schnell gewachsene Apps mit organischem Wachstum."),
    ("Indien & Südostasien", "Indien, Indonesien, Vietnam, Philippinen: einfache Apps mit Millionen Nutzern, "
            "deren Kernidee auf deutsche Bedürfnisse übertragbar ist."),
    ("Ostasien", "Japan, Südkorea, China, Taiwan: populäre Nischen-Apps und Alltagshelfer."),
    ("Australien & Kanada", "Apps aus AU/NZ/CA mit ähnlicher Kaufkraft wie DE."),
    ("Indie-Hacker-Erfolge", "IndieHackers, Product Hunt, r/SideProject, X/Twitter #buildinpublic: "
            "Solo-/Kleinteam-Apps mit nachgewiesenem MRR, kaum Marketingbudget, primär englischsprachig."),
    ("Viral & Community-getrieben", "Apps, die über TikTok, Reddit, Mundpropaganda oder eingebaute "
            "Viralität (Teilen, Einladen) gewachsen sind – ohne bezahlte Werbung."),
]

QUICK_SCOUT_MISSIONS = 4  # im --quick-Modus nur die ersten N Missionen

# --- Recherche-Dimensionen in Stufe 3 ----------------------------------------
DIMENSIONS = {
    "konkurrenz_de": (
        "Konkurrenz in Deutschland/DACH: Gibt es die Original-App auf Deutsch? Gibt es deutsche "
        "Klone oder Alternativen (App Store DE, Google Play DE, deutsche Startups, Vergleichsportale)? "
        "Wie gut sind deren Bewertungen, Downloads, Finanzierung? Wo sind sie schwach?"
    ),
    "nachfrage_de": (
        "Nachfrage in Deutschland: Suchinteresse (deutsche Suchbegriffe, Google Trends-Hinweise), "
        "Diskussionen in deutschen Foren/Reddit (r/de, r/Finanzen, r/germany, gutefrage.net), "
        "Medienberichte, Statistiken (Destatis, Statista) zur Größe der Zielgruppe. "
        "Ist das Problem in DE genauso groß wie im Ursprungsland?"
    ),
    "monetarisierung": (
        "Monetarisierung: Was verdient das Original (Umsatz, MRR, Downloads, Preise)? Welche Modelle "
        "funktionieren (Abo, Freemium, Einmalkauf, B2B)? Zahlungsbereitschaft deutscher Nutzer in "
        "dieser Kategorie, realistische Preispunkte in Euro."
    ),
    "umsetzung_wachstum": (
        "Umsetzbarkeit & Wachstum: Kann ein Solo-Gründer das mit KI-Coding (z. B. React Native/Expo, "
        "Next.js, Supabase, Stripe) in 2–6 Wochen als MVP bauen? Braucht es teure APIs, Hardware, "
        "Partnerschaften oder Netzwerkeffekte mit Kaltstartproblem? Regulierung in DE (DSGVO, BaFin, "
        "Medizinprodukte, Steuerberatungsgesetz, Jugendschutz). Organische Kanäle ohne Werbebudget: "
        "SEO-Potenzial, Viralität, Communities, App-Store-Optimierung."
    ),
}

# --- Limits pro Aufruf --------------------------------------------------------
SCOUT_MAX_SEARCHES = 8
DIMENSION_MAX_SEARCHES = 6
REDTEAM_MAX_SEARCHES = 8
QUICK_SEARCH_FACTOR = 0.5
