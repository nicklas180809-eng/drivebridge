# nachlassmappe – Blickwinkel umsetzung_wachstum

**Fazit:** Ein schlanker MVP (geführte Checkliste, Vorlagen, Notfallkontakt) ist in 2–6 Wochen mit KI-Coding machbar; ein echter Ende-zu-Ende-Tresor mit Totmannschalter ist dagegen deutlich riskanter und sollte nicht im ersten Release stehen. Die Suchvolumina konnte ich nicht ermitteln, daher ist der SEO-Hebel unbelegt.

## Belege (Recherche)

- **Vorsorgevollmacht:** keine gesetzliche Formpflicht; Schriftform wird aus Beweisgründen empfohlen, notarielle Beurkundung gilt als sicherste Variante, Beglaubigung auch durch Betreuungsbehörde möglich.
- **Patientenverfügung:** Schriftform nach § 126 BGB (Unterschrift), geregelt in §§ 1901a/1901b BGB.
- **Testament:** § 2247 BGB verlangt eigenhändiges Schreiben und Unterschreiben; Ort/Datum nur Soll-Vorschrift. OLG München (23.07.2024): Adressaufkleber genügt nicht.
- **RDG:** Rechtsberatung ist Tätigkeit in fremden Angelegenheiten, die eine rechtliche Prüfung des Einzelfalls erfordert; Vorsorgevollmacht wird als Beispiel genannt. Vordrucke ohne individuelle Beratung gelten als unkritisch; Kooperation mit RDG-Lizenznehmern ist ein Weg. BGH 2021 zu einem Vertragsgenerator: nur Schlagzeile gesehen, Begründung ungeprüft.
- **Digitaler Nachlass:** Passwortmanager mit Notfallzugang gilt als Kern; Vollmacht sollte über den Tod hinaus gelten; Passwörter nicht an Dienstleister, nur Aufbewahrungsort mitteilen; E-Mail-Konto priorisieren. Google (Inaktivitätsmanager) und Apple (Nachlasskontakt) bieten Plattformfunktionen.
- **DSGVO:** Gesundheitsdaten sind nach Art. 9 Abs. 1 verboten, außer Ausnahme (meist Einwilligung, Art. 9 Abs. 2 lit. a). Ende-zu-Ende-Verschlüsselung wird als Empfehlung genannt, nicht als allgemeine Pflicht; Sicherheitsbasis ist Art. 32 DSGVO.
- **Wettbewerb:** Trust & Will ist ein US-Unternehmen (San Diego); Quellen nennen Series-C-Funding mit $25M+ bzw. $33M+ (je nach Quelle). Everplans und ein deutscher Marktführer ließen sich nicht belegen. DigitalWill (CircleIt) existiert im deutschen App Store.
- **Suchvolumen:** nicht ermittelt. Die Treffer zeigen starke Konkurrenz durch Behörden (Bayerisches Justizministerium "Der große Vorsorgeberater", gesund.bund.de) und Vorlagenanbieter (pflege.de, wonder.legal).
- **Bestatter/Hospizvereine:** keine belastbare Quelle zu Kooperationen gefunden. Notfallmappen von Unikliniken zeigen das Format, existieren also bereits.

## Einschätzung

- **MVP (2–6 Wochen):** realistisch für Checkliste, Vorlagen, Dokumentenablage, Erinnerungen, PDF-Export und Notfallkontakt mit gestuftem Zugang. Schwer: echte E2E-Verschlüsselung mit Schlüsselwiederherstellung für Erben, Totmannschalter-Logik (Fristen, Rückbestätigung) und ein Sicherheitsaudit vor Launch. Empfehlung: Tresor zunächst mit clientseitiger Verschlüsselung, Schlüssel beim Nutzer, klarer Hinweis.
- **RDG:** Vorlagen und Organisation sind unkritisch. Heikel werden individuelle Empfehlungen ("Sie sollten ...") oder automatisch erzeugte, einzelfallbezogene Vollmachtstexte. Inhalte sollten anwaltlich geprüft sein; vor Launch Rechtsrat einholen.
- **Formvorschriften:** Die App darf nicht suggerieren, dass digital erstellte Verfügungen oder Testamente gültig sind. Ausdruck, Unterschrift und Notar-Verweis einplanen.
- **DSGVO:** Einwilligung für Gesundheitsdaten, EU-Hosting (Supabase-Region), AV-Verträge mit Supabase und Stripe, Löschkonzept.
- **Organische Kanäle:** SEO plausibel, aber ohne Suchvolumen unbelegt und gegen Behörden und Vorlagenportale umkämpft. Differenzierung eher über die Erbenperspektive und den digitalen Teil. Bestatter und Hospizvereine plausibel, aber nicht belegt. Finanz-Creator sind bei einem Vertrauensthema heikel. Weiterempfehlung durch Erben kommt erst nach dem Todesfall und ist selten; Hebel sind Notfallkontakte, die in die App eingeladen werden.

## Quellen

- https://www.heidelberg.de/site/Heidelberg2021/get/documents_E-825062184/heidelberg/Objektdatenbank/50/PDF/50_pdf_Merkblatt_vorsorgevollmacht_betreuungsverfuegung.pdf
- https://www.fps-law.de/sites/default/files/documents/pdf/80002118.pdf
- https://www.justiz.bayern.de/media/pdf/broschueren/der_grosse_vorsorgeberater_5._auflage_august_2025.pdf
- https://notare.bayern.de/media/fkcpf31k/infobroschuere_6_patientenverfuegung_2023.pdf
- https://www.haufe.de/id/beitrag/2-vorsorgevollmacht-betreuungsverfuegung-patientenver-a-gesetzliche-formvorschriften-und-geschaeftsfaehigkeit-HI15783005.html
- https://www.gesetze-im-internet.de/bgb/__2247.html
- https://www.gesetze-bayern.de/Content/Rtf/Y-300-Z-BECKRS-B-2024-N-20208?all=False
- https://www.cash-online.de/a/rechtsberatung-2-367819/
- https://www.versicherungsbote.de/id/4890954/Generationenberatung-Kommentar/
- https://www.lto.de/recht/legal-tech/l/legal-tech-rechtsdienstleistungsgesetz-legal-chatbots-vertragsgeneratoren
- https://www.gesetze-im-internet.de/rdg/__1.html
- https://www.finanztip.de/erben-vererben/digitaler-nachlass/
- https://www.verbraucherzentrale.de/digitaler-nachlass
- https://mlp.de/lebenssituationen/privatleben-und-familie/wer-erbt-eigentlich-meine-online-konten/index.html
- https://www.dr-datenschutz.de/digitale-gesundheit-patientendatenschutz/
- https://trustandwill.com/learn/trust-and-will-series-c-funding
- https://www.wikipedia.org/wiki/Trust_%26_Will
- https://gesund.bund.de/vorsorge-fuer-den-ernstfall
- https://www.pflege.de/pflegegesetz-pflegerecht/vollmachten-verfuegungen/patientenverfuegung/
- https://www.wonder.legal/de/modele/vorsorgevollmacht
- https://www.ukw.de/fileadmin/uk/patienten/Notfallmappe.pdf
