# Karastusjookide kasumid

## Juhised

Ettevõtte [Coca-Cola Co arvutustabelist](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) puuduvad mõned arvutused. Esmalt ava Excelis või LibreOffice Calc'is eraldi koopia. Lihtne lahutamine ja `AVERAGE` on mõlemas toetatud, kuigi vormindus võib erineda. Hoia makrod keelatuna; see harjutus neid ei vaja.

Sinu ülesanne on:

1. Arvuta 2015., 2016., 2017. ja 2018. majandusaasta brutokasumid
    - Brutokasum = netotegevustulud - müüdud kaupade maksumus
1. Arvuta kõigi brutokasumite keskmine. Proovi teha seda funktsiooniga.
    - Keskmine = brutokasumite summa jagatud majandusaastate arvuga (10)
    - Dokumentatsioon funktsiooni [AVERAGE kohta](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Andmeallika tunnustus Yiyi Wangile](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Hindamiskriteeriumid

Suurepärane | Piisav | Vajab parandamist
--- | --- | -- |
Kõigi nelja puuduva kasumi arvutamiseks kasutatakse valemeid, kümne aasta keskmises viidatakse kümnele arvulisele kasuminäitajale ning üht tulemust kontrollitakse sõltumatult | Kasumid ja keskmine on õiged, kuid valemid või sõltumatu kontroll puuduvad | Puuduvad aastad, vale lahutamine või keskmise arvutamisel vale vahemik |

## Võrdlusmeetod

Sisesta iga majandusaasta veergu `=<revenue cell>-<cost cell>` selle brutokasumi reale, seejärel täida nelja puuduva aasta lahtrid. Kasuta `=AVERAGE(<ten gross-profit cells>)` kokkuvõtte jaoks ning kontrolli, et vahemikus oleks kümme arvu, mitte silte või tühje lahtreid. Vali täidetud lahter, et kontrollida, kas viited osutavad **samale aastale**. `SUM` Nende kümne kasumi summa jagatuna 10-ga peaks andma tulemuseks `AVERAGE`.

Komplekti kuuluvas töövihikus sisesta `=I4-I5` lahtrisse `I6` ja täida kuni `L6`. Eeldatavad kasumid (miljonit USD) on **26,812**, **25,398**, **22,155**, ja **20,086**. Valemiga `C8`, `=AVERAGE(C6:L6)` saadakse tulemuseks **25 061,2 miljonit USD**. Kontrolli `=SUM(C6:L6)/10` sõltumatult. Need väärtused kirjeldavad 2009.–2018. majandusaastat, mitte ettevõtte praegust finantsseisu.

Salvesta eraldi täidetud töövihik ja esita neli kasuminäitajat, kümne aasta keskmine, valemiviited ning ekraanipilt või ligipääsetav tekstieksport. ZIP-konteineri edukas avamine ei kinnita valemite ümberarvutamist.

Korratavate hooldaja tehtavate kontrollide jaoks käivita `python 2-Working-With-Data/tests/validate_spreadsheets.py` hoidla juurkaustast, kui LibreOffice Calc ja Poppler (`pdftotext` on `pdftoppm`) installitud. See täidab ajutised koopiad ja arvutab need ümber, muudab üht tulude sisendväärtust, et kontrollida sõltuvate tulemuste uuenemist, ning kontrollib eraldi 16. õppetüki diagramminäidet. Aruanded ja renderdatud failid salvestatakse kausta `2-Working-With-Data/tests/artifacts/spreadsheets-*`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->