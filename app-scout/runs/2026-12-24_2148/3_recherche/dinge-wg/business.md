# Dinge-WG: Business-Recherche

Stand: Recherche mit 13 Websuchen (7 davon mode "extended"). Preise in USD aus Drittquellen, Umrechnung mit ca. 0,92 EUR/USD [Annahme]. Viele Preisangaben stammen von Reseller-Blogs und widersprechen sich; vor dem Budgetieren auf den offiziellen Preisseiten prüfen.

## (1) Kosten pro Clip

Clip: 10 Sekunden, Bild zu Video mit Ton/Lippensync.

| Option | Preis je Sekunde (Quelle) | ca. je 10-s-Clip | ca. EUR je Clip |
|---|---|---|---|
| Veo 3.1 mit Audio, fal | 0,40 USD (Einzelquelle; Veo 3.1 laut einer Quelle zur Abschaltung am 17.11. vorgesehen, prüfen) | 4,00 USD | ca. 3,70 |
| Veo 3.1 Fast mit Audio | 0,15 USD (eine Quelle) | 1,50 USD | ca. 1,40 |
| Seedance 2.0 Pro (Atlas Cloud) | ca. 0,247 USD | 2,47 USD | ca. 2,30 |
| Seedance 2.0 offiziell (Volcengine) | ca. 0,14 USD (eine Quelle) | ca. 1,40 USD | ca. 1,30 |
| Kling 3.0 Standard mit Audio, fal | 0,126 USD | 1,26 USD | ca. 1,15 |
| Kling 2.6 | 0,042 bis 0,07 USD | 0,42 bis 0,70 USD | ca. 0,40 bis 0,65 |
| Wan 720p, fal | 0,10 USD (Audio nicht separat genannt) | 1,00 USD | ca. 0,90 |
| Lippensync auf eigenes Video: H3 Max 1080p, fal | 0,16 USD | 1,60 USD | ca. 1,50 |
| Lippensync: Sync Lipsync 2 Pro, fal | ca. 0,083 USD | ca. 0,83 USD | ca. 0,76 |
| Lippensync: VEED Lipsync v2, fal | 0,07 USD | 0,70 USD | ca. 0,65 |

Quellen: fal-/Reseller-Übersichten (u. a. teamday.ai, apimaster.ai, atlascloud.ai, fal.ai-Modellseiten). Kling-Preise sind Reseller-Angaben, die Modellseiten nicht direkt geprüft.

**Billige Alternative (Bild malt Mund/Augen, 2D-Mundanimation, TTS):**
- Mundformen aus Audio: Rhubarb Lip Sync ist kostenlos und Open Source, erkennt aber laut Quelle nur Englisch (PocketSphinx). Für Deutsch wäre eine eigene Phonem-Zuordnung nötig. Das ist ein echter Aufwand, kein Plug-and-play.
- Bildmodell für Augen/Mund und TTS-Kosten je Clip: **[unbelegt]**, nicht recherchiert.
- Eignung für Spaßclips: **Einschätzung**, keine Belege. Die Konkurrenz (Talking-Photo-Apps) setzt auf echte Videomodelle; ein Cartoon-Mund wirkt bei Dingen eher wie Absicht als wie Mangel, muss aber getestet werden.

**Marge bei 5,99 EUR/Woche (Einschätzung, Abzug 15 % Store-Gebühr [unbelegt, Annahme])**
Netto nach Store ca. 5,09 EUR.

| Clips pro Abo-Woche | Kling 3.0 | Seedance 2.0 Pro | Veo 3.1 | Lippensync-Route (Sync 2 Pro) |
|---|---|---|---|---|
| 1 | +3,94 EUR | +2,79 EUR | +1,39 EUR | +4,33 EUR |
| 3 | +1,62 EUR | -1,81 EUR | -6,01 EUR | +2,81 EUR |
| 5 | -0,66 EUR | -6,41 EUR | -13,41 EUR | +1,29 EUR |

Lesart: Ab ca. 4 Clips pro Woche und Nutzer verliert man mit Kling 3.0 Geld. Die Store-Gebühr (15 % oder 30 %) ist nicht mit Belegen geprüft; bei 30 % verschlechtert sich jede Zeile um ca. 1,80 EUR. Die Rechnung enthält keine Server-, Speicher- oder Zahlungskosten.

**Clip-Pakete:** Bei z. B. 10 Clips für 4,99 EUR bleiben bei Kling 3.0 (ca. 11,50 EUR API-Kosten) etwa -6,50 EUR. Pakete brauchen einen Preis von mindestens ca. 1,50 EUR je Clip, bei Veo deutlich mehr. Mit der Lippensync-Route wären Pakete tragfähig.

## (2) Deutsche Dialekte per TTS

- **ElevenLabs, Bairisch:** Die Sprachseite listet "German Bavarian" als Akzentoption. Das ist die stärkste Belegstelle. Quelle: elevenlabs.io/languages. Der Akzent hängt laut ElevenLabs-Guide an der gewählten Stimme, nicht an einer Einstellung für beliebigen Text.
- **ElevenLabs, Sächsisch und Schwäbisch:** Nur als Stimm-Tags in Drittverzeichnissen (z. B. Verzeichnis zur Voice-Library). Eine Drittprüfung zählt bei 600 deutschen Stimmen 5 sächsische und 2 schwäbische. Keine offizielle Dokumentation gefunden.
- **Scribe (Speech-to-Text) von ElevenLabs:** nennt bayerisch, österreichisch, Schweizerdeutsch, sächsisch; Schwäbisch nicht. Das betrifft nur die Erkennung, nicht die Ausgabe.
- **OpenAI:** Ein Forum-Beitrag berichtet, dass Advanced Audio bayerische, schwäbische und österreichische Anfragen ignoriert und dieselbe Standardstimme liefert. Anekdote, kein Test, und betrifft die Konversationsfunktion, nicht die TTS-API.
- **Gemini TTS (Google Cloud):** Keine deutschen Dialekte in den gefundenen Auszügen. Nicht bestätigt.
- **Fazit:** Bairisch ist bei ElevenLabs am ehesten verfügbar. Sächsisch und Schwäbisch hängen an einzelnen Stimmen. Ein Test mit denselben Sätzen in beiden Diensten und Bewertung durch Muttersprachler ist nötig. Kein unabhängiger Benchmark gefunden.

## (3) Umsatz vergleichbarer Apps, Kündigungen, Haltbarkeit

- **Pet Chat:** Keine Umsatzzahl belegt. Die Shortlist nennt ca. 85.000 USD/Monat (AppGoblin-Schätzung); das konnte ich nicht nachprüfen, daher nicht verwenden.
- **My Talking Pet:** Über 10 Mio. Downloads laut Apple-Listing. Eine Teardown-Seite nennt 65.000 USD/Monat bei 15.000 Downloads, widersprüchlich und unbelegt. Jahresabo ca. 25,49 EUR nach 3 Tagen Probe (Drittquelle).
- **PingPaw:** Nur Installationszahlen (10.000+ bei Google Play), keine Umsätze.
- **Wochenabo-Retention (RevenueCat, State of Subscription Apps 2026, Herstellerdaten):**
  - Jahres-Retention: Wochenabos 1,2 % (Vorjahr 1,7 %), Monatsabos 8 % (10 %), Jahresabos 28 % (31 %).
  - Erste Verlängerung bei Wochenabos: 35 bis 54 % (RevenueCat-X-Post) bzw. 42 bis 65 % Verlust (RevenueCat-Blog). Die Quellen widersprechen sich.
  - Wer die ersten Wochen übersteht, bleibt stabil: bei der dritten Verlängerung 74 bis 91 % über alle Kategorien.
  - KI-Apps: Wochen-Retention 2,5 % gegenüber 1,7 % bei Nicht-KI-Apps (gleiche Quelle, nicht direkt vergleichbar mit der Gesamtzahl).
- **Haltbarkeit des Formats:** Keine Daten. Ein Spaßformat wie "AI talking objects" ist laut Blogs eine Welle; Einschätzung: Ein Wochenabo braucht wiederkehrenden Nutzen, nicht nur einen Trend.

## (4) Recht

- **Personen und DSGVO:** Erkennbare Personen auf Fotos sind personenbezogene Daten. Ein Upload eines fremden Fotos in ein externes KI-System kann nach OLG Karlsruhe gegen die DSGVO verstoßen (Quelle: wbs.legal, it-recht-kanzlei). Die App muss also klar sagen, dass Fotos an einen KI-Anbieter gehen. Rechtsgrundlage und Einwilligung sind umstritten.
- **Wohnungsfotos:** Metadaten (GPS, Zeit) können personenbezogen sein. EXIF-Daten vor Verarbeitung entfernen.
- **Haustiere:** Tiere sind keine betroffenen Personen; Personenbezug entsteht über den Halter. Nicht vertieft belegt.
- **KI-Kennzeichnung (Art. 50 EU-KI-Verordnung):** Laut mehreren Quellen seit 2. August 2026 anwendbar. Betreiber müssen Deepfakes als künstlich erzeugt kennzeichnen. Für künstlerische Werke gilt eine mildere Pflicht. Anbieter müssen Ausgaben maschinenlesbar markieren; für bestehende Systeme gilt Frist bis 2. Dezember 2026 (Art. 111). Ob ein Clip mit einem Ding als "Deepfake" gilt, ist nicht belegt; vorsorglich kennzeichnen (Einschätzung).
- **Markenprodukte auf Fotos:** Markenrecht greift nur bei kennzeichenmäßigem Gebrauch durch Dritte. Dekorative Nutzung ist laut Quelle unkritisch. Keine höchstrichterliche Entscheidung zu KI-Bildern gefunden. Vorsicht bei Logos in Werbung; Logos in Clips besser entfernen (Einschätzung).
- **Dialekt-Klischees:** Keine Quelle gefunden. [unbelegt]. Einschätzung: Bayern- und Ruhrpott-Stereotype sind Standardkomik, aber mit Vorsicht zu behandeln.
- **App Store:** Apple hat im Oktober 2026 Guideline 1.2 zu nicht einvernehmlichen KI-Bildern verschärft; betrifft vor allem sexualisierte Darstellungen. Eine allgemeine KI-Kennzeichnungspflicht in den Guidelines ist nicht belegt (eine Monitor-Seite behauptet es, nicht geprüft). Abschnitte 1.2 und 5 selbst prüfen.

## (5) Wachstum und MVP

- **TikTok-Format "AI talking objects":** Mehrere Marketing-Blogs nennen es ein 2026-Format mit Millionen Views. Eine Anekdote: 50 Videos in einer Woche, etwa 1 von 6 über 1 Mio. Views. Kein unabhängiger Trendwert gefunden.
- **Verwandter Erfolg:** "Fruit Love Island" (KI-Serie mit Früchten) erhielt breite Medienberichte im März 2026 (Wikipedia, CNN/NBC/USA Today laut Quelle). Stärkerer Beleg für die Gattung als die Blogs.
- **Wachstumskanal:** Ohne Gesicht des Erstellers möglich (Mokzu-Seite, Marketing). Keine Vergleichsdaten.
- **Format-Ideen:** Einschätzung, nicht belegt: Wochen-Serie mit denselben Dingen (Dinge-WG als Serie), Wettbewerb "Welches Ding hat den besten Spruch", Nutzer-Stichwort-Einsendungen.
- **Aufwand MVP als Web-App in Wochen:** [unbelegt], nicht recherchiert.

## Gegenargumente (Zusammenfassung)

- Kosten: Mit einem Videomodell mit Ton bei ca. 1 bis 4 EUR je Clip verliert ein Wochenabo bei mehr als ca. 4 Clips Geld.
- Konkurrenz: Talking-Photo-Apps und Baukasten-Tools (laut Shortlist) sind bereits da. Dialekt-Stimmen sind nur bei Bairisch belastbar.
- Retention: Wochenabos behalten 1,2 % im ersten Jahr. Ein Trend-Format ohne Wiederkehr-Mechanik ist riskant.
- Umsatzbelege für das Konzept fehlen. Die einzige Zahl (85.000 USD) ist nicht überprüft.

## Nachtrag des Orchestrators
- Billigroute: Mundbewegung lässt sich aus der Lautstärke der Tonspur steuern (sprachunabhängig, kein Rhubarb nötig). Kosten dann im Wesentlichen 1 Bildbearbeitung + TTS, eigene Schätzung wenige Cent bis ca. 0,10 € je Clip, nicht mit Preislisten belegt. Ob der Bastel-Look für Spaßclips reicht, ist offen und muss getestet werden.
