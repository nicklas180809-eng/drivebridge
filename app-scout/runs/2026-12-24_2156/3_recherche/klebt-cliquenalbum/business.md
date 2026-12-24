# Klebt! (Arbeitstitel) – Business- und Rechercheprüfung

Stand: 2026-12-24. Suchen: 13 (9 davon mode "extended", 4 "standard"). Zahlen nur mit Quelle, Unbelegtes mit [unbelegt].

## 1. Geld

**Preise vergleichbarer Foto-/Freundes-Apps**
- Locket Widget (Freundeskreis, Home-Screen-Fotos): Abo "Locket Gold" laut Analyse 3,99 $/Monat oder 36 $/Jahr; im US-Store In-App-Käufe 1,99–4,99 $ und 16–36 $. Werbung vorhanden. Quelle: https://ideawave.io/apps/locket-widget , https://apps.apple.com/BR/app/id1600525061
- Umsatz Locket: Unternehmensangabe laut TechCrunch 13,5 Mio. $ Jahresumsatz (Stand Aug. 2025), Profitabilität 2024 behauptet. Drittanbieter-Schätzungen widersprechen sich stark (54 Tsd. bis 230 Tsd. $ MRR) und sind nur Größenordnung. Quelle: https://review-rounds.com/locket-business-model-profitable-photo-widget-app/ , https://www.systemaic.com/teardowns/locket-widget
- Einweg-Kamera-Apps für Events (Gast-Fotos, Bezahlung pro Event, nicht pro Foto):
  - Reveal: bis 5 Teilnehmende kostenlos, darüber Einmalzahlung nach Gästezahl; Paket 5 Fotos 23,99 €. https://apps.apple.com/de/app/reveal-einwegkamera/id6797035931
  - Scene: 5-Gäste-Event 0,99 € (nach 10 kostenlosen Events); größere Events nach Gästezahl, Tabelle nicht ausgelesen. https://scenedisposable.com/de
  - Snaplove: Setup ab 24,90 €, kein Abo. https://snaplove.de/ratgeber/einwegkamera-hochzeit
  - GuestCam: einmalige Event-Zahlung, kein Abo. https://guestcam.co/pricing
  - Touchpix: Lizenz ca. 117–183 $/Monat (jährlich abgerechnet), Profi-Segment. https://touchpix.com/pricing
  - Die Preise sind Anbieterseiten/Werbetexte, nicht unabhängig geprüft.
- Lapse: keine Eventpreise gefunden [unbelegt].
- Wildpack (App, Gruppen-Trading-Cards + Album, Druck auf Bestellung): keine Preise gefunden. Die gefundenen Wildpack-Umsatzzahlen gehören einer anderen Firma (Getränkedosen) und sind hier nicht verwertbar.
- Mikii: in den Suchergebnissen nicht gefunden. Stick Packs: nicht gefunden. Beide Namen sind damit nicht belegt (Schreibweise prüfen).

**Gruppenkauf-Modell (einer zahlt)**
- Das Modell ist belegt als Geschäftsidee bei Eventdiensten (einmalige Zahlung pro Event, z. B. Scene, Reveal, GuestCam). Ein Gruppen-Kaufmodell für Freundeskreise ist nicht belegt; die Zahlungsbereitschaft pro Gruppe ist [unbelegt].
- Eine Kalkulation aus PartyPrints: 100 Alben und 1.000 Stickerpacks für 800 € inkl. Versand, Verkauf zu 1 € pro Pack als Gegenfinanzierung über Gäste. Das ist ein Anbieter-Beispiel, keine Marktdaten. https://partyprints.de/gaeste-stickeralbum/

**Gedruckte Sticker/Alben**
- Sticker auf Bogen mit eigenen Fotos: Pixum 4/8/16 Sticker je Bogen für 1,99 € (laut Angabe, Staffelung unklar); Avery Zweckform ab 2 Bogen 13,90 €. https://www.pixum.lu/fotoabzuege/ideen/fotosticker-hochzeit , https://www.avery-zweckform.com/sticker
- Fotobuch-Vergleich (als Nähe zum gedruckten Album): Pixum ab 9,95 €, einfache Bücher ab 11,99 €, Extra-Seiten 0,50–1,20 €. https://www.heise.de/download/specials/Die-besten-Fotobuch-Anbieter-im-Vergleich-6130953
- Marge: [unbelegt]. Ohne Einkaufspreise der Druckerei kein belastbarer Deckungsbeitrag.
- Die Kosten für Digitalstickersatz (Sticker, die man im Album hat) fallen nur bei Druck an. Ein gedrucktes Album für 4–6 € (aus der Shortlist) ist mit diesen Preisen plausibel, aber nicht belegt.

**Welche Anlässe zahlen?**
- Kein belegtes Ranking. Die Quellen zu Abi-Alben fehlen fast vollständig; ein Jahrgangs-Sammelbestellung-Preis wurde nicht gefunden [unbelegt]. Hochzeiten und Events haben belegte Zahlungsbereitschaft (Eventdienste, siehe oben). Hypothese: Hochzeit/JGA/Festival zahlen am ehesten, Klassenfahrt/Mannschaft eher über den Gruppen-Käufer [unbelegt].

## 2. Technik (Web-MVP, Supabase)

- Supabase Pro: 25 $/Monat Basis; 100 GB Storage inklusive; Überschreitung 0,0213 $/GB/Monat. Quelle: https://supabase.com/docs/guides/storage/pricing , https://fastero.com/blog/supabase-pricing (Sekundärquelle).
- Speicherkosten je Gruppe: Bei z. B. 300 Fotos à 3 MB (≈ 0,9 GB) liegen die Kosten bei Speicher unter 0,02 $ pro Gruppe und Monat; Ausgang (Egress) und Bildskalierung sind nicht gerechnet [unbelegt im Detail]. Bei 1.000 Gruppen mit Vollauslastung wäre die 100-GB-Grenze schnell erreicht: Die Rechnung ist aus der belegten Rate abgeleitet, nicht aus Nutzungsdaten.
- Sticker-Rahmen, Glitzer-Effekt (CSS/Gyro), Tütchen-Animation, Tauschlogik, Push/WhatsApp-Erinnerung: keine Quelle recherchiert; technische Machbarkeit ist Annahme.
- Aufwand in Wochen: [unbelegt]. Grobe Einschätzung ohne Quelle: MVP mit Auth, Upload, Album, Tütchen und Tausch in 6–10 Wochen für ein kleines Team.
- Bild-Moderation: nicht recherchiert. Für Fotos von Minderjährigen ist eine Moderation (Upload-Filter, Meldefunktion) nach Recht (siehe 3) praktisch nötig [unbelegt, Empfehlung].

## 3. Recht

**Recht am eigenen Bild (KUG, § 22/23) und DSGVO**
- Jede erkennbar abgebildete Person hat das Recht am eigenen Bild, auch auf Gruppenfotos. Bei Kindern entscheiden die Sorgeberechtigten; ab etwa 14 wird nach verbreiteter Auffassung auch die Zustimmung des Kindes verlangt (Auffassung, nicht gefestigte Rechtsprechung).
- Haushaltsausnahme (Art. 2 Abs. 2 lit. c DSGVO) wird nach Landesdatenschutzbeauftragtem Rheinland-Pfalz eng ausgelegt: Eine passwortgeschützte Gruppe mit kleiner Personenzahl kann darunter fallen. Große Gruppen (25+) und Status/öffentlich sind kritisch. Quelle: https://www.datenschutz.rlp.de/themen/recht-am-eigenen-bild , https://kanzlei-herfurtner.de/whatsapp-rechte-am-bild/
- Veröffentlichung braucht laut RLP eher eine Einwilligung (Art. 6 Abs. 1 lit. a DSGVO). Für Minderjährige ist die Frage, ob beide Sorgeberechtigte zustimmen müssen, nicht einheitlich geregelt.
- Einordnung für Klebt!: Fotos anderer Personen (vor allem Minderjähriger) in einer Gruppen-App sind rechtlich nicht sicher über die Haushaltsausnahme abgedeckt. Empfehlung: Einwilligung beim Beitritt, Einwilligung der Eltern bei unter 16 [unbelegt, Rechtsberatung nötig], Löschfunktion, Melde-Button, Impressum/Datenschutzerklärung. Der Anbieter ist für den Upload verantwortlich, sobald er Fotos auf eigenen Servern speichert (Hosting als Verantwortlicher) [unbelegt im Detail].
- Die Quellen sind überwiegend Kanzlei-/Ratgeberseiten; eine verbindliche Bewertung braucht einen Anwalt oder die zuständige Landesbehörde.

**Jugendschutz und Zufalls-Tütchen (Lootbox-Debatte)**
- Apple (Guideline 3.1.1, seit Dez. 2017) und Google Play (Payments-Policy, seit Mai 2019): Apps mit bezahlten Zufallsgegenständen müssen die Gewinnchancen je Item-Typ vor dem Kauf offenlegen. Quelle (Sekundär): https://www.gamedeveloper.com/business/guideline-changes-mean-app-store-devs-must-now-reveal-loot-crate-odds ; die offiziellen Richtlinien wurden nicht abgerufen.
- EU Digital Fairness Act: Vorschlag der Kommission (Nov. 2026, Quellen widersprechen sich beim Datum), noch kein Gesetz. Der Entwurf erfasst bezahlte Zufallsbelohnungen (Loot Boxes, Glücksräder, Sammelkartenpakete); vor Kauf Items und Wahrscheinlichkeiten zeigen, Abschaltmöglichkeit, Verbot bezahlter Loot Boxes für Minderjährige (Art. 15). Gratis-Loot-Boxes sind laut Quellen nicht verboten. Quelle: https://www.publicgaming.com/news-categories-m/regulatory-issues/16714-eu-digital-fairness-act-targets-loot-boxes-and-gambling-influencer-ads , https://cms.law/en/int/legal-updates/the-digital-fairness-act-how-brussels-plans-to-reshape-eu-digital-consumer-law
- Deutschland: USK berücksichtigt seit 2023 zufällige Objekte bei der Altersfreigabe (Hinweis "In-Game-Käufe mit zufälligen Objekten"); Pflicht vs. Berücksichtigungsmöglichkeit uneinheitlich in den Quellen. Keine generelle Lootbox-Verbot in DE. Belgien und die Niederlande behandeln bezahlte Loot Boxes als Glücksspiel. Quelle: https://cycleholix.de/spiele/gaming/loot-boxes-deutschland-rechtslage/ , https://jugendverbraucherdialog.de/digitales-leben/lootboxen-gesetz/ (beide Ratgeber, Angaben nicht vollständig belegt; usk.de prüfen).
- Einordnung: Gratis-Tütchen mit zufälligen Stickern und nur kosmetischen, bezahlten Editionen (Glitzer/Gold) sind nach den vorliegenden Quellen nicht ausdrücklich verboten. Risiko: Der Digital Fairness Act erfasst bezahlte Zufallsbelohnungen unabhängig vom Inhalt; wer Glitzer-Tütchen kauft, fällt wahrscheinlich in den Anwendungsbereich. Ohne Kauf (nur Gratis-Tütchen) ist die Lage laut Quellen klarer. Empfehlung: Kauf-Tütchen vermeiden oder Odds offenlegen; Minderjährige vom Kauf ausschließen; Altersfreigabe prüfen [Rechtsberatung nötig].
- Marke "Panini": nicht nutzen (Markenrecht; Name und Album-Optik als Muster nur als Konzept). Name "Klebt!" nur als Arbeitstitel; Markenrecherche (DPMA, EUIPO) nicht durchgeführt [unbelegt].

## 4. Wachstum

- Einladungsschleife (Freunde-Einladung als Mechanik): Locket wuchs laut TechCrunch über Freunde-Einladungen und TikTok-Exposure bis in die Top-Charts. Quelle: https://techcrunch.com/2022/06/16/the-next-big-social-platform-isthe-smartphones-homescreen
- Gruppenstärke: Locket ist auf kleine Gruppen (bis 5 Personen) ausgelegt; Gratis-Limit 20 Freunde (Store-Daten). Ein "Einladen per Link" passt zu Gruppen von 3–20 [unbelegt, Annahme].
- Saisonalität (Abi, Festival, Hochzeit, Jahresrückblick, EM/WM): nicht quellenbelegt recherchiert [unbelegt].
- Schülervertretungen als Kanal: nicht recherchiert [unbelegt].
- Gruppen-Retention: Keine belastbaren Retention-Daten für Freundes-Foto-Apps gefunden. Eine generische Quelle sagt nur, dass Retention stark fällt, ohne Kategorie (https://www.alchemer.com/?p=19261). Onboarding-Probleme bei Locket (3,4 Sterne, 2022) sind ein Warnsignal, aber veraltet. Quelle: https://techcrunch.com/2022/06/16/the-next-big-social-platform-isthe-smartphones-homescreen
- Kopierrisiko: Die Kategorie hat niedrige Einstiegshürden (Noteit, Magnets und viele Klone laut TechCrunch 2022).

## 5. Gründe GEGEN die Idee (Zusammenfassung)

1. Vorhandene Anbieter: The Stick Packs, Mikii (nicht bestätigt), Wildpack, Lapse, Eventdienste (Reveal, Scene, POV, GuestCam, Touchpix) decken Teile ab. Die Konkurrenz für "Gast-Fotos zu Sammelalbum" ist real.
2. Rechtliches Risiko: Fotos Minderjähriger in einer Gruppen-App; Haushaltsausnahme eng; Einwilligungsfragen ungelöst.
3. Kaufmechanik: Bezahlte Zufalls-Tütchen fallen wahrscheinlich unter den geplanten EU-Digital-Fairness-Act-Entwurf und Store-Odds-Pflichten; Lootbox-Image bei Eltern.
4. Gruppen-Retention: keine belegte Stabilität; Gefahr des Einschlafens.
5. Zahlungsbereitschaft: Belegt nur für einmalige Event-Zahlungen (Scene, Reveal), nicht für Gruppenabos oder Stickeralben. Gruppen-Kauf (einer zahlt) ist unbelegt.

## Offene Punkte
- Mikii und Stick Packs: Store-Listings direkt prüfen (Preise, Tauschlogik, Tagespacks).
- Rechtsfragen (Minderjährige, DSGVO-Verantwortlichkeit, Lootbox-Einordnung): Anwalt.
- Marge und Druckkosten: Angebote von Druckereien einholen.
- Retention-Daten: Sensor Tower/Apptopia (kostenpflichtig) oder Gründer-Postmortems.
