# Zusatzregeln für Scouts (Liste G, veraltete Platzhirsche)
- Lies zuerst /home/user/drivebridge/app-scout/.claude/agents/breit-scout.md (nur wegen des JSON-Formats). Höchstens 8 Websuchen (mode "standard"), 6–10 Kandidaten. Nur WebSearch, Read, Write benutzen.
- Gesucht: deutsche Apps/Programme, für die Menschen NACHWEISLICH ZAHLEN, die aber schlecht sind: Store-Bewertung unter ~3,8 bei vielen Bewertungen, Beschwerden (teuer, Abo-Falle, stürzt ab, veraltet, nur Windows, keine App), oder Platzhirsch ohne moderne Alternative.
- Suchideen: apps.apple.com/de + "1 von 5" / "leider", Google Play DE, Trustpilot, Foren "Alternative zu …", "… Erfahrungen schlecht".
- Ein Solo-Entwickler muss eine bessere Version in 4–8 Wochen bauen können (keine Bank-/Kassen-/Behördenzulassung, keine riesigen Datenbestände, kein Netzwerkeffekt).
- Felder: `vorbild` = der Platzhirsch, `beleg` = Preis + Bewertung + Anzahl + konkrete Beschwerden (mit Quelle), `de_anker` = was deutsche Eigenheit schützt, `de_hinweis` = bessere Alternativen, die es schon gibt (ehrlich!). Gibt es schon eine gute, beliebte Alternative, Idee weglassen.
- Nichts erfinden; unsicher = "(schwach)". Lieber 6 gut belegte als 10 schwache.
- Antworte nur mit "OK <n> Kandidaten".
