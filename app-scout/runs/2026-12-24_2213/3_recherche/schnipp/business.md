# Schnipp: Geld, Technik, Recht, Wachstum (Stand 24.12.2026)

Methode: 16 Websuchen. Seitenabrufe bei apps.apple.com, amazon.de und adventjoy.de waren gesperrt, deren Angaben stammen nur aus Suchauszügen.

## 1. Geld

**Vergleichswerte**
- Pretty Progress: Drittschätzung ca. 940 $/Monat ([pro-iphone](https://pro-iphone.com/iphone-productivity-apps/pretty-progress-countdown-widgets-on-your-iphone)). Das ist der realistischere Maßstab.
- Widgetsmith ca. 267.000 $/Monat ([Screensdesign](https://screensdesign.com/discover/apps/widgetsmith/)), Locket ca. 300.000 $/Monat ([Sensor Tower](https://app.sensortower.com/overview/1600525061?country=US)). Beides Ausreißer. Countdown Star: nichts gefunden.
- Adventskalender zum Befüllen: viele sind gratis ([AdventMyFriend](https://adventmyfriend.com/de/), [Adventbuilder](https://adventbuilder.de/)), AdventJoy verlangt 19/29 € ([Quelle](https://adventjoy.de/de/ratgeber/digitaler-adventskalender-kostenlos/)). Umsätze unbekannt.
- Digitale Gruppenkarten: [Ouvella](https://www.ouvella.com/de/digitale-abschiedskarte) 14,99 €, [Ocardoo](https://ocardoo.com/produkt/31165/) 8,90–12,90 €. Sie konkurrieren um dasselbe Kollegenbudget.
- Rente: [Rentenrechner Countdown](https://www.appgefahren.de/rentenrechner-countdown-kleine-neue-app-behaelt-den-ruhestand-im-blick-388777.html) 0,99 €. ["Tage bis Rente"](https://deutscheapps.de/iphone-ipad/unterhaltung/tage-bis-rente-aoulses.html) nennt sich schon digitales Maßband.
- Sammlungen: meist 5–20 € pro Person ([Leinetal24](https://www.leinetal24.de/wirtschaft/geschenk-rente-finden-selbstgemacht-diy-geld-lustig-knigge-expertin-kollege-arbeit-freund-zr-92573853.html)). 12,99 € fürs ganze Team sind also unkritisch.

**Umwandlung:** Median Download zu zahlend 2,1 % bei Freemium, 10,7 % bei harter Paywall ([RevenueCat 2026](https://www.revenuecat.com/state-of-subscription-apps)). Das sind Abo-Apps; die Übertragung auf Einmalkauf ist eine Annahme.

**Rechnung** (Überschuss vor Einkommensteuer und Werbung; 19 % USt)

| | netto je Verkauf | 1.000 €/Monat | 5.000 €/Monat |
|---|---|---|---|
| 4,99 € per App-Kauf (15 % Gebühr, Annahme) | ca. 3,56 € | 281 Käufe | 1.405 Käufe |
| 12,99 € Geschenk im Web (ca. 0,45 € Zahlgebühr [unbelegt]) | ca. 10,47 € | 96 Käufe | 478 Käufe |

- Selbstkauf bei 2,1 %: ca. 13.000 bzw. 67.000 Downloads **pro Monat**.
- Geschenk, falls 10 % der begonnenen Bänder bezahlt werden [unbelegt]: ca. 960 bzw. 4.800 neue Bänder pro Monat.

5.000 €/Monat ist ohne Reichweite unplausibel. 1.000 € sind am ehesten über das Geschenk erreichbar.

## 2. Technik
- iOS: Widgets ab iOS 17 erlauben Buttons auf Home-Screen-Größen, nicht auf dem Sperrbildschirm ([Beitrag](https://medium.com/@wesleymatlock/tamaride-the-lightning-air-building-interactive-widgetkit-widgets-6fbcaa37d0ed), [Apple](https://developer.apple.com/documentation/widgetkit/adding-interactivity-to-widgets-and-live-activities)). Wischschnitt und eigene Vibration im Widget gehen nach Kenntnisstand nicht [unbelegt]. Also: Widget zeigt das Band, Tippen öffnet die App, dort wird geschnitten. Android ebenso [unbelegt, nicht recherchiert].
- Web: iOS Safari hat kein `navigator.vibrate`; es gibt nur einen Trick über `<input type="checkbox" switch>` ([Übersicht](https://www.mintlify.com/lochie/web-haptics/advanced/browser-support)), als Zugabe behandeln. Ein Web-Widget gibt es nicht.
- Abschlussfilm: auf dem Gerät per Canvas-Aufnahme oder natives Rendering [unbelegt]. Safari früh testen, für den MVP reicht eine abspielbare Diashow.
- Aufwand (Schätzung für eine Person [unbelegt]): Web mit Befüll-Link, Bezahlung, Schnitt und Diashow 3–5 Wochen; native Apps mit Widgets und Film weitere 6–10 Wochen.
- Laufende Kosten [unbelegt]: Apple 99 $/Jahr, Google 25 $ einmalig, Hosting 0–50 €/Monat (Fotos).
- App Review: Freundesinhalte fallen vermutlich unter 1.2 (Filter, Melden, Blockieren, Kontakt), eine reine Web-Hülle scheitert an 4.2, Verschenken von In-App-Käufen ist erlaubt ([Guidelines](https://developer.apple.com/app-store/review/guidelines/)). Ob im Web gekaufte Bänder ohne In-App-Kauf in der App laufen dürfen, vorab prüfen ([EU-Bedingungen](https://developer.apple.com/support/payment-options-on-the-app-store-in-the-eu)). Risiko: mittel.

## 3. Recht (ohne Anwalt; erste drei Punkte aus Allgemeinwissen, nicht recherchiert)
- Fotos: Abgebildete müssen einwilligen (KUG § 22, DSGVO). Befüller bestätigen lassen, Löschfunktion, Sprüche privat halten.
- Minderjährige: eigene DSGVO-Einwilligung in Deutschland ab 16 (Art. 8); Käufe unter 18 sind schwebend unwirksam, außer im Taschengeldrahmen.
- Beleidigende Insider: Meldeweg und Vorschau durch den Schenkenden.
- Bundeswehr: kein Eisernes Kreuz, Logo oder Tarnmuster-Branding, kein "Bundeswehr" im Namen. Eine klare Regel für Apps war [nicht auffindbar](https://www.bundeswehr.de/de/meldungen/das-eiserne-kreuz-5248640).
- Widerruf: erlischt bei digitalen Inhalten nur mit ausdrücklicher Zustimmung, Kenntnisbestätigung und Bestätigung auf dauerhaftem Datenträger ([IT-Recht Kanzlei](https://www.it-recht-kanzlei.de/widerrufsrecht-digitale-inhalte-digitale-dienstleistungen.html)). Ein laufendes Band kann als Dienstleistung gelten (dann erst mit vollständiger Erbringung). Widerrufsbutton seit 19.06.2026 ([Quelle](https://www.it-recht-kanzlei.de/widerrufsbutton-digitale-inhalte.html)). Kulant erstatten.

## 4. Wachstum

**Abi 2027** (Start schriftlich laut [abi.net](https://abi.net/abitur-termine-2027.pdf), Tage selbst gerechnet; amtlich prüfen)

| Land | Start | 100 Tage vorher | 50 Tage vorher |
|---|---|---|---|
| Niedersachsen | 06.04. | 27.12.26 | 15.02. |
| NRW | 13.04. | 03.01.27 | 22.02. |
| Hessen | 15.04. | 05.01. | 24.02. |
| BW | 16.04. | 06.01. | 25.02. |
| Bayern | 21.04. | 11.01. | 02.03. |

**Der 100-Tage-Start 2027 ist praktisch verpasst.** Höchstens ein Web-Test zum Bergfest/50-Tage-Punkt ist möglich. Markt: 228.700 Abiturienten 2025 ([Destatis](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/03/PD26_092_212.html)), stark saisonal, wenig Zahlungsbereitschaft [unbelegt].

**Schleifen und Kanäle** (alles [unbelegt], ungetestet)
- Befüll-Link: Jedes Geschenkband erreicht z. B. 5–20 Kollegen oder Freunde. "Eigenes Band verschenken" direkt nach dem Abgeben anbieten. Das ist der stärkste Hebel.
- TikTok/Instagram: Schnitt mit Ton ist gut filmbar; ob "ASMR" zieht, mit 10–20 Testvideos prüfen.
- Rente im Betrieb: Kollegen sehen das Band, aber Verabschiedungen sind selten, die Schleife dreht langsam.
- SEO "Geschenk Rente Kollege" und "Maßband Rente": Umfeld aus Ratgebern und Händlern (Amazon, eBay, OBI); Suchvolumen nicht geprüft. Eigene Seite pro Anlass, wirkt erst nach Monaten.

**Erster Markt: Rente als Kollegengeschenk im Web.** Ganzjährig, erwachsene Zahler, Sammelbudget vorhanden, kein Widget nötig für den ersten Test. Die Zahl der Renteneintritte pro Jahr wurde nicht gefunden.

## Gründe dagegen
- 100 Schnipsel zu füllen überfordert ein kleines Team. Längen 20/30/50 anbieten und leere Tage mit Vorlagen füllen.
- Ein 60- bis 67-Jähriger muss täglich einen Link öffnen; ohne App und Erinnerung droht Abbruch. Druckbare Karte mit QR-Code und E-Mail-Erinnerung testen.
- Einmaliger Anlass, leicht kopierbar, gratis Countdowns und Gruppenkarten daneben.

**Billigster Test:** Landingpage mit Demo-Schnitt und Vorbestellung zu 12,99 €; Ziel z. B. 10 zahlende Teams in 4 Wochen.
