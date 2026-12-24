# Kreisliga-Kommentator: Monetarisierung und Umsetzung/Wachstum

Stand: 24.12.2026. Suchen: 13 (davon 6 mit mode "extended"). WebFetch auf getstream.io und apps.apple.com war nicht möglich (Host nicht erreichbar), Angaben daher nur aus Suchergebnissen. [unbelegt] = keine Quelle gefunden.

## 1. Monetarisierung

**Vergleichbare Apps und Preise (Belege)**
- Commentator AI: Sports Voice (iOS, englisch): Starter 4,99 $/Woche oder 49,99 $/Jahr; Pro 9,99 $/Woche oder 99,99 $/Jahr. Freier Download, Premium hinter Abo. Quelle: https://apps.apple.com/tt/app/commentator-ai-sports-voice/id6796303490 (Suchausschnitt)
- Hooked "AI Sports Commentary Video Generator": ab 29 $/Monat oder 89 $ lifetime. Quelle: https://www.hooked.so/tools/ai-sports-commentary-generator
- Deutsche Wochenabos ähnlicher KI-Video-Apps: Cinematic AI 5,99 €/Woche plus Credit-Pakete; AI Video – KI-Video-Generator 5,99 €/Woche (ab 18). Quellen: https://apps.apple.com/de/app/cinematic-ai-ki-videos-sound/id6742148731 und https://apps.apple.com/DE/app/id6478868302. Die Preise sind Listungsangaben, keine Umsätze.
- Stat AI (Sportanalyse-App): laut Drittanbieter-Tracker ca. 12.871 $ MRR und 430 aktive Abos in 28 Tagen, zum Verkauf gelistet, unauditiert. Quelle: https://www.whatsthe.app/stat-ai
- Umsätze und Downloads von Commentator AI: [unbelegt]

**Haltbarkeit solcher Trends (Belege)**
- Dubsmash (2014 bis 2022): Downloads im Dezember 2020 auf 63.000 pro Monat gefallen, während TikTok 4,6 Mio. erreichte; App 2022 eingestellt. Quelle: https://en.wikipedia.org/wiki/Dubsmash (Suchausschnitt, Zahlen laut Suchzusammenfassung)
- Sora-App (OpenAI): Downloads -32 % im Dezember, -45 % im Januar 2026 (Appfigures, sekundär). Quelle: https://www.contentgrip.com/sora-app-decline-openai/
- Meta Muse: Wachstum der täglichen Nutzer von 163 % (Woche 2) auf unter 1 % (Woche 13); Anteil Werbeausgaben hoch (Sensor Tower, sekundär). Quelle: https://officechai.com/ai/meta-muses-growth-of-weekly-active-users-has-fallen-from-163-to-1-sensor-tower-data/
- Haustier-KI-Videos: Xinhua berichtet >3,1 Mrd. Aufrufe auf Douyin; Creator-Berichte sprechen von beginnender Publikumsmüdigkeit, mittlere Creator verlieren bis zu fast die Hälfte der Einnahmen durch Kosten und Gebühren. Quellen: https://english.news.cn/20261110/e6c7c07f28864b98bac027b283c6bacd/c.html und https://www.newsminimalist.com/articles/ai-pet-video-gold-rush-traffic-soars-profits-diverge-4b7e8628
- Pet Chat, Shots, HUBX: Keine Daten gefunden; die Suche ergab dazu nichts. [unbelegt]
- Einschätzung: Virale KI-Gags verpuffen meist nach wenigen Wochen. Die Apps, die bleiben, haben wiederkehrenden Nutzen (Abo für Vereinsaccounts, Spieltags-Routine), kein einzelnes Format. [Einschätzung]

**Gegenargumente**
- Kostenloses CapCut/TikTok-Features und Konkurrenz durch Gratis-Tools (Klipfy, Klap, siehe Abschnitt 2) drücken die Zahlungsbereitschaft.
- Wochenabo mit 3 Gratis-Clips: starker Anreiz zur Kündigung, Abo-Frust ist in Rezensionen ähnlicher Apps belegt (zwei Bewertungen "überteuert"/"Scam"). Quelle: App-Store-Suchausschnitte. Keine Verbraucherschutz-Daten gefunden.

**Realistischer Preis (Einschätzung)**: 2,99 bis 4,99 € pro Woche oder Einmalpaket um 4,99 € für 10 Clips; Vereinspaket 9,99 €/Monat. Die Preise orientieren sich an Commentator AI und den deutschen Wochenabos (5,99 €). [Einschätzung, keine Umsatzdaten]

## 2. Technik und Umsetzung

**Videoverständnis (Gemini)**
- Gemini-Videoinput: 258 Tokens pro Sekunde bei 1 fps; Audio zusätzlich 25 Tokens pro Sekunde. Quelle: Google Vertex-AI-Preisdoku (über Suchergebnis, https://cloud.google.com/vertex-ai/generative-ai/pricing). Der Preis pro Million Input-Tokens für die Verständnismodelle konnte NICHT verifiziert werden. [unbelegt]
- Rechnung für 30-Sekunden-Clip: 30 × 258 = 7.740 Tokens Video, plus 750 Tokens Audio, plus Prompt und Ausgabe. Bei einem Input-Preis von X $/Mio. Token ergeben sich ca. 0,8 Cent × X pro Clip (X in $ pro Mio.). Die Kosten pro Clip in Cent hängen damit vom aktuellen Preis ab, den ich nicht belegen konnte.
- Die Quellen zur Video-Generierung (Gemini Omni, ca. 0,10 $/Sekunde) betreffen Ausgabe, nicht Verständnis, und widersprechen sich (0,0695 bis 0,10 $/s). Nicht verwenden. Quellen: https://apidog.com/blog/gemini-omni-1-1-flash-pricing/ , https://www.aipricing.guru/models/gemini-omni-1-1-flash-video/

**Lessons aus Praxisprojekten (Suchausschnitte, Volltext nicht abrufbar)**
- Stream (Vision Agents): Echtzeit-Fußballkommentator mit Video-KI, Detektion über Roboflow RF-DETR; Blog ca. 353 Tage alt. Quelle: https://getstream.io/blog/ai-football-commentator-lessons/ (nur Einleitung gesehen).
- GitHub-Projekt: Video als JPEG/PNG-Frames; bei 1 fps erkannte das Modell ein Tor als Parade, ab 2 fps korrekt. Chunk-Ansatz braucht 10 s Vorlauf und zwei Modelle pro Zeile. Quelle: https://github.com/haykarabyan/ai-football-match-commentator (Suchausschnitt, Projekt nicht geprüft).
- Anderes Projekt: Gemini liefert zuerst einen Zeitstempel-Event-Plan, dann wird das Skript daraus geschrieben; Skriptlänge an Videodauer begrenzen. Quelle: https://github.com/Omar59687/AI-Commentator-Football-main (Suchausschnitt).
- Folgerung: Für wackelige Handyclips 2 bis 3 Frames pro Sekunde und ein Ereignis-Zwischenschritt. Trefferquote bei Kreisliga-Material: [unbelegt], muss im MVP getestet werden.

**Stimme (TTS)**
- ElevenLabs: Preise widersprüchlich. Offizielle Angabe v3 Conversational 0,04 $ pro 1.000 Zeichen (70+ Sprachen). Drittanbieter: 0,08 $ (v3/Multilingual v2) bzw. 0,10 $ (Sep 2026), Flash/Turbo 0,04 bis 0,05 $. Quelle: https://elevenlabs.io/pricing/api (Suchausschnitt). Ein 30-s-Kommentar mit ca. 600 Zeichen kostet damit ca. 2 bis 6 Cent Stimme. Die Angabe 0,30 $ pro 1.000 Zeichen (Coda One) ist ein Ausreißer.
- Deutsche emotionale Stimmen und Dialekte (bayerisch, Ruhrpott): Verfügbarkeit in ElevenLabs für Dialekt nicht belegt. [unbelegt]
- Alternativen (OpenAI, Gemini TTS): nicht recherchiert, Preise [unbelegt].

**Kostenschätzung pro Clip (grob, mit Vorbehalt)**: Videoanalyse ca. 1 bis 3 Cent (Preis unbelegt), Text-LLM unter 1 Cent, Stimme 2 bis 6 Cent, Speicher/Rendering vernachlässigbar. Gesamt ca. 3 bis 10 Cent pro Clip. Bei 4,99 € für 10 Clips ist die Marge knapp, aber positiv. [Einschätzung]

**Aufwand MVP (Einschätzung)**: 3 bis 4 Wochen mit KI-Coding (Expo/React Native oder Web-App, Supabase, Stripe, ein Videoanalyse-Endpunkt, ein TTS-Endpunkt, FFmpeg für Untertitel). Hauptrisiko ist die Trefferqualität, nicht der Code. [Einschätzung]

## 3. Recht

- **Recht am eigenen Bild (KUG §§ 22, 23)**: Erkennbare Personen (Mitspieler, Zuschauer) brauchen für Verbreitung grundsätzlich Einwilligung. Ausnahmen für Versammlungen und Beiwerk sind nicht sicher. Quelle: https://www.e-recht24.de/urheberrecht/13269-recht-am-eigenen-bild.html (Suchausschnitt). Empfehlung: Upload-Bestätigung "alle abgebildeten Personen haben zugestimmt" und Melde-/Löschfunktion.
- **Kinder**: Veröffentlichung ist ohne Einwilligung der Sorgeberechtigten problematisch. Die Quellen nennen widersprüchliche Altersgrenzen (14 bzw. 16 Jahre); die Angabe 14 Jahre nach KUG ist nicht belegt. Quelle: https://www.arag.de/auf-ins-leben/internetrecht/recht-am-eigenen-bild-kinder . Empfehlung: Clips mit Minderjährigen nicht veröffentlichen oder Sorgeberechtigten-Einwilligung verlangen; Gesichtserkennung/Blur als Option. [Rechtsberatung nötig]
- **Stimmähnlichkeit**: LG Berlin II, Urteil 20.08.2025, Az. 2 O 202/24: KI-Nachahmung der Stimme eines Synchronsprechers verletzt das allgemeine Persönlichkeitsrecht (Recht an der eigenen Stimme); Satire rechtfertigte es nicht. Quelle: https://www.lto.de/recht/nachrichten/n/2o20224-lg-berlin-ii-manfred-lehmann-synchronsprecher-bruce-willis-recht-an-eigener-stimme. Folgerung: keine Stimmen bekannter Reporter (Reporter-Namen, Ähnlichkeit zu Sky/ARD/Kicker-Sprechern), eigene fiktive Stimmen mit Stilbezeichnung ("Radio-Legende (fiktiv)").
- **KI-Kennzeichnung (AI Act Art. 50)**: Pflicht zur Kennzeichnung von Deepfakes ab 2. August 2026 belegt (mehrere Kanzleien, z. B. https://www.orrick.com/en/Insights/2026/08/EU-AI-Act-Transparency-OBLIGATIONS-for-AI-Generated-Content-Article-50 und https://www.morganlewis.com/blogs/sourcingatmorganlewis/2026/08/eu-ai-acts-transparency-rules-what-went-into-effect-on-2-august). Bei künstlerisch-satirischen Werken reduziert sich die Pflicht auf einen Hinweis. Für den Dienst heißt das: sichtbarer Hinweis "KI-generierter Kommentar" im Clip und Metadaten-Kennzeichnung (maschinenlesbar, Art. 50(2)). Übergangsfrist bis 2. Dezember 2026 gilt nur für vor dem 2. August auf den Markt gebrachte Systeme, nicht für eine neue App.
- **Bundesliga und Clips**: Keine belastbare Regel gefunden, ob Vereine Bundesliga-Videos posten dürfen; die DFL vergibt Highlight-Clips über formale Kanäle (https://products.bundesliga.com/product/digital-content). Für private Fanvideos gilt Notice-and-Takedown (LTO-Artikel). Folgerung: nur eigene Handyclips verarbeiten, keine Übertragungsausschnitte. Die Vereins-Richtlinien (z. B. SC Freiburg 2026/27) nicht im Volltext geprüft.
- **DSGVO**: Videos mit erkennbaren Personen sind personenbezogene Daten (Art. 4 Nr. 1). Serverstandort EU, Löschfristen für Uploads (z. B. 30 Tage), Auftragsverarbeitung mit Videoanbieter (Google/ElevenLabs) prüfen; Drittlandtransfer bei US-Anbietern belegt nicht geprüft. [unbelegt]

## 4. Wachstum

- **Kreisliga als Medienmarke**: Der Account @kreisligafussball.de hat laut Drittanbieter rund 356.000 bis 406.000 Follower (Angaben weichen ab), 7.500 Likes pro Beitrag. Quelle: https://hypeauditor.com/de/instagram/kreisligafussball.de/ . Ein Partner-Kanal wäre ein direkter Verteilungsweg, Konditionen [unbelegt].
- **Vereine mit eigener Reichweite**: SV Hastenbeck, 1.414 Follower, einzelne Reels bis 165.000 Aufrufe; Instagram erreicht mehr Menschen als Facebook. Quelle: https://www.awesa.de/panorama/interviews/46396.htm
- **Creator-Verein**: Elias Nerlich gründete Team Delay Sports (Kreisliga C Berlin), über 300.000 Instagram-Follower. Zeigt, dass Creator-Reichweite Kreisliga-Vereine anzieht, aber nicht, dass ein Tool wächst. Quelle: https://web.de/magazine/sport/fussball/influencer-gruendet-fussballklub-ex-profis-kreisliga-durchstarten-37095234
- **Plattform**: Instagram gilt als Hauptkanal der Vereine, Reels bringen organische Reichweite; TikTok hat die höchste organische Reichweite, erfordert aber mehr Aufwand. Quelle: https://clubshare.io/blog/social-media-fuer-sportvereine-instagram-tiktok-facebook-im-vergleich
- **Spieltag-Rhythmus**: Sonntag/Samstag Nachmittag ist der Nutzungszeitpunkt; Belege dafür nicht gefunden [unbelegt]. Wasserzeichen als Viralmechanik: Plausibel, aber Belege [unbelegt].
- **Organisch gewachsene Vergleichs-Apps**: Keine belastbaren Fälle gefunden. Dubsmash wuchs durch TikTok-artige Verbreitung und verlor sie wieder (siehe Abschnitt 1). [unbelegt für Wachstumsrate]

## Fazit

Die Monetarisierung als Wochenabo ist im deutschen App-Store üblich (5,99 €), Haltbarkeit ist das Hauptrisiko, belegt durch Dubsmash, Sora und Muse. Technik ist mit Gemini und ElevenLabs machbar; Kosten pro Clip liegen grob bei 3 bis 10 Cent, Preise sind aber nicht sicher belegt. Rechtlich sind Personenbild (vor allem Kinder), Stimmähnlichkeit und AI-Act-Kennzeichnung die Pflichtpunkte; Bundesliga-Material ist zu meiden.

Quellen (Auswahl): siehe Links in den Abschnitten oben.
