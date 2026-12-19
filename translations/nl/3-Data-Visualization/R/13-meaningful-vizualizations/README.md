# Betekenisvolle visualisaties maken

|![ Sketchnote door [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/nl/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| Betekenisvolle visualisaties - _Sketchnote door [@nitya](https://twitter.com/nitya)_ |

> "Als je de gegevens lang genoeg martelt, bekennen ze alles" -- [Ronald Coase](https://en.wikiquote.org/wiki/Ronald_Coase)

Een van de basisvaardigheden van een datawetenschapper is het vermogen om een betekenisvolle datavisualisatie te maken die helpt bij het beantwoorden van vragen die je mogelijk hebt. Voordat je je gegevens visualiseert, moet je ervoor zorgen dat ze zijn opgeschoond en voorbereid, zoals je in eerdere lessen hebt gedaan. Daarna kun je gaan bepalen hoe je de gegevens het beste kunt presenteren.

In deze les herhaal je:

1. Hoe je het juiste grafiektype kiest
2. Hoe je misleidende grafieken voorkomt
3. Hoe je met kleur werkt
4. Hoe je je grafieken opmaakt zodat ze goed leesbaar zijn
5. Wanneer animatie of 3D helpt en wanneer het de gegevens verhult
6. Hoe je een creatieve visualisatie maakt

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## Kies het juiste grafiektype

In eerdere lessen heb je ggplot2 en base R gebruikt om grafieken te maken. Kies het [juiste type grafiek](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) voor de vraag die je stelt aan de hand van deze tabel:

| Je wilt:               | Gebruik:                 |
| -------------------------- | ------------------------------- |
| Gegevenstrends in de tijd weergeven | Lijn                            |
| Categorieën vergelijken         | Staafdiagram met een nulpunt als basis        |
| Totalen en onderdelen vergelijken   | Staafdiagram, gestapeld staafdiagram                |
| Relaties weergeven         | Spreidingsdiagram; gebruik facetten om groepen te vergelijken |
| Verdelingen weergeven         | Histogram, boxplot, vioolplot          |
| Proporties weergeven           | Staafdiagram; cirkel-, donut- of wafelgrafiek voor enkele onderdelen van één geheel |

> ✅ Zet numerieke tekst om in getallen voordat je gaat plotten en controleer de eenheden en ontbrekende waarden. Gebruik lijnen alleen als het betekenisvol is om waarnemingen met elkaar te verbinden, bijvoorbeeld bij een tijdreeks; categorienamen vormen niet automatisch een doorlopende schaal.

## Voorkom misleiding

Zelfs als een datawetenschapper zorgvuldig het juiste diagram voor de juiste gegevens kiest, zijn er genoeg manieren om gegevens zo weer te geven dat ze een bepaald punt lijken te bewijzen, vaak ten koste van de gegevens zelf. Er zijn veel voorbeelden van misleidende grafieken en infographics!

[![How Charts Lie van Alberto Cairo](../../../../../translated_images/nl/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 Klik op de afbeelding hierboven voor een conferentielezing over misleidende grafieken

In deze grafiek is de X-as omgekeerd om het tegenovergestelde van de waarheid weer te geven, op basis van de datum:

![slechte grafiek 1](../../../../../translated_images/nl/bad-chart-1.596bc93425a8ac30.webp)

[Deze grafiek](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) is nog misleidender, omdat je blik naar rechts wordt getrokken en je daardoor concludeert dat het aantal COVID-gevallen in de verschillende counties in de loop der tijd is gedaald. Als je goed naar de datums kijkt, zie je dat ze zijn herschikt om die misleidende dalende trend te creëren.

![slechte grafiek 2](../../../../../translated_images/nl/bad-chart-2.62edf4d2f30f4e51.webp)

In dit voorbeeld worden kleur en een omgekeerde verticale as gebruikt: hogere dodentallen staan lager op de pagina. Daardoor kan een stijging op een daling lijken. Het tijdstip waarop een wet in de grafiek wordt weergegeven, bewijst op zichzelf niet dat die wet een verandering heeft veroorzaakt:

![slechte grafiek 3](../../../../../translated_images/nl/bad-chart-3.e201e2e915a230bc.webp)

Deze merkwaardige grafiek laat op hilarische wijze zien hoe je proporties kunt manipuleren:

![slechte grafiek 4](../../../../../translated_images/nl/bad-chart-4.8872b2b881ffa96c.webp)

Een **schijncorrelatie** is een ogenschijnlijk statistisch verband dat geen betekenisvolle causale relatie aantoont. [Spurious Correlations](https://tylervigen.com/spurious-correlations) illustreert dit met niet-gerelateerde tijdreeksen, zoals echtscheidingscijfers en margarineconsumptie. Een Reddit-groep verzamelt ook [misleidende of verwarrende grafieken](https://www.reddit.com/r/dataisugly/top/?t=all).

Het is belangrijk om te begrijpen hoe gemakkelijk je met misleidende grafieken op het verkeerde been kunt worden gezet. Zelfs als de datawetenschapper goede bedoelingen heeft, kan een slechte grafiekkeuze, zoals een cirkeldiagram met te veel categorieën, misleidend zijn.

## Kleur

In de grafiek over 'Florida gun violence' hierboven zag je hoe kleur een extra betekenislaag aan grafieken kan toevoegen, vooral aan grafieken die niet zijn gemaakt met bibliotheken zoals ggplot2 en RColorBrewer, die met verschillende getoetste kleurenbibliotheken en paletten worden geleverd. Als je zelf een grafiek maakt, verdiep je dan een beetje in [kleurentheorie](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ Vertrouw niet alleen op kleur. Voeg directe labels, goed te onderscheiden markers of lijnstijlen, voldoende contrast en een tekstuele samenvatting of gegevenstabel toe. Tooltips zijn een aanvulling en geen vervanging voor informatie die ook zonder aanwijzen beschikbaar is.

Kleuren hebben in verschillende culturen en contexten uiteenlopende betekenissen; rood betekent niet altijd gevaar en groen niet altijd succes. Leg de betekenis uit met labels in plaats van te verwachten dat lezers die zelf afleiden.

Kies een palet dat past bij het soort variabele:

| Variabele | Palet | Voorbeeld |
| --- | --- | --- |
| Ongeordende categorieën | Onderscheidende kleuren zonder een impliciete rangorde | Vogelsoorten |
| Geordende numerieke waarden | Sequentieel: een duidelijke overgang van licht naar donker | Productie van laag naar hoog |
| Waarden rond een betekenisvol middelpunt | Uiteenlopend: twee richtingen vanaf een neutraal midden | Verandering onder of boven nul |

## Je grafieken opmaken voor betere leesbaarheid

Grafieken zijn niet betekenisvol als ze niet leesbaar zijn. Kies een formaat waarbij labels goed leesbaar blijven. Als een categorische variabele veel lange labels heeft, zoals namen van staten, gebruik dan horizontale staven of verdeel de grafiek over kleinere panelen.

Geef je assen een label, voeg zo nodig een legenda toe en bied tooltips voor een beter begrip van de gegevens.

Als labels lang zijn, probeer ze dan af te breken voordat je ze draait. Het optionele [plot3D-pakket](https://cran.r-project.org/web/packages/plot3D/index.html) kan driedimensionale gegevens plotten, maar door perspectief kunnen punten verborgen raken en vergelijkingen vertekend worden. Kies liever voor een tweedimensionale weergave of kleine panelen, tenzij de derde dimensie je vraag beantwoordt. Voor deze les hoef je plot3D niet te installeren.

![3D-grafieken](../../../../../translated_images/nl/3d.db1734c151eee87d.webp)

## Animatie en 3D-grafieken

Animatie kan lezers helpen een overgang te volgen, maar kan ook afleiden of het moeilijker maken om vergelijkingen te onthouden. Bied pauzeknoppen aan, houd rekening met voorkeuren voor minder beweging en geef bij het ontwerpen van een geanimeerde grafiek ook een statische samenvatting.

Een historisch voorbeeld is *Bussed Out*, van The Guardian, waarin interactieve kaarten en grafieken worden gecombineerd met een artikel dat je door te scrollen leest. Het onderzoekt programma's die mensen zonder vaste woonplek naar andere locaties in de Verenigde Staten verplaatsen. Beschouw dit als een voorbeeld van storytelling, niet als een actuele handleiding voor het instellen van een bibliotheek.

![vervoer per bus](../../../../../translated_images/nl/busing.8157cf1bc89a3f65.webp)

> "Bussed Out: How America Moves its Homeless" van [The Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). Visualisaties door Nadieh Bremer & Shirley Wu

Deze les gaat niet diep genoeg in op het onderwijzen van deze krachtige visualisatiebibliotheken, maar probeer D3 eens uit in een Vue.js-app. Gebruik een bibliotheek om een visualisatie van het boek "Dangerous Liaisons" weer te geven als een geanimeerd sociaal netwerk.

> *Les Liaisons Dangereuses* (1782), van Choderlos de Laclos, is een **briefroman**: een verhaal dat wordt verteld in brieven. De personages zijn onder anderen de Vicomte de Valmont en de Marquise de Merteuil. Door afzenders en ontvangers in kaart te brengen, kun je onderzoeken wie met wie communiceert, zonder de grafiek te beschouwen als een volledig beeld van het verhaal.

Je maakt een webapp met [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 en de compatibiliteitsbuild van Vue. Een **node** staat voor een personage; een **link**, of edge staat voor een brief. Een krachtsimulatie verplaatst de nodes om een leesbare indeling te maken. Als je nodes versleept, veranderen hun posities, niet de onderliggende correspondentiegegevens. Afstanden zijn keuzes voor de indeling en geen metingen van vriendschap of belang.

De oudere grafiekcomponent is behouden voor deze oefening en wordt niet gepresenteerd als een native Vue 3-implementatie. Gebruik de afhankelijkheden die in het project zijn opgenomen in plaats van versies uit een externe tutorial te gebruiken. De geanimeerde weergave biedt geen volledig toegankelijk alternatief: voeg bij gebruik voor anderen een tabel met afzenders en ontvangers en een tekstuele samenvatting toe.

![liaisons](../../../../../translated_images/nl/liaisons.90ce7360bcf84765.webp)

## Project: maak met D3.js een grafiek van een netwerk

> Dit R-traject deelt de JavaScript- [startcode](../../13-meaningful-visualizations/starter/README.md) en [oplossing](../../13-meaningful-visualizations/solution/README.md) met het Python-traject; er zijn geen afzonderlijke lokale webapps.

1. Volg de instructies in de hierboven gelinkte gedeelde README voor de startcode. Zorg dat je npm en een ondersteunde versie van Node.js hebt voordat je de afhankelijkheden van het project installeert.

2. Open `3-Data-Visualization/13-meaningful-visualizations/starter/src`De `assets` map bevat de brieven, genummerd en voorzien van een annotatie 'to' en 'from'.

3. Vul `createLinks()` in `components/Nodes.vue` met behulp van de onderstaande opzoektabel. Namen moeten exact overeenkomen; beide datasets gebruiken consequent `Cécile Volanges` (ook bij brief 1, oorspronkelijk gespeld als `Cécile de Volanges`).

Maak een opzoektabel van personagenamen naar node-ID's en maak vervolgens één item in de `links` array per brief. Wijs onbekende namen af in plaats van een brief stilzwijgend aan het verkeerde personage te koppelen:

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

Controleer of de waarde voorkomt met `Map.has`: de node-ID `0` is geldig, maar een onbekende naam moet een fout opleveren in plaats van de eindpunten van de vorige brief opnieuw te gebruiken. Bij opnieuw opbouwen wordt de array vervangen in plaats van dat er dubbele edges ontstaan. Zie de [gedeelde les](../../13-meaningful-visualizations/README.md) voor de regressieopdracht voor de grafiek en de verwachte 176 links tussen 15 nodes.

Voer `npm run serve` uit vanuit de gedeelde map met startcode en bekijk de grafiek. Vergelijk enkele links met de briefgegevens voordat je het netwerk interpreteert.

## 🚀 Uitdaging

Verken het internet en ontdek misleidende visualisaties. Hoe misleidt de auteur de gebruiker, en is dat opzettelijk? Probeer de visualisaties te corrigeren zodat ze laten zien hoe ze eruit zouden moeten zien.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## Herhaling en zelfstudie

Hier zijn enkele artikelen over misleidende datavisualisatie om te lezen:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

Bekijk deze visualisaties van historische bezittingen en artefacten:

https://handbook.pubpub.org/

Lees dit artikel over hoe animatie je visualisaties kan verbeteren:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## Opdracht

[Maak je eigen visualisatie op maat](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->