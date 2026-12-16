# glp1-tracker – Blickwinkel Umsetzung und Wachstum

Stand: 2026-12-13. Acht Suchen (DE/EN). Belege sind mit [B] markiert, Einschätzungen mit [E]. Keine Rechtsberatung.

## 1. Umsetzung in 2–6 Wochen mit KI-Coding

- [B] Vorbild Shotsy: Drittschätzungen für Umsatz schwanken stark (10k bis 350k USD/Monat), keine Firmenangaben. Kostenmodell laut Gründerprofil: kostenlos nutzbar, Premium-Funktionen als Zusatz.
- [E] Machbar als MVP: Expo, Supabase, RevenueCat, Erfassung von Dosis, Injektionsstelle, Nebenwirkungen, Gewicht, Protein, Export als PDF. Realistisch 3–4 Wochen für eine Person mit KI-Coding.
- [E] Der Aufwand steigt bei HealthKit/Health Connect (native Module, Dev-Client statt Expo Go, Berechtigungs-Flows, Testgeräte) und bei der Medikamentenspiegel-Kurve. Health-Sync sollte deshalb nicht in den MVP.
- [E] Pflichtfunktionen für den MVP: Dosis-Log mit Erinnerung, Injektionsstellen-Rotation, Nebenwirkungs-Tagebuch, Gewichtsverlauf, Arztbericht-Export, Datenlöschung und Export (DSGVO). Die Spiegelkurve kann als Sekundärfunktion folgen.

## 2. Regulierung DE/EU

- [B] Gesundheits-Apps sind nicht automatisch Medizinprodukte. Entscheidend ist die Zweckbestimmung. Reine Speicherung oder lexikonartige Information gilt in der Regel nicht als Medizinprodukt. Greift die App in die Behandlung ein, gilt sie als digitales Behandlungsprogramm (Medizinprodukt). Regel 11 (Anhang VIII MDR) stuft Software, die Informationen für diagnostische oder therapeutische Entscheidungen liefert, mindestens in Klasse IIa ein. Die EU-Kommission hat im Dezember 2025 einen Änderungsvorschlag zu Regel 11 vorgelegt.
- [E] Die Spiegelkurve ist das Hauptrisiko. Sie kann als Grundlage für Dosis- oder Injektionsentscheidungen dienen und damit als Medizinprodukt-Funktion gewertet werden. Schutz: keine Dosisempfehlung, keine Warnschwellen mit Handlungsanweisung, Kurve nur als Modell mit Disclaimer, Halbwertszeit-Berechnung transparent. Die Marktbeobachtung zeigt, dass Wettbewerber genau so argumentieren (Glyra: "not a medical device"; Shotsy: "tracking and educational purposes only").
- [B] Heilmittelwerbegesetz: Werbung für verschreibungspflichtige Arzneimittel gegenüber Laien ist nach § 10 HWG verboten. LG München I (Urteil 03.03.2025, 4 HK O 15458/24) untersagte die Bewerbung einer "Abnehmspritze" gegenüber Endverbrauchern. Ein Fragebogen ersetzt nach Ansicht des Gerichts keinen persönlichen Arztkontakt (§ 9 HWG). LG Berlin (laut AKNR-Pressemitteilung, 11.08.2026) untersagte Prominenten-Werbung für ein Abnehmprogramm (§ 11 HWG).
- [E] Für die App bedeutet das: keine Produktnamen als Werbebotschaft (Wegovy, Mounjaro) in Store-Texten und Anzeigen, keine Preis- oder Bezugsangebote, keine Affiliate-Links zu Versandapotheken. Creator-Videos mit Markennennung können als Werbung gelten. Der Begriff "Abnehmspritze" ist ebenfalls heikel.
- [B] DSGVO Art. 9: Gesundheitsdaten sind besondere Kategorie. Verarbeitung braucht ausdrückliche Einwilligung, die sich auf den festgelegten Zweck bezieht. Eine DSFA ist wegen Umfang regelmäßig nötig. Trennung: Schritte und Schlaf gelten oft als Wellness-Daten, Dosis und Nebenwirkungen als Gesundheitsdaten.
- [B] App Store (Guideline 5.1.3): Gesundheitsdaten nicht für Werbung oder Data Mining nutzen und nicht an Datenhändler verkaufen. Keine Speicherung personenbezogener Gesundheitsdaten in iCloud (Auslegung für CloudKit ungeklärt). Nur die nötigen Berechtigungen anfordern und Privacy Labels korrekt ausfüllen.
- [E] Hosting in der EU (Supabase-Region Frankfurt) ist sinnvoll. Ein Datenschutzkonzept mit Auftragsverarbeitungsverträgen für Supabase, RevenueCat und Analytics ist vor Launch nötig.

## 3. Organische Kanäle

- [B] Der Markt ist stark: Suchinteresse für GLP-1 stieg laut Spate um rund 124 Prozent (Zeitraum März 2024 bis Februar 2025). Die Wegovy-Tablette ist seit 1. September 2026 in DE verfügbar. Gesetzliche Kassen zahlen Abnehmmittel nicht, viele Nutzer sind Selbstzahler.
- [B] Viele TikTok-Accounts verlinken Produkte per Affiliate; die Glaubwürdigkeit ist umstritten (MedCity, 2026).
- [E] TikTok/Instagram: Founder-led Content (wie bei Shotsy, Gründerin selbst Patientin) ist die stärkste Kanal-Idee. Ohne Produktnennung der Arzneimittel und ohne Heilversprechen. Risiko: HWG-Verstöße bei Creatorn, die Medikamente nennen.
- [E] Reddit (z. B. r/Abnehmen, r/Semaglutid) und Facebook-Gruppen: Die Suche lieferte keine Belege. Nur mit echter Teilnahme und ohne Eigenwerbung. Moderation verbietet oft Werbung.
- [E] SEO: Suchbegriffe wie "Mounjaro Dosierung" oder "Wegovy Erfahrungen" wurden nicht mit Volumen geprüft. Solche Seiten fallen unter HWG-Werbeverbot und Heilmittel-Themen (YMYL), Ranking ist für eine neue App schwer. Besser: Ratgeber zu Nebenwirkungen, Ernährung, Protein und Arztgespräch, ohne Dosisangaben.
- [E] App-Store-Suche: Begriffe wie "GLP-1 Tracker" und "Abnehm-Tagebuch" sind wahrscheinlich umkämpft (mehrere Konkurrenten im Store). Ein Alleinstellungsmerkmal in DE (deutsche Sprache, Arztbericht, DSGVO-Hosting) ist nötig.

## Fazit

[E] Technisch in 2–6 Wochen als MVP machbar, wenn Health-Sync und Spiegelkurve nicht im ersten Release sind. Das größere Risiko liegt bei HWG und Medizinprodukt-Abgrenzung; eine rechtliche Prüfung vor Store-Launch ist nötig.

## Quellen

- https://www.apotheke-adhoc.de/nachrichten/detail/politik/pietro-lobardi-apotheker-stoppen-werbung-fuer-abnehmspritzen/
- https://www.pharmazeutische-zeitung.de/aknr-stoppt-online-werbung-153947/
- https://www.gesetze-bayern.de/Content/Rtf/Y-300-Z-BECKRS-B-2025-N-2785?all=False
- https://www.doccheck.com/de/detail/articles/52699-werbung-trotz-verbot-die-glp-1-grauzone
- https://www.aknr.de/files/downloads/presse/2026/2026-08-aknr-pietro-lombardi.pdf
- https://www.gesetze-im-internet.de/heilmwerbg/BJNR006049965.html
- https://www.roedl.com/insights/diga-als-medizinprodukt/
- https://www.computerwoche.de/article/2791737/das-sollten-sie-bei-medical-apps-beachten.html
- https://www.vde.com/topics-de/health/beratung/regel-11
- https://www.srd-rechtsanwaelte.de/blog/gesundheitsapps-datenschutz-datensicherheit
- https://developer.apple.com/healthkit
- https://ptkd.com/journal/app-store-health-medical-data-rules-5-1-3
- https://apps.apple.com/app/id6757175913 (Levello, Modellbeschreibung)
- https://apps.apple.com/app/id6772534068 (Glyra, "not a medical device")
- https://apps.apple.com/us/app/-/id6499510249 (Shotsy)
- https://adapty.io/paywall-library/shotsy-glp-1-tracker/
- https://www.revenuecat.com/blog/growth/aja-beckett-shotsy-launched-podcast-2025.md
- https://www.test.de/Abnehmpille-mit-Semaglutid-Die-Wegovy-Pille-kommt-ist-aber-kompliziert-einzunehmen-6326202-0/
- https://medcitynews.com/2026/06/glp-1s-are-a-70-billion-market-so-why-are-patients-still-getting-medical-advice-from-tiktok-influencers/
