# pflegekreis – Blickwinkel: Umsetzung und Wachstum

Kennzeichnung: **[Beleg]** = aus Suchergebnissen mit URL belegt. **[Einschätzung]** = mein Urteil, nicht belegt.

## 1. Umsetzung als Solo-MVP (2–6 Wochen)

**[Beleg]** Der Pflegegrad-Antrag ist formlos bei der Pflegekasse möglich; die Begutachtung dauert laut einer Quelle etwa eine Stunde, Fristen nennen Quellen uneinheitlich (fünf Wochen bzw. 25 Arbeitstage). https://www.aok.de/pk/pflegegrad-beantragen/pflegebegutachtung/

**[Einschätzung]** Machbar mit Expo, Supabase und Stripe, wenn der Umfang klein bleibt. Pflicht für ein MVP:
- Familienkreis mit Einladungslink und Rollen (Hauptpflegeperson, Geschwister, Lesezugriff)
- Gemeinsame Aufgaben und Termine (Arztbesuche, Medikamente)
- Pflegetagebuch
- Checkliste Pflegegrad, Entlastungsbetrag, Verhinderungspflege
- Dokumentenablage für Bescheide
- Push-Erinnerungen
- Stripe-Abo

Nicht im MVP: DiPA-Zertifizierung, Abrechnung, Pflegedienst-Anbindung.

## 2. Regulierung

**Datenschutz (Art. 9 DSGVO).** **[Beleg]** Gesundheitsdaten sind besondere Kategorien; Verarbeitung braucht z. B. ausdrückliche Einwilligung (Art. 9 Abs. 2 lit. a). https://gdpr-text.com/de/read/article-9 Eine Datenschutz-Folgenabschätzung (Art. 35) ist bei großflächiger Verarbeitung solcher Daten wahrscheinlich nötig (Quelle: Suchergebnis dr-datenschutz.de, nicht vollständig gelesen). **[Einschätzung]** Supabase in einer EU-Region mit AV-Vertrag, Stripe nur für Abrechnungsdaten. Die Konferenz der Datenschutzaufsichten hat einen Beschluss zu cloudbasierten Gesundheitsanwendungen (2023); Inhalt nicht geprüft: https://www.Datenschutzkonferenz-online.de/media/dskb/2023_11_06_Beschluss_cloudbasierte_digitale_Gesundheitsanwendungen.pdf

**Medizinprodukt.** **[Beleg]** Die Suche fand keine Aussage zur Klasse I. **[Einschätzung]** Ein Koordinations-, Aufgaben- und Tagebuch-Tool ohne Diagnose- oder Therapiebezug fällt wahrscheinlich nicht unter die MDR. Sobald Empfehlungen zu Pflegegrad, Medikamenten oder Dosierungen hinzukommen, wird die Abgrenzung kritisch. Das sollte vor Launch juristisch geprüft werden.

**DiPA.** **[Beleg]** DiPA sind im Verzeichnis des BfArM zu führen, damit Pflegekassen sie erstatten; das Verzeichnis ist seit Ende 2022 offen. https://gesund.bund.de/digitale-pflegeanwendungen https://www.aerzteblatt.de/nachrichten/139566/BfArM-Liste-fuer-digitale-Pflegeanwendungen-ist-eroeffnet Laut Bundesgesundheitsministerium (Stand Januar 2025) waren noch keine DiPA gelistet; das ist möglicherweise veraltet. **[Einschätzung]** Eine DiPA-Zulassung ist für einen Solo-Gründer im ersten Jahr kaum realistisch. Die Datenstruktur sollte aber früh so geplant werden, dass eine spätere Antragstellung möglich bleibt.

## 3. Leistungsdaten (wichtig für Inhalte)

**[Beleg]** Der Entlastungsbetrag beträgt 2026 bis zu 131 Euro monatlich; ein gemeinsamer Jahresbetrag für Verhinderungs- und Kurzzeitpflege liegt bei 3.539 Euro. https://www.bundesgesundheitsministerium.de/fileadmin/Dateien/3_Downloads/P/Pflegeversicherung_Leistungsbeitraege/Uebersicht_Leistungsbetraege_2026.pdf Eine Pflegereform ist im Gange; die Quellen widersprechen sich, ob Kürzungen gekippt wurden. https://www.berliner-zeitung.de/article/pflegereform-union-und-spd-kippen-umstrittene-kuerzungen-10667076 **[Einschätzung]** Die Inhalte müssen mit Stand-Datum versehen und leicht aktualisierbar sein, sonst veralten sie.

## 4. Wachstum

**Netzwerkeffekt.** **[Einschätzung]** Stark: Jede eingeladene Person (Geschwister, Partner) wird Nutzer und Multiplikator. Die Einladung braucht eine klare Einwilligung, weil Gesundheitsdaten der gepflegten Person geteilt werden. Der Ersteller muss die Rolle und Sichtbarkeit steuern können.

**SEO.** **[Beleg]** Pflegegrad-Ratgeber sind stark besetzt (Apotheken Umschau, AOK, Verbraucherportale). Ein Suchvolumen für "Pflegegrad beantragen" konnte ich nicht ermitteln. **[Einschätzung]** Suchvolumen per Semrush prüfen. Der Wettbewerb um Ratgeber-Keywords ist hoch; Werkzeug-Seiten (Checklisten, Rechner) haben bessere Chancen.

**Facebook-Gruppen.** **[Beleg]** Die Gruppe "Pflegende Angehörige" (Verein) gilt als größte altersunabhängige öffentliche Gruppe; eine Präsentation von 2019 nennt 8.065 Mitglieder einer Gruppe. https://www.pflegewegweiser-nrw.de/sites/default/files/pdf/3133-social-media.pdf **[Einschätzung]** Gezielte Werbung in Gruppen ist meist unerwünscht und wird moderiert; Empfehlungen durch Moderatorinnen sind wirksamer.

**Pflegestützpunkte, Selbsthilfe.** **[Beleg]** Pflegestützpunkte beraten kostenlos zu Antrag und Widerspruch. https://www.aok.de/pk/pflegegrad-beantragen/pflegebegutachtung/ **[Einschätzung]** Pflegestützpunkte als Empfehlungsstelle sind der stärkste organische Kanal, da sie Betroffenen die Frage stellen, wie sie Angehörige koordinieren.

**YouTube/TikTok.** **[Beleg]** Keine belastbaren Reichweitenzahlen gefunden. **[Einschätzung]** Pflege-Creator sind eine plausible Partnerschaft, aber ohne Daten nicht bewertbar.

**Zahlen zur Zielgruppe.** **[Beleg]** Laut Destatis waren 2025 knapp 5,7 Mio. Menschen pflegebedürftig, davon 86 % zu Hause; eine andere Quelle nennt ca. 6 Mio. Ende 2025. https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_N079_23.html Eine Zahl zu Angehörigen zu Hause (7,1 Mio., BMG-Angabe) steht nur in einem Sekundärbericht. https://www.aerzteblatt.de/news/pflege-durch-angehorige-im-hauslichen-umfeld-nimmt-zu-e3244665-d640-4da0-9e3e-791086958f7c Die Shortlist nennt ca. 5 Mio.; die Zahl sollte angepasst werden.

## 5. Fazit

**[Einschätzung]** Technisch in 2–6 Wochen als Familien-MVP machbar. Der Engpass ist Datenschutz (Art. 9, AV-Vertrag, Einwilligungsflow), nicht die Medizinprodukt-Frage, solange keine Empfehlungen gegeben werden. Wachstum hängt an Einladungen innerhalb der Familie und an Empfehlungen durch Pflegestützpunkte, nicht an Werbung.

## Quellen

- https://www.aok.de/pk/pflegegrad-beantragen/pflegebegutachtung/
- https://www.bundesgesundheitsministerium.de/fileadmin/Dateien/3_Downloads/P/Pflegeversicherung_Leistungsbeitraege/Uebersicht_Leistungsbetraege_2026.pdf
- https://www.berliner-zeitung.de/article/pflegereform-union-und-spd-kippen-umstrittene-kuerzungen-10667076
- https://gesund.bund.de/digitale-pflegeanwendungen
- https://www.aerzteblatt.de/nachrichten/139566/BfArM-Liste-fuer-digitale-Pflegeanwendungen-ist-eroeffnet
- https://gdpr-text.com/de/read/article-9
- https://www.Datenschutzkonferenz-online.de/media/dskb/2023_11_06_Beschluss_cloudbasierte_digitale_Gesundheitsanwendungen.pdf
- https://www.pflegewegweiser-nrw.de/sites/default/files/pdf/3133-social-media.pdf
- https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_N079_23.html
- https://www.aerzteblatt.de/news/pflege-durch-angehorige-im-hauslichen-umfeld-nimmt-zu-e3244665-d640-4da0-9e3e-791086958f7c
