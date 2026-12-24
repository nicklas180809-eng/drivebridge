# Schlafwagen: Geld, Technik, Recht, Wachstum

Stand: Recherche mit 11 Websuchen (6 davon mode "extended"). Alle Umsatz- und Downloadzahlen sind Drittschätzungen, sofern nicht anders markiert.

## 1. Geld

- **Focus Friend (Hank Green / Bria Sullivan, Honey B Games):** Gratis mit optionalen Käufen. Preise widersprüchlich: 1,99 $/Monat oder 14,99 $/Jahr (eine Quelle), bzw. 29,99 $ Lifetime (andere Quelle). Umsatz: ~300.000 $ MRR (eine Quelle, ca. einen Monat nach Launch) bzw. ~100.000 $/Monat (Blog, geschätzt). Sullivan nennt in einem Podcast ~2 Mio. $ ARR, sekundär erinnert. Downloads: 200.000 (Sullivan, früh), 1,4 Mio. (Builder-Blog), 500.000+ (Google Play, Analytics-Quelle). Die Shortlist nennt ~800.000 $ netto und 1,9 Mio. Geräte; das liegt zwischen den Quellen und ist nicht bestätigt. Anteil Zahler: [unbelegt].
- **Forest (Seekrtech):** Seit Dezember 2025 laut Wikipedia kostenloses Modell mit Abo-Stufe "Forest Plus", zusätzlich Werbung im Google-Play-Markt. Umsatz nicht offengelegt. Schätzungen: ~480.000 $/Monat (iOS, Tracker), ~400.000 $ höchster Monat seit 2021 (36Kr). Die Zahl von 800.000 $ Jahresumsatz bei RocketReach betrifft das Unternehmen, nicht Forest allein. Abo- vs. Einmal-Anteil: nicht gefunden.
- **Pokémon Sleep (Promi-Lizenz, nur als Muster):** Umsatz 2025 laut Pokémon Company (über Social-Posts, nicht geprüft): 39,5 Mio. $. Lebenszeit laut AppMagic ca. 150 Mio. $ (Stand Feb 2025), ca. 73 % davon aus Japan. Abo-Anteil nicht gefunden.
- **Finch (Self-Care Pet, ohne Lizenz):** Schätzung Adapty: ~1 Mio. $ Monatsumsatz, 600.000+ Downloads/Monat. Ein Medium-Post nennt 12 Mio. $ Jahresumsatz, ohne Quelle, daher [unbelegt]. Preise Finch Plus laut Adapty 9,99 bis 39,99 $; ein Trustpilot-Review nennt 79,99 € für 12 Monate nach Trial-Pop-up.
- **FocusFlight:** Ein einzelner X-Post nennt 200.000+ Downloads und 60.000 $ MRR, nicht verifiziert.
- **Ohne Promi gewachsen:** Finch und FocusFlight sind die Beispiele ohne bekannten Promi. Finch zeigt Abo-Umsatz in Schätzungen, FocusFlight zeigt Wachstum über Clips. Belastbare Zahlen für beide fehlen.

**Einordnung:** Abo ist im Muster klar der Hauptumsatz (Forest Plus, Finch Plus, Focus Friend Abo). Einmalkauf nur als Lifetime-Option. Zahlerquote: keine belegte Zahl, [unbelegt]. Für Schlafwagen bleibt die Annahme 4 €/Monat plausibel, aber unbelegt.

## 2. Technik

**Nachterkennung (iOS):**
- Es gibt keinen öffentlichen API-Zugriff auf den Sperrzustand des Geräts. Ruhe muss aus Screen-Time-Ereignissen abgeleitet werden (Quelle: Apple-Forum, 2020, Stand dort).
- DeviceActivity mit Monitor-Extension ist der Hintergrundweg. Ein Timer in der App überlebt die Suspendierung nicht.
- Problem: iOS 26 meldet teils Schwellen-Ereignisse, obwohl niemand das Gerät nutzt (Entwickler-Berichte, Einzelquellen). Nötig: Zeit-Guard und Filter gegen Fehlauslöser.
- Revocation im Hintergrund nicht erkennbar (Apple-Forum).
- Apple muss die Family-Controls-Berechtigung für den Vertrieb freigeben. Früh beantragen.
- Live Activities: nur iOS. Häufige Updates brauchen Push-Token und APNs-Backend. Quelle: Expo-Blog, Stand SDK 56.

**Nachterkennung (Android):**
- Kein sauberes Signal für "schläft". PowerManager.isInteractive() zeigt nur Bildschirm an oder aus. AccessibilityService wäre eine Hacklösung und für Play schwer zu rechtfertigen (ein Dev-Post, unbelegt).
- Google Play führt seit März 2026 die Metrik "excessive partial wake locks" ein. Apps mit mehr als 2 Stunden Wake-Lock im Schnitt bei ausgeschaltetem Bildschirm in über 5 % der Sitzungen verlieren Sichtbarkeit. Hintergrund-Timer dürfen also nicht dauerhaft wachhalten.

**Was Apps dürfen:** Screen-Time-Daten nur mit Apple-Freigabe und Nutzerzustimmung. Keine Überwachung fremder Geräte. Keine Dauer-Hintergrundläufe.

**Expo oder nativ:** Expo Go reicht nicht. Expo kann per Development Build und Config-Plugin (expo-widgets, expo-screen-time) arbeiten, aber FamilyControls/DeviceActivity brauchen Swift-Extensions. Realistisch: Expo-App plus native Extensions. Live Activities und Widgets über expo-widgets (stabil seit SDK 56, iOS; Android-Widgets laut SDK 59-Doku).

**MVP-Aufwand:** Grob geschätzt 4 bis 8 Wochen für einen Solo-Entwickler mit KI-Coding, wenn Nachterkennung auf iOS läuft. Android wird eher später. [Einschätzung, unbelegt]

**Grafikstil und Strecken:** 2D-Illustration oder KI-Bilder für Waggons und Postkarten sind machbar. Strecken-Karten und Postkarten-Templates brauchen Lizenzprüfung für Fotos und Kartenmaterial [unbelegt]. Aufwand pro Strecke: Illustration plus Text, geschätzt 1 bis 2 Tage [Einschätzung].

## 3. Recht

- **Heilversprechen / HWG:** Gesundheitsbezogene Aussagen (z. B. "besser schlafen", "Schlafqualität verbessern") können nach § 3 Nr. 1 HWG i. V. m. § 3a UWG abgemahnt werden. Nutzen muss belegt sein. Die Deutsche Gesellschaft für Schlafforschung kritisiert Schlaf-Apps wegen fehlender Nachweise. Formulierung deshalb: "Abendritual", "Reise", "Spaß", nie "Schlaf verbessern".
- **Marken:** Nightjet, ÖBB, DB, European Sleeper nicht im Namen, Icon oder Store-Text verwenden. Keine Registerrecherche gemacht: [unbelegt], bitte DPMA/EUIPO prüfen. Der Arbeitstitel "Schlafwagen" sollte ebenfalls geprüft werden.
- **DSGVO:** Nacht- und Schlafdaten sind Gesundheitsdaten (Art. 9 DSGVO). Ausdrückliche Einwilligung nötig (Art. 9 Abs. 2 lit. a). Datenschutz-Folgenabschätzung (Art. 35) meist nötig. Lösung: Nachterkennung nur lokal auf dem Gerät, kein Upload der Schlafzeiten. Quellen: Taylor Wessing (2021), Computerwoche; keine aktuelle Rechtsprechung gefunden.
- **Apple/Google:** Family Controls ist ein Antrag mit Prüfung. Die Play-Richtlinie zu Wake Locks ist zu beachten.

## 4. Wachstum

- **FocusFlight:** Faceless-TikTok-Kampagne mit Hashtag #focusflightchallenge, viele Clips, Clipper-Konten, Demos am Desktop/iPad. Ein Clip mit 3,4 Mio. Views (Tracker: 2.662-facher Ausreißer). Download-Zahl unbelegt.
- **Focus Friend:** Wachstum vor allem über Hank Green und Bria Sullivan (Promi-Effekt), #1 im US App Store im August 2025. Keine Quelle für Wachstum ohne Promi gefunden.
- **Format:** Kurze Demo-Clips der App im Alltag, Challenge-Hashtag, Community-Teilnahme. Das passt zu Schlafwagen: Morgens-Postkarte als teilbares Video.
- **Teilbarer Moment:** Postkarte am Morgen mit Aufwachort ist ein starkes Format. Eisenbahn-Community (Reddit, Instagram, Eisenbahn-Foren) als Nische: nicht recherchiert [unbelegt].
- **Start:** DE oder weltweit Englisch? Nachtzug-Comeback in Europa ist real: European Sleeper übernimmt Paris-Berlin (ab März 2026), neue Strecken Amsterdam/Brüssel-Mailand (Juni 2026), PKP-Verbindungen nach Prag/München. Das spricht für Europa-weit auf Englisch mit deutschem Erstmarkt. Presse-Haken: Nachtzug-Renaissance.

## Gegenargumente

- Wenige Belege für Umsatz ohne Promi; die Zahlen sind meist Schätzungen.
- Die technische Umsetzung ist riskant: iOS-Fehlauslöser, Apple-Freigabe, Android-Hürden.
- Rechts- und Datenschutzaufwand hoch, falls Schlaf-Daten verarbeitet werden.
- Konkurrenz: Pokémon Sleep und Good Sleeperz (Schlaf), Focus-Apps (Fokus, Zug-Thema). Nachtzug + Schlaf + Postkarte nicht gefunden (siehe Shortlist).

## Quellen

- Fast Company, Focus Friend: https://www.fastcompany.com/91388304/focus-friend-app-store-hank-green-bria-sullivan
- Built by Foundry, Hank Green: https://www.builtbyfoundry.io/blog/hank-green-focus-friend-app
- Wikipedia, Forest: https://en.wikipedia.org/wiki/Forest_(application)
- 36Kr, Forest: https://eu.36kr.com/en/p/3432666329124482
- Review Rounds, Forest: https://review-rounds.com/forest-app-business-model-focus-tree-timer/
- Dexerto (Pokémon Company Mobile 2025): https://x.com/Dexerto/status/1999578097079791987?lang=en
- PocketGamer.biz, Pokémon Sleep 150m: https://www.pocketgamer.biz/pokmon-sleep-slumbers-over-150m-mark-despite-slowdown-since-first-anniversary/
- Adapty, Finch: https://adapty.io/paywall-library/finch/
- Trustpilot, Finch: https://au.trustpilot.com/review/finchcare.com
- Apple Developer Forums, FamilyControls: https://developer.apple.com/forums/thread/820796
- DEV Community, Screen Time API 2026: https://dev.to/twillywill/the-ios-screen-time-api-in-2026-what-apples-docs-dont-tell-you-151e
- Expo, Live Activities: https://expo.dev/blog/live-activities-with-expo-end-to-end-client-and-backend
- Expo Widgets SDK: https://docs.expo.dev/versions/latest/sdk/widgets.md
- Android Developers Blog, Battery Enforcement 2026: https://android-developers.googleblog.com/2026/03/battery-technical-quality-enforcement.html
- Taylor Wessing, DSGVO Digital Health: https://www.taylorwessing.com/de/insights-and-events/insights/2021/04/dsgvo-compliance-bei-digital-health-apps
- IT-Recht-Kanzlei, Irreführung Schlafprodukte: https://www.it-recht-kanzlei.de/achtung-abmahnung-irrefuehrung-werbung-schlafprodukte.html
- Euronews, Nachtzug-Karte 2026: https://de.euronews.com/2026/06/04/nachtzuge-im-blick-neue-karte-zeigt-alle-schlafzugverbindungen-in-europa-2026
- Berliner Zeitung, European Sleeper Paris-Berlin: https://www.berliner-zeitung.de/article/european-sleeper-bringt-nachtzug-berlinparis-zurueck-start-im-maerz-2026-10005214
- X (Madhura), FocusFlight Growth-Post: https://x.com/madhuraaa_/status/1978886832780968222
- gethandler.ai, FocusFlight TikTok Outlier: https://gethandler.ai/outliers/focus-flight-tiktok-app-demo-2657x/
