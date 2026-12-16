# unlock-challenge – Umsetzung und Wachstum (Blickwinkel: umsetzung_wachstum)

Belege und Einschätzung sind getrennt. Quellen am Ende. 7 Websuchen.

## 1. Technik

### Belege
- **iOS Screen Time API:** FamilyControls, ManagedSettings und DeviceActivity sind die Apple-Frameworks. Sie brauchen ein physisches Gerät. Apple beschreibt die Screen-Time-API als reines Swift/SwiftUI-Framework (WWDC21).
- **Family-Controls-Entitlement:** Die Freigabe für die Distribution ist nicht öffentlich terminiert. Entwickler im Apple-Forum berichten von Wartezeiten von wenigen Wochen bis über einen Monat. Einzelne Anträge waren nach über zwei Wochen ohne Antwort. Apple nennt keine Fristen; der Hinweis lautet, ein Code-Level-Support-Ticket mit Team-ID zu eröffnen.
- **Expo/React Native:** Es gibt bestehende Wrapper mit Expo-Config-Plugin: `expo-app-blocker` (FamilyControls, ManagedSettings, DeviceActivity, Swift, MIT) und `react-native-device-activity` (iOS 15+, Team-ID und App Group im Plugin). Bekannt ist, dass Autorisierungsänderungen erst nach App-Neustart erkannt werden. Eigene Native Module hatten in Foren Build-Fehler.
- **Android:** Fast alle Store-Blocker nutzen laut einem Entwickler-Beitrag den AccessibilityService. Google hat die Richtlinien für Accessibility-Nutzung verschärft; laut Malwarebytes (März 2026) schränkt Android 17.2 bei aktivem Advanced Protection Mode bestimmte Apps ein. Eine Alternative ist UsageStatsManager zur Erkennung der Vordergrund-App. Ein Entwickler berichtet, nach dem Entfernen des AccessibilityService nach vier Ablehnungen genehmigt worden zu sein (anekdotisch). Eine aktuelle Play-Richtlinie speziell für Blocker wurde nicht gefunden.
- **Liegestütz-Zählung:** Google BlazePose (MediaPipe) und Apple Vision sind dafür dokumentiert; ML-Kit-Doku nennt für Pose-Klassifikation rund 100 Samples pro Klasse. Mehrere Store-Apps nutzen beides. Genauigkeitsmessungen wurden nicht gefunden, die Angaben der Apps sind Marketing.

### Einschätzung
- Expo ist möglich, aber nur mit Development Build und Native Modul bzw. Config-Plugin; Expo Go reicht nicht. Die Screen-Time-Logik sollte also in einem Wrapper liegen, nicht in Eigenbau.
- Das Entitlement ist das größte Zeitrisiko, nicht der Code. Vor dem Bau den Antrag stellen und eine Fallback-Variante ohne Sperre planen (Test auf Gerät mit Entwickler-Entitlement).
- Android ist riskanter als iOS. Empfehlung: UsageStats-Ansatz prüfen, bevor der AccessibilityService gewählt wird.
- Liegestütz-Zählung per Kamera ist mit MediaPipe oder Vision gut machbar. Die Genauigkeit muss man mit eigenen Videos aus verschiedenen Winkeln messen.
- MVP-Dauer (Schätzung, nicht belegt): mit KI-Coding etwa 3–6 Wochen für iOS-MVP mit einer Sperre und zwei Aufgaben, plus Wartezeit auf das Entitlement. Android zusätzlich einige Wochen.

## 2. TikTok-Wachstum

### Belege
- **Prayer Lock:** Starter Story führt rund 20.000 $ Monatsumsatz (Stand Jan. 2026), eigene Angaben, nicht geprüft. Laut Episode 58.000 Downloads in sechs Monaten. Jahresabo 49,99 $, Wochenabo 9,99 $; eine Zusammenfassung nennt 43 % Download-zu-Zahler.
- Wachstum laut Growth-Seite vor allem über TikTok-Werbung, besonders Spark Ads; breite Kampagnen ohne Zielgruppenfilter senkten die Kosten pro Trial auf etwa 4 $.
- **Videoformat "Diese App zwingt mich…":** Die Suche fand kein etabliertes Format dieses Namens. Belegt ist nur die Praxis, Blocker-Apps als Lösung für Scroll-Probleme zu zeigen.
- **UGC-Preise Deutschland (2026):** Marktplatz Influee nennt 23–70 € pro Video, Durchschnitt für 30 Sekunden 82 €. Ein deutscher Karriere-Blog nennt 150–300 € (Einstieg) und 500–1.000 € (erfahren), ohne Quelle. Influee nennt für US-Preise einen Median von rund 175 $. Für Faceless-Videos mit mehr Schnitt keine DE-Quelle gefunden.

### Einschätzung
- Das Format "App blockiert mich" ist plausibel, aber der Nachweis fehlt. Vorab mit zwei bis drei Varianten testen (Reaktions-Video, Ausreden-Video, "Tag X ohne TikTok").
- Die Prayer-Lock-Zahlen stammen aus Selbstangaben; sie zeigen, dass Paid-TikTok-Ads in der Kategorie funktionieren, nicht den organischen Anteil.
- Faceless-Accounts mit Bildschirm-Aufnahme und Text-Overlay sind günstig zu produzieren. UGC-Creator in DE kosten realistisch 50–150 € pro Video (Einschätzung zwischen den Quellen), Faceless-Schnitt eher am oberen Ende.

## Quellen
- Apple Developer Forums, Family-Controls-Entitlement-Wartezeiten: https://developer.apple.com/forums/thread/765074 ; https://developer.apple.com/forums/thread/826427 ; https://developer.apple.com/forums/thread/812934
- Apple Developer Forums, RN Screen Time: https://developer.apple.com/forums/thread/724659
- expo-app-blocker: https://cdn.jsdelivr.net/npm/expo-app-blocker@0.1.77/README.md
- react-native-device-activity: https://github.com/programist78/react-native-device-activity
- WWDC21 Screen Time: https://developer.apple.com/wwdc21/10123
- Google Play Accessibility-Richtlinie: https://support.google.com/googleplay/android-developer/answer/10964491
- Malwarebytes, Android Accessibility (März 2026): https://www.malwarebytes.com/blog/mobile/2026/03/google-cracks-down-on-android-apps-abusing-accessibility
- Entwickler-Beitrag zu UsageStatsManager: https://dev.to/rexa/how-to-block-apps-on-android-without-an-accessibilityservice-5gog
- Google ML Kit Pose-Klassifikation: https://developers.google.com/ml-kit/vision/pose-detection/classifying-poses
- Google BlazePose: https://research.google/blog/on-device-real-time-body-pose-tracking-with-mediapipe-blazepose/
- Apple Vision Repetitionszählung: https://developer.apple.com/documentation/createmlcomponents/counting-human-body-action-repetitions-in-a-live-video-feed.md
- PushX (App Store, Vergleich): https://apps.apple.com/us/app/id6760988496
- Starter Story, Prayer Lock: https://www.starterstory.com/businesses/prayer-lock ; Umsatz: https://www.starterstory.com/businesses/prayer-lock/revenue ; Wachstumskanäle: https://www.starterstory.com/businesses/prayer-lock/growth-channels
- Episode-Zusammenfassung (Recapio): https://recapio.com/digest/i-grew-my-mobile-app-to-20k-month-heres-my-entire-playbook-by-starter-story
- FunnelFox, Prayer Lock/Cal AI: https://blog.funnelfox.com/grow-subscription-app-100k-mrr/
- Influee UGC-Preise 2026 (DE): https://influee.co/de/blog/ugc-price
- Karriere-Blog UGC-Verdienst DE: https://skill-sprinters.de/blog/karriere/ugc-creator-verdienst-2026-realistische-zahlen-deutschland/
