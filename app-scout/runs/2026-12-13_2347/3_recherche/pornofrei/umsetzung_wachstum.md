# pornofrei – Umsetzung, Recht, Wachstum

Stand: 2026-12-13. Quellen am Ende. Belege und Einschätzung sind getrennt.

## Belege

**Wachstum (Quittr und Vergleichs-Apps)**
- Quittr: Starter Story nennt ca. 50k $/Monat und betont Influencer-Marketing als wichtigen Wachstumshebel. Die vc.ru-Analyse nennt Reddit als frühen Wachstumstreiber und bezeichnet als aktuelles Ziel den Ausbau von MRR und bezahlte Werbung. Ein TikTok-Slideshow- oder Faceless-Beleg für Quittr wurde **nicht** gefunden. Der Abruf der Starter-Story-Seite scheiterte (Host nicht erreichbar).
- Adapty-Paywall-Library schätzt Quittr auf ca. 20k $/Monat bei unter 1k Downloads/Monat (Schätzung, widersprüchlich zu anderen Quellen).
- AppGoblin (Schätzungen): No Relapse ca. 1,2 Mio. Installs, 50k+ $/Monat; No Fap ca. 1,5 Mio. Installs, 10k+ $/Monat; Quittr ca. 405k Installs, unter 10k $/Monat.
- Faceless-Slideshow-Formate sind in Ratgebern verbreitet. Die Zahl „120k $/Monat“ (Stork.AI, Kyle's Cardstock/Scanemon) betrifft andere Apps und stammt aus einem Sekundärblog.

**iOS-Blocking (Screen Time / FamilyControls)**
- Die Distribution-Entitlement für FamilyControls ist ein separater Antrag bei Apple. Entwickler berichten in Forenbeiträgen von Wartezeiten von Wochen bis über fünf Monate, ohne Zeitangabe durch Apple. Shield- und Monitor-Extensions brauchen teils eigene Freigaben. Quelle: nur Forenbeiträge, keine offizielle Apple-Richtlinie.

**App-Store-Richtlinien**
- Update vom 16.10.2026: Abschnitt 1.2 erfasst nicht einvernehmliche intime Bilder, auch KI-generierte. Juni 2026: Entwickler müssen gegen Richtlinien verstoßende Inhalte, z. B. Pornografie, entfernen.
- Ab November 2025 gilt für Creator-Apps (1.2.1a): Altersgrenze und Zugangsbeschränkung. Altersrating 18+ bei häufigen grafischen Sexualinhalten oder Nacktheit.
- Zu Recovery-Apps mit Sexualbezug fand sich keine spezifische Aussage.

**TikTok**
- TikTok-Ads-Policy: sexuell explizite Inhalte und Nacktheit unzulässig. TikTok-Minis-Anforderungen sind strenger.
- Laut NY-AG-Filing wurden die US-Community-Guidelines am 24.09.2026 aktualisiert. Eine Drittquelle nennt ein anderes Datum. Der Wortlaut zu Sexual-Wellness oder Aufklärung wurde nicht verifiziert.
- USC-Studie (älter): „Adult nudity and sexual activities“ ist der häufigste Entfernungsgrund bei Sexualaufklärungs-Videos.

**DSGVO**
- Art. 9 Abs. 1 DSGVO: Gesundheitsdaten und Daten zum Sexualleben sind besondere Kategorien. Nötig sind eine Ausnahme nach Art. 9 Abs. 2 (in der Praxis meist ausdrückliche Einwilligung) und zusätzlich eine Rechtsgrundlage nach Art. 6.
- Datenschutzbehörde Bremen: Die Nutzung einer Gesundheits-App darf nicht an gesetzlich nicht vorgesehene Datenweitergaben gekoppelt werden.
- Speziell zu Sexualleben-Daten in Apps fand sich keine Quelle.

**Medizinprodukt / Heilversprechen**
- Die Einordnung richtet sich nach der vom Hersteller festgelegten Zweckbestimmung (MDR). Lifestyle-Apps ohne medizinischen Zweck sind keine Medizinprodukte. Greift eine App in die Behandlung von Erkrankungen ein, gilt sie als Medizinprodukt (gesund.bund.de).
- Für Heilmittelwerbung gelten HWG (§ 3 Heilversprechen, § 9 Fernbehandlung) und UWG. Zu Sucht-Apps fand sich keine spezifische Quelle.

## Einschätzung

1. **MVP in 2–6 Wochen:** Mit Expo, Supabase und RevenueCat ist ein Kern (Streak, Notfall-Knopf, Logs, Paywall) in 4–6 Wochen realistisch. Das Blocking ist der Engpass. Die Distribution-Freigabe kann Wochen bis Monate dauern und ist nicht garantiert. Plan B: Inhalte ohne Systemsperre (Anleitung zu Content-Blockern, Notfall-Modus) als Launch-Version.
2. **Recht:** Sexualverhalten-Daten sind Art. 9. Empfehlung: Konto-frei, lokale Speicherung, keine Drittanbieter-Analytics mit Inhaltsbezug, ausdrückliche Einwilligung, DSFA prüfen. Store-Rating vermutlich 18+.
3. **Heilversprechen:** Begriffe wie „heilt Sucht“ vermeiden. Besser: Selbsthilfe- und Begleit-Tool, keine Diagnose- oder Therapieversprechen. Sonst droht Medizinprodukt-Status.
4. **TikTok:** Die sichtbaren Wachstumskanäle von Quittr laut Quellen sind Reddit, Influencer und Ads, nicht belegt TikTok. Slideshows und „Tag X“-Formate sind plausibel, aber ohne explizite Bilder und ohne Nacktheit in Thumbnails. Das Risiko einer Drosselung ist real. Der Wortlaut der aktuellen Guidelines muss direkt geprüft werden.

## Offene Punkte
- Starter Story (Quittr) war nicht abrufbar.
- Aktueller TikTok-Guidelines-Wortlaut nicht verifiziert.
- Keine Quelle zu Sucht-Apps und HWG oder zu Sexualleben-Daten nach DSGVO.

## Quellen
- https://www.starterstory.com/quittr-breakdown (nicht abrufbar)
- https://vc.ru/growth/1762617-kak-quittr-dorosli-do-35k-den
- https://adapty.io/paywall-library/quittr/
- https://appgoblin.info/apps/com.nofap
- https://appgoblin.info/apps/com.TasnimAnas.NoFap
- https://appgoblin.info/apps/com.quittrapp.quittr_mobile_application_2
- https://www.stork.ai/blog/the-120kmonth-tiktok-slideshow-hack.md
- https://developer.apple.com/forums/thread/828085
- https://developer.apple.com/forums/thread/826340
- https://developer.apple.com/news/?id=vvzx6cul
- https://9to5mac.com/2026/10/16/apples-new-app-store-rules-crack-down-on-ai-nudification-and-bait-and-switch-apps/
- https://macrumors.com/2026/06/09/app-store-guidelines-low-quality-apps/
- https://developer.apple.com/help/app-store-connect/reference/age-ratings
- https://developer.apple.com/app-store/review/guidelines/
- https://ads.tiktok.com/resources/help/article/tiktok-ads-policy-adult-content
- https://developers.tiktok.com/docs/en/tiktok-minis-content-requirements
- https://ag.ny.gov/sites/default/files/social-media-policy-report/2026-q1q2-tiktok-inc-policy-1.pdf
- https://scalar.usc.edu/works/seggsed/competing-discourses-of-safety
- https://gdpr-text.com/de/read/article-9
- https://www.datenschutz.bremen.de/sixcms/media.php/13/Entschlie%C3%9Fung%20zu%20TOP%2032.pdf
- https://gesund.bund.de/digitale-therapie
- https://www.taylorwessing.com/-/media/taylor-wessing/files/germany/2022/03/medtech_2022_prsentation-medizinprodukte-diga-final.pdf
