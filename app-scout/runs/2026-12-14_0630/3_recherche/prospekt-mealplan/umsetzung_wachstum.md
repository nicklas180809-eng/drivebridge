# prospekt-mealplan: Blickwinkel umsetzung_wachstum

Stand: 2026-12-14. Insgesamt 5 Websuchen. Belege sind mit Quelle gekennzeichnet, Einschätzungen stehen separat.

## Belege

**Datenquellen**
- Keine offizielle, öffentlich dokumentierte API von Offerista, marktguru oder kaufDA gefunden.
- kaufDA: Betreiber laut Datenschutzerklärung ist die Bonial International GmbH. Dort wird keine Partner-Schnittstelle beschrieben.
- Auf dem Markt gibt es einen Apify-Scraper für kaufda.de-Prospekte. Der Anbieter wirbt damit, dass kein Login nötig ist. Ob das AGB-konform ist, habe ich nicht geprüft.
- marktguru: Ein inoffizielles Open-Source-Tool (udondan/marktguru) bietet eine lokale, rein lesende API. Es stammt nicht von marktguru.

**Rechtslage (§ 87b UrhG)**
- Zu Prospekt-Scraping habe ich keine Entscheidung gefunden.
- BGH "Automobil-Onlinebörse" (I ZR 159/10, laut Quelle 22.6.2011): Bei frei zugänglichen Datenbanken ohne koordiniertes Vorgehen kein Verstoß. Die Quelle nennt die Aktenzeichen; ich habe die Urteile selbst nicht geprüft.
- BGH "Zweite Zahnarztmeinung II" (I ZR 196/08): Schutz setzt einen wesentlichen Teil der Datenbank voraus.
- Die gefundene Rechtsprechung ist älter. 2024 bis 2026 habe ich nichts gefunden.

**Konkurrenz und Vorbilder**
- Bring!: Seit Ende Oktober 2024 digitale Handzettel von Kaufland, Penny und Netto Marken-Discount integriert. Rezepte kommen von Partnern. Einen Wochenplan habe ich nicht belegt gefunden. Die Nutzerzahl (2,3 Mio.) stammt von Bring selbst.
- kaufDA: Kostenloser Lidl-Wochenplan mit Rezepten und Einkaufsliste.
- meinprospekt: Lidl hatte zum Abrufzeitpunkt keine Rezeptangebote. Die verlinkte Broschüre ist von Ende Juli bis Anfang August 2026 und damit veraltet.
- REWE-App: Digitale Prospekte, Rezepte und Einkaufsliste, Angebote lassen sich übertragen.

**Wachstum**
- TikTok: Ich habe keine Belege für Formate wie "Wocheneinkauf unter 50 €" gefunden. Gefunden habe ich nur ein REWE-Video zu einem Wocheneinkauf unter 30 €, das wegen der geringen Menge kritisiert wurde.
- SEO: Die Suche zeigt viele Rezeptseiten der Händler und kaufDA-Magazin-Artikel zu "günstig kochen" (unter 5 € pro Gericht). Die Konkurrenz ist also stark.

**Kosten KI**
- Die Quellen zu OpenAI-Preisen widersprechen sich, auch bei den Modellnamen. Eine verlässliche Zahl pro Anfrage habe ich nicht.
- Die Kosten entstehen vor allem durch Output-Tokens. Eine Obergrenze (max_completion_tokens) hilft beim Budget.
- Zu Expo und React Native habe ich keine Belege gefunden.

## Einschätzung

1. **Datenweg:** Der sauberste MVP-Weg ist, dass Nutzer Prospektfotos hochladen und ein LLM die Angebote extrahiert. Damit vermeidet man systematisches Abgreifen fremder Datenbanken. Ob die Nutzung von Prospektinhalten für Dritte unproblematisch ist, sollte eine Anwältin oder ein Anwalt prüfen. Scraping halte ich für rechtlich und vertraglich riskant. Als Wachstumspfad lohnt eine Anfrage bei Bonial oder Offerista.
2. **MVP in 2 bis 6 Wochen:** Mit Expo ist das machbar, wenn der Umfang klein bleibt: Foto-Extraktion, Rezepterzeugung, Einkaufsliste. Der LLM-Schlüssel muss über ein kleines Backend laufen und darf nicht in der App stecken. Die Zeitschätzung ist meine Annahme, nicht belegt.
3. **Wachstum:** Ein wöchentlicher Anlass ist plausibel, weil sich Prospekte wöchentlich ändern. Das Problem: Lidl-Wochenplan, Bring! und REWE-App sind kostenlos. Die App braucht also einen klaren Unterschied, etwa ein festes Budgetziel oder regionale Angebote. TikTok-Formate sind plausibel, aber nicht belegt. SEO-Seiten zu "Angebote diese Woche Rezepte" konkurrieren mit starken Händler- und Magazinseiten.

## Quellen

- https://www.kaufda.de/Datenschutz
- https://apify.com/bovi/kaufda-circulars
- https://skillsmp.com/creators/udondan/marktguru
- https://www.gesetze-im-internet.de/urhg/__87b.html
- https://www.otto-schmidt.de/blog/it-recht-blog/sind-datenbanken-gegen-screen-scraping-geschutzt-ITBLOG0001400.html
- https://lebensmittelpraxis.de/handel-aktuell/41800-angebotskommunikation-bring-integriert-handzettel-von-kaufland-penny-und-netto.html
- https://www.mobiflip.de/bring-vom-prospekt-direkt-auf-die-einkaufsliste/
- https://www.kaufda.de/insights/lidl-plant-fuer-dich-erhalte-kostenlos-deinen-individuellen-essensplan/
- https://www.meinprospekt.de/angebote/rezept/lidl
- https://www.heidelberg24.de/verbraucher/rewe-vegan-woche-einkauf-unter-30-euro-supermarkt-verbaucher-facebook-kritik-discounter-kunden-video-zr-92311418.html
- https://www.kaufda.de/insights/guenstig-kochen-3-gerichte-fuer-unter-5-euro/
- https://developers.openai.com/api/docs/pricing
