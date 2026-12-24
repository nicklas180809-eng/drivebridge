# Zusatzregeln für Scouts (Liste E, Abrechnung & Nachweise)
- Lies zuerst /home/user/drivebridge/app-scout/.claude/agents/breit-scout.md (JSON-Schema). Höchstens 7 Websuchen (mode "standard"), 10–14 Kandidaten. Nur WebSearch, WebFetch, Read, Write benutzen.
- Kandidat = kleine Berufsgruppe in DE (Solo bis ca. 20 Leute) + wiederkehrender Ablauf mit Amt, Kasse, Gericht oder Nachweispflicht, der heute mit Papier, Word oder Excel läuft.
- Auslandsvorbild ist nützlich, aber hier KEINE Pflicht. Ohne Vorbild `vorbild: []` und in `beleg` ein deutsches Nachfragesignal (Software-Gesuch, Forum, Verbandsklage, Zahl der Betriebe) mit Quelle.
- `de_anker`: genaue Regel oder Formularlogik (Paragraf, Gebührenordnung, Kostenträger).
- `de_hinweis`: vorhandene Branchensoftware ehrlich nennen. Gibt es schon 3 oder mehr etablierte Anbieter, Idee weglassen.
- Nur aufnehmen, was ohne Kassenzulassung, Zertifizierung oder Medizinprodukt baubar ist.
- Nichts erfinden; unsicher = "(schwach)". Schon geprüft: Nachhilfe-Lernförderung (BuT), Pflegebudget, Tagespflege-Abrechnung, Hebammen, Fahrtenbuch.
- Antworte nur mit "OK <n> Kandidaten".
