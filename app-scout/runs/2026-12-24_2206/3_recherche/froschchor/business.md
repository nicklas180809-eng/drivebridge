# Froschchor: Geld, Technik, Recht, Wachstum (Stand 24.12.2026)

16 Websuchen (10 extended), meist auf Suchzusammenfassungen gestützt, Originalseiten nicht geprüft. [Wissen] = eigenes Vorwissen, hier nicht belegt.

## 1. Geld

**Vergleichswerte**
- Kudoboard: gegründet 2015, kurz nach Start gut 1.000 Nutzer. Geplant war gratis, dann wurde es kostenpflichtig; laut Gründer half das der Wahrnehmung als wertiges Geschenk. Jahrelang bootstrapped und profitabel, Peakspan-Investment 2021, später B2B-Fokus ([Podcast](https://www.bearhugrecruiting.com/podcast/aaron-rubens-episode-11), [About](https://www.kudoboard.com/about-us/)). Umsatzschätzungen (siehe Shortlist) streuen stark.
- GroupGreeting: seit 2009, 11–50 Mitarbeiter, Umsatzschätzung 5,8 Mio. $ ([ZoomInfo](https://www.zoominfo.com/c/groupgreeting/358055392), ungeprüft).
- VidDay: gratis anlegen, Zahlung erst am Ende (5–75 $), nach Eigenangabe über 8 Mio. Nutzer ([App Store](https://apps.apple.com/us/app/vidday-group-video-gift-maker/id6748774475)).
- Deutschland: [Ouvella](https://www.ouvella.com/de/digitale-abschiedskarte) 14,99 € einmalig inkl. Sprachnachricht; [Ocardoo](https://ocardoo.com/produkt/31109/) 8,90–12,90 €.

**Nicht gefunden:** TrustMRR-/Indie-Hackers-Zahlen zu Gruppenkarten, Quoten gratis → bezahlt. Kein Beleg, dass Kleinstteams heute damit nennenswert verdienen.

**Rechnung bei 9,99 € brutto** (Zahlungsgebühr ca. 0,40 € [Wissen]; ohne Werbung, Ertragsteuer)

| Ziel/Monat | mit 19 % USt (ca. 8,00 € netto) | Kleinunternehmer (ca. 9,60 €) |
|---|---|---|
| 1.000 € | 125 Teiche | 105 Teiche |
| 5.000 € | 625 Teiche | 520 Teiche |

5.000 €/Monat sind 60.000 €/Jahr, also über der Kleinunternehmergrenze [Wissen]. Bei angenommen 2–5 % Kaufquote je begonnenem Teich [unbelegt] braucht 1.000 € rund 2.500–6.000 begonnene Teiche monatlich. Geburtstage sind zudem je Kunde selten, Wiederkauf ist schwach.

## 2. Technik

**Mikrofon (größtes Risiko)**
- In-App-Browser auf iOS hatten mit getUserMedia wiederholt Probleme, auch wenn Safari funktioniert ([Apple-Forum](https://developer.apple.com/forums/thread/699479), älter). Instagram/Messenger fragen laut [Entwicklerforum](https://forum.bubble.io/t/defeated-w-microphone-access-inappbrowser-fb-messenger-instagram-limits-access/104984) teils gar nicht nach dem Mikrofon.
- Zu WhatsApp 2025/26 nichts Belastbares. Am ersten Tag auf echten Geräten testen.
- Auswege: In-App-Browser erkennen und "In Safari/Chrome öffnen" anzeigen; Fallback Datei-Upload (`<input type=file accept=audio/* capture>`, auf iOS unzuverlässig [Wissen]).

**Tonhöhe**
- [SoundTouchJS](https://github.com/cutterbl/SoundTouchJS) bietet AudioWorklet mit Formanterhalt; Klang bei Sprache ungeprüft.
- [Rubber Band WASM](https://github.com/delude88/rubberband-web): GPL oder kostenpflichtige Lizenz. Signalsmith Stretch ist MIT ([Hinweis](https://github.com/maniac23/rifftrace/issues/60)).
- Erkennung mit pitchy [Wissen]. Die Schnipsel sind kurz und vorab aufgenommen, also reicht Offline-Verarbeitung.

**Lustig oder schlimm?** [Songify the News](https://en.wikipedia.org/wiki/Songify_the_News) zeigt, dass Sprache auf Melodie komisch sein kann; Alltagssprache ist laut [Ethan Hein](https://ethanhein.substack.com/p/autotune-is-the-news) recht tonal. Dort tragen aber Schnitt, Begleitmusik und Auswahl der besten Stellen viel bei. [Einschätzung] Zufällige Handyaufnahmen ohne Begleitung klingen eher matschig. Nötig: feste Silben ("quak" je Note oder vorgegebene Liedzeile), Instrumentalspur, Rhythmusraster, höchstens 4–6 Stimmen gleichzeitig. Vor jedem Code: 10 echte Aufnahmen offline verarbeiten und Leuten vorspielen.

**Clip-Export:** Canvas plus WebAudio über MediaRecorder; Format je Browser verschieden, für WhatsApp MP4 nötig [Wissen].

**Kosten je Teich:** 20 Schnipsel à 5 s sind unter 1 MB, Verarbeitung im Browser, also wenige Cent oder weniger [Schätzung].

**Aufwand MVP:** 4–6 Wochen [Schätzung], davon 1 Woche Klang-Prototyp und 1 Woche Gerätetests. Videoexport ggf. erst danach.

## 3. Recht

- **"Happy Birthday"**: in der EU seit 1.1.2017 gemeinfrei (Patty Hill † 1946) ([DPMA](https://www.dpma.de/english/our_office/publications/background/worldipday2025/index.html), [Boehmert](https://www.boehmert.de/en/stuttgart-higher-regional-court-on-radio-commercial/)).
- **"Zum Geburtstag viel Glück"**: Melodie frei; ob der deutsche Text eigene Rechte trägt, ist ungeklärt [unbelegt].
- **"Viel Glück und viel Segen": NICHT frei.** Werner Gneist († 1980), geschützt bis Ende 2050; Rechte laut [Liederdatenbank](https://www.liederdatenbank.de/song/27816) bei Bärenreiter. Nicht verwenden. Alternativen: eigene Jingles, alte Volksweisen (je einzeln prüfen).
- **DSGVO**: Aufnahmen sind personenbezogen. Art.-9-Biometrie greift nur bei Verarbeitung zur Identifizierung ([ITMR](https://itmr-legal.de/blog/ki-stimme) u. a.; im Einzelfall prüfen). Nötig: Einwilligung vor Aufnahme, Löschfrist, private Links, Löschknopf. Der öffentliche Welt-Teich braucht Moderation (Beleidigungen, Kinderstimmen).
- **KI-Kennzeichnung**: Art. 50 AI Act gilt seit August 2026 für KI-erzeugte/-manipulierte Inhalte ([Übersicht](https://regstackai.com/wissen/ki-transparenzpflicht-art-50)). [Einschätzung] Klassisches Pitch-Shifting mit sichtbaren Fröschen ist weder KI noch täuschend, also keine Pflicht.
- **Mindestalter**: Art. 8 DSGVO, in Deutschland 16 Jahre ohne Elternzustimmung [Wissen]. Kindergeburtstage nur über Eltern.

## 4. Wachstum

- **Schleife:** Jeder Mitsänger sieht das Produkt. Kudoboard-Gründer: Beitragende legen bald eigene Boards an ([Interview](https://www.bearhugrecruiting.com/podcast/aaron-rubens-episode-11)). Ein K-Faktor ist weder für Kudoboard noch VidDay veröffentlicht. [Einschätzung] K weit unter 1, weil der nächste Anlass Wochen entfernt ist.
- **SEO:** "digitale Abschiedskarte Kollegen" ist von Ouvella und Ocardoo mit eigenen Seiten besetzt. Rund ums Ständchen: [geburtstagsvideo24](https://www.geburtstagsvideo24.de/gruppen-staendchen/) (Anleitung mit Smule/Kapwing), Videotools, KI-Liedgeneratoren. Suchvolumen nicht erhoben.
- **Nähe Konkurrenz:** [Lalula](https://play.google.com/store/apps/details?id=pl.lalula.app&hl=en) (singende Figuren, ohne Freundesstimmen), [GiftSong](https://giftsong.net/) (KI-Lied aus eigener Stimme). Kein Gruppenchor-Anbieter gesehen (nur eine Suche).
- **TikTok/Launch:** Quakende Frösche sind gut zeigbar, Reichweite aber unplanbar [Einschätzung]. Show HN ist laut [Community-Beitrag](https://startupfortune.com/community/show-hn-front-page-traffic-is-a-terrible-growth-metric-without-knowing-the-base) eher Lotterie (Beispiel: 8.000 Besuche, ca. 40 Anmeldungen, 2 Zahler). HN ist zudem englischsprachig und nicht die Geburtstags-Zielgruppe.
- **Eintagsfliege:** Spielzeug-Traffic fällt typischerweise rasch ab ([HN](https://news.ycombinator.com/item?id=2051288)). Der Umsatz muss aus Anlässen kommen, nicht aus dem Welt-Teich.

## Fazit

**Gegen die Idee:** seltene Anlässe, Mikrofon im In-App-Browser, Klang unbewiesen, etablierte Gruppenkarten, keine Belege zur Kaufquote. **Dafür:** kaum laufende Kosten, klare Differenzierung, Zahlungsbereitschaft für Gruppengeschenke belegt. **Empfehlung:** erst Klang- und WhatsApp-Test (wenige Tage), dann entscheiden. 1.000 €/Monat möglich, aber ungewiss; 5.000 € unwahrscheinlich ohne Firmenkunden [Einschätzung].
