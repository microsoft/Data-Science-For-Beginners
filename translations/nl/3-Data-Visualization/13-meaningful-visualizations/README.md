# Betekenisvolle visualisaties maken

|![ Schetsnotitie van [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/nl/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Betekenisvolle visualisaties - _Schetsnotitie van [@nitya](https://twitter.com/nitya)_ |

> "Als je de gegevens maar lang genoeg martelt, bekennen ze alles" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Een van de basisvaardigheden van een datawetenschapper is het vermogen om een betekenisvolle datavisualisatie te maken die helpt bij het beantwoorden van vragen die je mogelijk hebt. Voordat je je gegevens visualiseert, moet je ervoor zorgen dat ze zijn opgeschoond en voorbereid, zoals je in eerdere lessen hebt gedaan. Daarna kun je bepalen hoe je de gegevens het beste kunt presenteren.

In deze les bespreek je:

1. Hoe je het juiste grafiektype kiest
2. Hoe je misleidende grafieken voorkomt
3. Hoe je met kleur werkt
4. Hoe je je grafieken opmaakt voor een goede leesbaarheid
5. Wanneer animatie of 3D de gegevens verduidelijkt en wanneer het ze verhult
6. Hoe je een creatieve visualisatie maakt

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Kies het juiste grafiektype

In eerdere lessen heb je geëxperimenteerd met het maken van allerlei interessante datavisualisaties met Matplotlib en Seaborn voor grafieken. Over het algemeen kun je het [juiste type grafiek](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) voor de vraag die je stelt kiezen met behulp van deze tabel:

| Je wilt:               | Gebruik:                 |
| -------------------------- | ------------------------------- |
| Trends in gegevens over tijd weergeven | Lijn                            |
| Categorieën vergelijken         | Staafdiagram met een nulpunt als basislijn        |
| Totalen en delen vergelijken   | Staafdiagram, gestapeld staafdiagram                |
| Relaties weergeven         | Spreidingsdiagram; gebruik facetten om groepen te vergelijken |
| Verdelingen weergeven         | Histogram, boxplot, vioolplot          |
| Verhoudingen weergeven           | Staafdiagram; cirkel-, ring- of wafelgrafiek voor enkele delen van één geheel |

> ✅ Zet numerieke tekst om in getallen voordat je gaat plotten en controleer eenheden en ontbrekende waarden. Gebruik lijnen alleen wanneer het verbinden van waarnemingen betekenis heeft, bijvoorbeeld bij een tijdreeks; categorienamen vormen niet automatisch een doorlopende schaal.

## Voorkom misleiding

Zelfs als een datawetenschapper zorgvuldig de juiste grafiek voor de juiste gegevens kiest, zijn er genoeg manieren om gegevens zo weer te geven dat ze een bepaald standpunt lijken te bewijzen, vaak ten koste van de gegevens zelf. Er zijn veel voorbeelden van misleidende grafieken en infographics!

[![Hoe grafieken liegen, door Alberto Cairo](../../../../translated_images/nl/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klik op de afbeelding hierboven voor een lezing op een conferentie over misleidende grafieken

Deze grafiek keert de X-as om en laat zo op basis van de datum het tegenovergestelde van de waarheid zien:

![slechte grafiek 1](../../../../translated_images/nl/bad-chart-1.93130f495b748bed.webp)

[Deze grafiek](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) is nog misleidender, omdat je blik naar rechts wordt getrokken en je concludeert dat het aantal COVID-gevallen in de verschillende counties in de loop van de tijd is gedaald. Als je goed naar de datums kijkt, zie je dat ze opnieuw zijn gerangschikt om die misleidende neerwaartse trend te creëren.

![slechte grafiek 2](../../../../translated_images/nl/bad-chart-2.c20e36dd4e6f617c.webp)

In dit voorbeeld worden kleur en een omgekeerde verticale as gebruikt: grotere aantallen sterfgevallen staan lager op de pagina. Daardoor kan een stijging op een daling lijken. Het moment waarop een wet in de grafiek is ingevoerd, bewijst op zichzelf niet dat de wet een verandering heeft veroorzaakt:

![slechte grafiek 3](../../../../translated_images/nl/bad-chart-3.6865d0afac4108d7.webp)

Deze vreemde grafiek laat zien hoe je verhoudingen kunt manipuleren, met hilarisch effect:

![slechte grafiek 4](../../../../translated_images/nl/bad-chart-4.68cfdf4011b45447.webp)

Een **schijnverband** is een ogenschijnlijke statistische samenhang die geen betekenisvol causaal verband aantoont. [Schijnverbanden](https://tylervigen.com/spurious-correlations) laat dit zien met tijdreeksen die niets met elkaar te maken hebben, zoals echtscheidingspercentages en margarineconsumptie. Een Reddit-groep verzamelt ook [misleidende of verwarrende grafieken](https://www.reddit.com/r/dataisugly/top/?t=all).

Het is belangrijk om te begrijpen hoe gemakkelijk je blik door misleidende grafieken kan worden bedrogen. Zelfs als de datawetenschapper goede bedoelingen heeft, kan de keuze voor een verkeerd grafiektype, zoals een cirkeldiagram met te veel categorieën, misleidend zijn.

## Kleur

In de grafiek over vuurwapengeweld in Florida hierboven zag je hoe kleur een extra betekenislaag aan grafieken kan toevoegen, vooral aan grafieken die niet zijn gemaakt met bibliotheken zoals Matplotlib en Seaborn, die met verschillende geteste kleurbibliotheken en -paletten worden geleverd. Als je zelf een grafiek maakt, verdiep je dan een beetje in [kleurentheorie](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Vertrouw niet alleen op kleur. Voeg rechtstreekse labels, goed te onderscheiden markers of lijnstijlen, voldoende contrast en een tekstuele samenvatting of gegevenstabel toe. Tooltips moeten informatie aanvullen, niet vervangen wat ook zonder aanwijzen beschikbaar is.

Kleuren hebben in verschillende culturen en contexten uiteenlopende betekenissen; rood betekent niet altijd gevaar en groen niet altijd succes. Leg de kleurbetekenis uit met labels in plaats van te verwachten dat lezers die zelf afleiden.

Kies een palet dat past bij het type variabele:

| Variabele | Palet | Voorbeeld |
| --- | --- | --- |
| Ongeordende categorieën | Onderscheidende kleuren zonder impliciete rangorde | Vogelsoorten |
| Geordende numerieke waarden | Sequentieel: een duidelijke overgang van licht naar donker | Productie van laag naar hoog |
| Waarden rond een betekenisvol middelpunt | Divergerend: twee richtingen vanaf een neutraal middelpunt | Verandering onder of boven nul |

## Je grafieken opmaken voor een goede leesbaarheid

Grafieken zijn niet betekenisvol als ze niet leesbaar zijn. Kies een formaat waarbij labels goed leesbaar blijven. Heeft een categorische variabele veel lange labels, zoals namen van staten, gebruik dan horizontale staven of verdeel de grafiek in kleinere panelen.

Geef je assen een label, voeg zo nodig een legenda toe en bied tooltips voor een beter begrip van de gegevens.

Zijn labels lang, probeer ze dan af te breken voordat je ze draait. [De 3D-toolkit van Matplotlib](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) kan driedimensionale gegevens plotten, maar perspectief kan punten verbergen en vergelijkingen vertekenen. Geef de voorkeur aan een tweedimensionale weergave of kleine panelen, tenzij de derde dimensie nodig is om je vraag te beantwoorden.

![3D-grafieken](../../../../translated_images/nl/3d.0cec12bcc60f0ce7.webp)

## Animatie en 3D-grafieken

Animatie kan lezers helpen een overgang te volgen, maar kan ook afleiden of het moeilijker maken om vergelijkingen te onthouden. Bied pauzeknoppen, houd rekening met voorkeuren voor minder beweging en geef bij het ontwerpen van een geanimeerde grafiek een statische samenvatting.

Een historisch voorbeeld is het project van de Guardian *Bussed Out*, dat interactieve kaarten en grafieken combineert met een artikel dat je kunt doorbladeren om programma's te onderzoeken die mensen zonder huisvesting door de Verenigde Staten verplaatsen. Zie dit als een voorbeeld van storytelling, niet als een actuele handleiding voor het instellen van een bibliotheek.

![vervoer per bus](../../../../translated_images/nl/busing.7b9e3b41cd4b981c.webp)

> "Bussed Out: How America Moves its Homeless" van [de Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisaties door Nadieh Bremer en Shirley Wu

Hoewel deze les niet diep genoeg ingaat op deze krachtige visualisatiebibliotheken om ze volledig te onderwijzen, kun je zelf aan de slag met D3 in een Vue.js-app en een bibliotheek gebruiken om het boek "Dangerous Liaisons" als een geanimeerd sociaal netwerk weer te geven.

> *Les Liaisons Dangereuses* (1782), van Choderlos de Laclos, is een **briefroman**: een verhaal dat wordt verteld aan de hand van brieven. De personages zijn onder anderen de burggraaf de Valmont en de markiezin de Merteuil. Door afzenders en ontvangers in kaart te brengen, kun je onderzoeken wie met wie communiceert, zonder de grafiek te beschouwen als een volledig beeld van het verhaal.

Je maakt een webapp met [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 en de compatibiliteitsbuild van Vue. Een **knoop** stelt een personage voor; een **verbinding**, of kant stelt een brief voor. Een krachtsimulatie verplaatst knopen om een leesbare indeling te maken. Als je knopen versleept, veranderen hun posities, niet de onderliggende correspondentiegegevens. Afstanden zijn keuzes voor de indeling, geen metingen van vriendschap of belang.

De oudere grafiekcomponent is voor deze oefening behouden en wordt niet gepresenteerd als een native Vue 3-implementatie. Gebruik de afhankelijkheden die in het project zijn vastgelegd in plaats van versies uit een externe tutorial te installeren. De geanimeerde weergave biedt geen volledig toegankelijk alternatief: voeg bij aanpassing voor anderen een tabel met afzenders en ontvangers en een tekstuele samenvatting toe.

![liaisons](../../../../translated_images/nl/liaisons.7b440b28f6d07ea4.webp)

## Project: Maak met D3.js een grafiek van een netwerk

> Deze lesmap bevat een `solution` map met het voltooide project ter referentie.

1. Volg de instructies in het bestand README.md in de hoofdmap van de startmap. Zorg dat NPM en Node.js op je computer zijn geïnstalleerd voordat je de afhankelijkheden van je project installeert.

2. Open de `starter/src` map. Je vindt er een `assets` map met een .json-bestand waarin alle brieven uit de roman zijn opgenomen, genummerd en voorzien van een aanduiding 'to' en 'from'.

3. Vul de code in `components/Nodes.vue` aan om de visualisatie mogelijk te maken. Zoek de methode met de naam `createLinks()` en voeg de volgende code toe.

Maak een opzoektabel van de naam van elk personage naar de ID van de bijbehorende knoop en maak vervolgens één verbinding per brief. Namen moeten exact overeenkomen: in de dataset wordt consequent `Cécile Volanges`gebruikt, ook bij brief 1 (waarvan de schrijfwijze van de bron was `Cécile de Volanges`). Controleer beide eindpunten voordat je een verbinding maakt; vervang een onbekende naam nooit door knoop nul en gebruik nooit de eindpunten van de voorgaande brief opnieuw.

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

`Map.has` maakt onderscheid tussen een onbekende naam en de geldige ID `0`. Vervanging van `this.links` voorkomt ook dubbele verbindingen als je de grafiek opnieuw opbouwt. De referentieoplossing haalt dit algoritme naar `src/graph.mjs` zodat het zonder browser kan worden getest. Voer vanuit deze lesmap het volgende uit `node --test tests/graph.test.mjs`: beide datasets moeten 176 correct geïdentificeerde verbindingen voor 15 personages opleveren. Brieven tussen dezelfde personages blijven afzonderlijke verbindingen.

Lees voor optionele achtergrondinformatie over JavaScript-arrays en browsergebeurtenissen de cursus van Microsoft: [Web Development for Beginners](https://github.com/microsoft/Web-Dev-For-Beginners). Dit is een aanvulling op de visualisatieoefening, geen vervanging ervan.

Voer uit `npm run serve` vanuit de startmap en bekijk de grafiek. Vergelijk meerdere verbindingen met de briefgegevens voordat je het netwerk interpreteert.

## 🚀 Uitdaging

Verken het internet en ontdek misleidende visualisaties. Hoe misleidt de auteur de gebruiker, en is dat opzettelijk? Probeer de visualisaties te corrigeren zodat ze laten zien hoe ze eruit zouden moeten zien.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Herhaling en zelfstudie

Hier zijn enkele artikelen over misleidende datavisualisatie:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Bekijk deze visualisaties van historische bezittingen en voorwerpen:

https://handbook.pubpub.org/

Lees dit artikel over hoe animatie je visualisaties kan versterken:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Opdracht

[Maak je eigen visualisatie op maat](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->