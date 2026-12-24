# looksmax-de – Monetarisierung (Blickwinkel: Preise, Paywall, Belege, DE-Zahlungsbereitschaft, API-Kosten)

Stand: 2026-12-13. Kennzeichnung: **[Beleg]** = aus Quelle belegt, **[Schätzung]** = Einschätzung. Umsatzzahlen aus Drittanbieter-Trackern sind Schätzungen, keine Offenlegungen.

## 1. Preise und Paywall-Modelle der Vorbilder

- **Umax** [Beleg]: Wochenabo-Modell. Store-Listing: Weekly Premium $3.99 / $4.99 / $6.99, Monthly Premium $9.99, Supercharge $3.99. Kein Trial laut Listing (bei Sibling-Apps: "No free trial").
- **LooksMax AI** (Mnkybrain Labs, ID 6474518292) [Beleg]: Wochenplan in EU-Storefronts **3,99 €** (AT, BE, IE, FI), Zusatzpacks 0,99–2,99 €, "LooksMax Pro" 4,99 €. Deutsches Listing nicht geprüft.
- **Hard Paywall vor dem Ergebnis** [Beleg]: Screensdesign-Teardown beschreibt, dass Nutzer vor jeder Analyse auf die Paywall stoßen und kein Trial angeboten wird. Das ist ein bewusster Designentscheid.
- **Looksmax-Sibling LooXUP** [Beleg]: Premium Weekly $9.99.
- **Muster** [Schätzung]: Wochenabo, kein Trial, Paywall vor dem Ergebnis, Monatsplan als Upsell.

## 2. Umsatzbelege und ihre Verlässlichkeit

| Quelle | Angabe | Bewertung |
|---|---|---|
| Umax, Adapty-Listing | ~200k $/Monat, 200k+ Downloads/Monat | Tracker-Schätzung |
| Umax, Interview (Shortlist) | 350–400k $/Monat | nicht gegengeprüft, deutlich höher als Tracker |
| LooksMax AI, Adapty | ~20k $/Monat | Tracker-Schätzung |
| LooksMax AI, Screensdesign | ~85k $/Monat | Teardown, ohne Methodik |
| LooXUP, Adapty | ~50k $/Monat | Tracker-Schätzung |
| FaceKit, Starter Story | Peak 54k $/Monat; später 18,5k $ verifizierter Stripe-Umsatz/Monat; Mai 2026 ~14k $/Monat | KI-kompiliert, Stand unklar |
| FaceKit, TrustMRR | All-time 280.534 $ | verifizierter Umsatz (laut Plattform) |
| Face Harmony, TrustMRR | All-time 2.475 $ | verifiziert, klein |
| Flippa "664k $/Jahr" | **nicht gefunden** | Beleg fehlt |

Fazit zur Verlässlichkeit: Die Spannweite bei Umax (200k bis 400k $/Monat) und LooksMax AI (20k bis 85k $/Monat) zeigt, dass Tracker-Werte ±2–4x streuen. Verifizierte Zahlen (TrustMRR, RevenueCat-verifiziert) liegen bei FaceKit im Bereich 14–18k $/Monat. Die 664k-$-Angabe aus dem Auftrag ließ sich nicht belegen; sie sollte nicht als Referenz genutzt werden, bevor eine URL vorliegt.

## 3. Conversion-Benchmarks (RevenueCat State of Subscription Apps 2026)

- Hard Paywall: Median **10,7 %** (2025: 12,1 %) [Beleg]. Freemium: 2,1 % [Beleg].
- Top-10%-Hard-Paywall-Apps: **38,7 %** [Beleg].
- Die Metrik wird in den Quellen uneinheitlich benannt ("Day 35 trial-to-paid" im Blog, "download-to-paid" in den Report-Definitionen). Für die Planung sollte davon **download-to-paid** ausgegangen werden [Einschätzung].
- Retention gleicht sich an: Hard Paywall 27 %, Freemium-Jahresabo 28 % [Beleg].
- Umsatz pro Install bis Tag 60: 3,09 $ vs. 0,38 $ [Beleg].
- Trials von 17–32 Tagen: 42,5 % Conversion; bis 4 Tage: 25,5 % [Beleg].

## 4. Zahlungsbereitschaft DE/EU vs. USA

- Listenpreise: Deutschland liegt im Median **+13 %** über dem US-Store (130 Apps); Brasilien −23 %, Mexiko −8 % [Beleg, Adapty/Preisindex].
- Adapty: Zahlungsbereitschaft für Apps wird vor allem USA und Japan zugeschrieben. Belastbare DE-Conversion-Zahlen fehlen [Beleg, Lücke].
- Regulierung: In DE/AT/PL ist bei Preiserhöhungen eine aktive Zustimmung nötig, sonst endet das Abo [Beleg].
- Einschätzung: Deutsche Nutzer zahlen bei Wochenabos in Euro wahrscheinlich weniger konvertierend als US-Nutzer. Ein Ansatz von 3,99 € pro Woche ist am Markt bereits belegt.

## 5. Realistischer Preis in Euro [Schätzung]

- Wochenplan 3,99 €, Monatsplan 9,99–12,99 €, Jahresplan 39–59 € (kein Trial oder max. 3 Tage).
- Für DE: Wochenabo mit Hard Paywall als Start, Jahresplan als Anker, aber in der Preisbildung keine $-Umrechnung ohne Prüfung.

## 6. KI-Vision-API-Kosten pro Scan

- Aktuelle Preise konnten nicht verifiziert werden. Die Preisseite von OpenAI bzw. der Bildkostenrechner wurde nur als Link gefunden.
- Forums-Beleg: 1024×1024 bei High Detail ≈ 765 Bild-Tokens (GPT-4o) [Beleg, Community, nicht offiziell].
- Schätzung: Bei Early-2025-Preisen (2,50 $ je 1 Mio. Input-Tokens, Drittanbieter, veraltet) kostet ein Scan rund 0,002 $ Input plus wenige Cent Output. Realistisch unter **0,01 $ pro Scan**, auch bei Preisanstieg um Faktor 2–3. Bei Gratis-Scans kann das trotzdem teuer werden, wenn viele Nutzer ohne Konversion scannen.

## Offene Punkte

- Deutsches App-Store-Preisniveau der Wochenpläne prüfen.
- Umax-Umsatzangabe (Interview) gegen Tracker abgleichen.
- Aktuelle Vision-API-Preise auf der OpenAI-Preisseite prüfen.
- 664k-$-Flippa-Listing: URL vom Auftraggeber anfordern.

## Quellen

- https://adapty.io/paywall-library/umax-become-hot/
- https://apps.apple.com/us/app/-/id6471026798
- https://adapty.io/paywall-library/looksmax-ai/
- https://apps.apple.com/be/app/looksmax-ai/id6474518292?l=nl
- https://apps.apple.com/ie/app/looksmax-ai/id6474518292
- https://adapty.io/paywall-library/looksmax-face-rating-ai-looxup/
- https://screensdesign.com/showcase/looksmax-ai
- https://www.starterstory.com/businesses/facekit/revenue
- https://www.starterstory.com/businesses/facekit/monetization
- https://trustmrr.com/startup/facekit
- https://trustmrr.com/startup/facemax-ai-face-rating-plam
- https://www.revenuecat.com/state-of-subscription-apps-2026/
- https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026
- https://ppc.land/ai-apps-earn-41-more-per-user-but-churn-30-faster-revenuecat-finds/
- https://adapty.io/de/app-subscription-pricing-index/
- https://adapty.io/de/subscription-price-radar/
- https://www.macwelt.de/article/2865584/apple-stoppt-einseitige-preiserhohungen-fur-app-abos-in-deutschland-und-osterreich.html
- https://developers.openai.com/api/docs/pricing
- https://developers.openai.com/api/docs/guides/image-cost-calculator
- https://community.openai.com/t/help-understand-token-usage-with-vision-api/893022.md
- https://flippa.com (keine passende Listung gefunden)
</content>
