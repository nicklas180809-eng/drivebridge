# entwicklungsbegleiter – Blickwinkel: Umsetzung und Wachstum

Stand: 2026-12-13. Recherche mit 8 Suchen. Belege und Einschätzung sind getrennt.

## Belege

- **Vorbild Kinedu:** Store-Eintrag nennt laut Anbieter über 9 Mio. Familien (Selbstangabe). Kostenlose App mit In-App-Käufen, Jahresabo in DE laut Drittanbieter 27,99 €. Nutzerstimmen: Viele Inhalte hinter Paywall. [1][2]
- **Umsatz Kinedu:** Nur Drittanbieter-Schätzung (ca. 300 TUSD/Monat bei ca. 60k Installs/Monat), nicht bestätigt. [2]
- **Bestehende deutsche Angebote:** App "Babygesundheit Checklisten" deckt U1–U6 mit Terminen, Ablauf und Meilensteinen ab. Eine Monatstabelle mit Meilensteinen fand ich nicht. [3]
- **Offizielle Grundlage:** Inhalte und Zeitpunkte der U-Untersuchungen legt der G-BA in der Kinder-Richtlinie fest; das Kinderuntersuchungsheft ist aktuell (Stand 2026-06). [4]
- **Inhalte-Konkurrenz:** Ratgeber wie familie.de und kita.de decken Spielideen für 0–6 und 6–9 Monate bereits kostenlos ab. Keine Keyword-Volumina gefunden. [5]
- **Medizinprodukt:** Die Zweckbestimmung des Herstellers entscheidet über den Status, auch Werbung, Store-Texte und Social Media zählen. Software mit diagnostischem Zweck gilt als Medizinprodukt; Entwicklungsauffälligkeiten "erkennen" wäre ein solcher Zweck. Eine Software-Einstufung für Entwicklungsdiagnostik bei Kindern fand ich nicht; die BfArM-Quellen sind teils veraltet (MDD-Zeit). [6][7]
- **DSGVO:** Entwicklungsdaten von Kindern sind Gesundheitsdaten (Art. 9). Ausdrückliche Einwilligung nötig. Unter 16 gilt laut Stiftung Datenschutz/SRD im Regelfall die Zustimmung der Eltern; ob Eltern stellvertretend für ältere Kinder einwilligen können, ist laut Quellen nicht abschließend geklärt. [8]
- **Hebammen-/Kursmarkt:** Hebammen-Creator wie der Hebammenblog (laut Drittanbieter ca. 461k Follower, Interaktionsrate 1,85 %) sind im Markt sichtbar. Follower-Zahlen sind nicht verifiziert. Hebammen-Apps wie Ammely (Kooperation mit Deutschem Hebammenverband) und TK-BabyZeit (Hebammensuche) existieren bereits. [9][10]

## Einschätzung

- **Machbarkeit MVP (Expo, Supabase, RevenueCat) in 2–6 Wochen:** Technisch realistisch. Der Engpass ist nicht der Code, sondern Inhalte und Freigaben.
- **Inhalte:** Hunderte altersgerechte Aktivitäten lassen sich mit KI entwerfen, aber nicht ungeprüft ausliefern. Realistisch ist ein Pool von etwa 150–200 Aktivitäten, von einer Fachkraft (Hebamme, Kinderärztin oder Erzieherin) gegengelesen, mit Quellenangabe. Das kostet Wochen und laufende Kosten, nicht nur einmal Prompt-Arbeit. Der Scope muss daher kleiner starten (z. B. 0–6 Monate).
- **Regulierung:** Die größte Designentscheidung. "Entwicklungsauffälligkeiten erkennen" oder Ampel-Bewertungen des Kindes riskieren die Medizinprodukt-Einstufung. Sicherer: Meilensteine nur als Information und Dokumentation, Verweis auf U-Untersuchung und Kinderarzt, keine Bewertung. Vorab BfArM-Anfrage empfehlenswert.
- **DSGVO:** Vermeidbar durch Datensparsamkeit (Meilensteine ohne Freitext, Serverstandort EU, Löschkonzept). Trotzdem ist ein Verarbeitungsverzeichnis und ein Datenschutz-Review nötig.
- **Haftung:** Fehlinformation zur Entwicklung kann Eltern verunsichern; Disclaimer allein reicht nicht. Haftpflicht und Quellenpflege einplanen.
- **Organisches Wachstum:** Gut geeignet. Meilenstein-Karten zum Teilen sind leicht viral, SEO-Seiten zu "Baby X Monate" haben wahrscheinlich Nachfrage (nicht per Tool belegt). Hebammen und Geburtsvorbereitungskurse als Empfehlungskanal sind plausibel, aber Konkurrenz (Ammely, TK-BabyZeit, Kostenlos-Ratgeber) ist vorhanden. Creator-Kooperationen mit Hebammen sind wegen Werberegeln und Kinderfotos sensibel.
- **Gesamturteil:** Umsetzung und Wachstum sind machbar, die Inhalts-QS und die Abgrenzung zum Medizinprodukt sind die Haupthürden. Ohne Fachkraft-Partner im Launch-Team nicht empfehlenswert.

## Lücken

- Keine Keyword-Volumina (Tools wie Sistrix oder Keyword Planner nötig).
- Keine verlässlichen Umsatzzahlen Kinedu.
- Keine konkrete Einstufung einer Entwicklungs-App in DE.

## Quellen

[1] https://apps.apple.com/ch/app/id741277284
[2] https://screensdesign.com/discover/apps/kinedu-baby-development/ ; https://apptail.io/de/app/kinedu-baby-development-Ije/germany
[3] https://apps.apple.com/us/app/id970634059
[4] https://www.g-ba.de/downloads/17-98-4160/260618_G-BA_Kinderuntersuchungsheft_WEB.pdf
[5] https://www.familie.de/baby/spielideen-fuer-babys-0-bis-6-monate-1117347.html ; https://www.kita.de/wissen/baby-6-monate/
[6] https://cms.law/de/deu/legal-updates/women-s-health-noch-lifestyle-tool-oder-schon-medizinprodukt
[7] https://www.computerwoche.de/a/das-sollten-sie-bei-medical-apps-beachten,3547840 ; https://www.bfarm.de/EN/Medical-devices/_FAQ/Differentiation/MedicalApps/liste.html
[8] https://www.ihk.de/rheinhessen/ministartseiten/ihk-hub/e-business/app-datenschutz-5564370 ; https://www.srd-rechtsanwaelte.de/blog/besondere-datenschutzregeln-fuer-anbieter-von-kinderapps ; https://stiftungdatenschutz.org/fileadmin/Redaktion/Dokumente/Gutachten_Schutz_personenbezogener_Daten_Minderjaehriger/Handreichung-Minderjaehrigendaten-2.0-2026-04-18.pdf
[9] https://hypeauditor.com/de/instagram/hebammenblog/ ; https://www.zdf.de/kinder-kueche-klicks-100.html
[10] https://www.familie.de/schwangerschaft/geburt/geburtsvorbereitung/geburtsvorbereitungskurs/ ; https://www.kindaling.de/online-kurse-schwangere-eltern/digitaler-geburtsvorbereitungskurs/online
