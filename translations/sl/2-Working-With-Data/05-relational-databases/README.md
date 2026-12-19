# Delo s podatki: relacijske zbirke podatkov

|![ Sketchnote avtorja [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sl/05-RelationalData.af50f5a3e50f7456.webp)|
|:---:|
| Delo s podatki: relacijske zbirke podatkov – _Sketchnote avtorice [@nitya](https://twitter.com/nitya)_ |

Verjetno ste v preteklosti že uporabljali preglednico za shranjevanje informacij. Imeli ste nabor vrstic in stolpcev, pri čemer so vrstice vsebovale informacije (ali podatke), stolpci pa so opisovali informacije (včasih imenovane metapodatki). Relacijska zbirka podatkov temelji na tem temeljnem načelu stolpcev in vrstic v tabelah, kar omogoča razporeditev informacij v več tabel. Tako lahko obdelujete kompleksnejše podatke, se izognete podvajanju in podatke raziskujete na prilagodljivejše načine. Raziščimo pojme relacijske zbirke podatkov.

## [Preverjanje znanja pred predavanjem](https://ff-quizzes.netlify.app/en/ds/quiz/8)

## Vse se začne s tabelami

Relacijska zbirka podatkov v osnovi temelji na tabelah. Tako kot preglednica je tudi tabela zbirka stolpcev in vrstic. Vrstica vsebuje podatke oziroma informacije, s katerimi želimo delati, na primer ime mesta ali količino padavin. Stolpci opisujejo podatke, ki jih vsebujejo.

Začnimo z raziskovanjem tako, da ustvarimo tabelo za shranjevanje informacij o mestih. Za začetek lahko navedemo njihovo ime in državo. Te podatke lahko shranite v tabelo, kot je prikazano spodaj:

| Mesto     | Država       |
| -------- | ------------- |
| Tokio    | Japonska         |
| Atlanta  | Združene države |
| Auckland | Nova Zelandija   |

Opazite, da imeni stolpcev **Mesto** in **Država** opisujeta shranjene podatke, vsaka vrstica pa vsebuje informacije o enem mestu.

## Pomanjkljivosti pristopa z eno tabelo

Zgornja tabela vam je verjetno precej znana. Dodajmo naši nastajajoči zbirki podatkov še nekaj podatkov – letno količino padavin (v milimetrih). Osredotočili se bomo na leta 2018, 2019 in 2020. Če bi te podatke dodali za Tokio, bi bila tabela videti približno takole:

| Mesto  | Država | Leto | Količina |
| ----- | ------- | ---- | ------ |
| Tokio | Japonska   | 2020 | 1690   |
| Tokio | Japonska   | 2019 | 1874   |
| Tokio | Japonska   | 2018 | 1445   |

Kaj opazite v naši tabeli? Morda ste opazili, da ime in državo mesta vedno znova podvajamo. To lahko zavzame precej prostora, več kopij pa večinoma ni treba imeti. Navsezadnje nas zanima samo eno ime za Tokio.

V redu, poskusimo drugače. Dodajmo nov stolpec za vsako leto:

| Mesto     | Država       | 2018 | 2019 | 2020 |
| -------- | ------------- | ---- | ---- | ---- |
| Tokio    | Japonska         | 1445 | 1874 | 1690 |
| Atlanta  | Združene države | 1779 | 1111 | 1683 |
| Auckland | Nova Zelandija   | 1386 | 942  | 1176 |

S tem se izognemo podvajanju vrstic, vendar se pojavita še dve težavi. Ob vsakem novem letu bi morali spremeniti strukturo tabele. Poleg tega bo pri naraščanju količine podatkov zaradi let v stolpcih težje pridobivati in izračunavati vrednosti.

Zato potrebujemo več tabel in povezave med njimi. Če podatke razdelimo, se lahko izognemo podvajanju in jih obdelujemo na prilagodljivejše načine.

## Pojmi povezav

Vrnimo se k našim podatkom in določimo, kako jih želimo razdeliti. Vemo, da želimo shraniti ime in državo naših mest, zato bo najbolje, da jih shranimo v eni tabeli.

| Mesto     | Država       |
| -------- | ------------- |
| Tokio    | Japonska         |
| Atlanta  | Združene države |
| Auckland | Nova Zelandija   |

Preden ustvarimo naslednjo tabelo, moramo ugotoviti, kako bomo navedli posamezno mesto. Potrebujemo nekakšen identifikator, ID ali (v strokovnem izrazju podatkovnih zbirk) primarni ključ. Primarni ključ je vrednost, s katero prepoznamo določeno vrstico v tabeli. Čeprav bi lahko temeljil na sami vrednosti (na primer na imenu mesta), bi skoraj vedno moral biti številka ali drug identifikator. ID se ne sme nikoli spremeniti, saj bi se s tem povezava prekinila. V večini primerov je primarni ključ oziroma ID samodejno ustvarjena številka.

> ✅ Primarni ključ se pogosto okrajša kot PK

### mesta

| city_id | Mesto     | Država       |
| ------- | -------- | ------------- |
| 1       | Tokio    | Japonska         |
| 2       | Atlanta  | Združene države |
| 3       | Auckland | Nova Zelandija   |

> ✅ V teh tabelah je vsak `city_id` primarni ključ: biti mora enoličen in ne sme imeti vrednosti NULL. Indeks pandas DataFrame, ki ga bomo spoznali pozneje, ni samodejno primarni ključ; pandas dovoljuje podvojene oznake indeksa, razen če jih preverite ali omejite.

Ko ustvarimo tabelo mest, shranimo še podatke o padavinah. Namesto da ponavljamo celoten opis vsakega mesta, se lahko sklicujemo na njegov ID. Tukaj vsakemu zapisu padavin dodelimo `rainfall_id` primarni ključ. Primarni ključ je lahko sestavljen tudi iz več stolpcev: pri eni letni meritvi za posamezno mesto je lahko `(city_id, year)` enolična kombinacija.

### rainfall

| rainfall_id | city_id | Leto | Količina |
| ----------- | ------- | ---- | ------ |
| 1           | 1       | 2018 | 1445   |
| 2           | 1       | 2019 | 1874   |
| 3           | 1       | 2020 | 1690   |
| 4           | 2       | 2018 | 1779   |
| 5           | 2       | 2019 | 1111   |
| 6           | 2       | 2020 | 1683   |
| 7           | 3       | 2018 | 1386   |
| 8           | 3       | 2019 | 942    |
| 9           | 3       | 2020 | 1176   |

Opazite **city_id** stolpec v novo ustvarjeni tabeli **rainfall** . Ta stolpec vsebuje vrednosti, ki se sklicujejo na ID-je v tabeli **cities** . V strokovnem izrazju relacijskih podatkovnih zbirk se temu reče **tuji ključ**; to je primarni ključ iz druge tabele. Lahko si ga predstavljate kot sklic ali kazalec. **city_id** 1 se sklicuje na Tokio.

> [!NOTE] 
> Tuji ključ se pogosto okrajša kot FK

## Pridobivanje podatkov

Ker so naši podatki razdeljeni v dve tabeli, se morda sprašujete, kako jih pridobimo. Če uporabljamo relacijsko zbirko podatkov, kot so MySQL, SQL Server ali Oracle, lahko uporabimo jezik, imenovan strukturirani poizvedovalni jezik oziroma SQL. SQL (včasih izgovorjeno kot »sequel«) je standardni jezik za pridobivanje in spreminjanje podatkov v relacijski zbirki podatkov.

Za pridobivanje podatkov uporabite ukaz `SELECT`. V osnovi **izberete** stolpce, ki jih želite prikazati, **iz** tabele, v kateri so shranjeni. Če bi želeli prikazati samo imena mest, bi lahko uporabili naslednje:

```sql
SELECT city
FROM cities;

-- Output:
-- Tokyo
-- Atlanta
-- Auckland
```

`SELECT` navedete stolpce, `FROM` pa tabele.

> [!NOTE] 
> Sintaksa SQL ne razlikuje med velikimi in malimi črkami, kar pomeni, da `select` in `SELECT` pomenita isto. Vendar pa so lahko stolpci in tabele glede na vrsto zbirke podatkov občutljivi na velikost črk. Zato je priporočljivo, da pri programiranju vedno upoštevate razlikovanje med velikimi in malimi črkami. Pri pisanju poizvedb SQL je običajno, da so ključne besede zapisane z velikimi črkami.

Zgornja poizvedba prikaže vsa mesta. Predstavljajmo si, da želimo prikazati samo mesta na Novi Zelandiji. Potrebujemo nekakšen filter. Ključna beseda SQL za to je `WHERE`, kar pomeni »kjer nekaj velja«.

```sql
SELECT city
FROM cities
WHERE country = 'New Zealand';

-- Output:
-- Auckland
```

## Učni cilji in predpogoji

Z zgoraj predstavljenimi tabelami boste izbirali stolpce, filtrirali vrstice in povezovali zapise s ključi. Za branje ne potrebujete računa ali strežnika zbirke podatkov. Za nalogo uporabite priloženo datoteko SQLite in lokalni odjemalec SQLite; referenčne poizvedbe pojasnjujejo pričakovano število rezultatov in nepovezane vrstice.

## Povezovanje podatkov

Doslej smo pridobivali podatke iz ene same tabele. Zdaj želimo združiti podatke iz tabel **cities** in **rainfall**. To storimo tako, da ju *povežemo* . S tem ustvarimo nekakšen stik med tabelama in ujemamo vrednosti iz stolpca ene tabele z vrednostmi iz stolpca druge.

V našem primeru bomo ujemali stolpec **city_id** v tabeli **rainfall** s stolpcem **city_id** v tabeli **cities**. . Tako bomo vrednost padavin povezali z ustreznim mestom. Vrsta povezave, ki jo bomo uporabili, se imenuje *notranja* povezava, kar pomeni, da vrstice, ki se ne ujemajo z nobeno vrstico v drugi tabeli, ne bodo prikazane. V našem primeru ima vsako mesto podatke o padavinah, zato bodo prikazani vsi podatki.

Pridobimo podatke o padavinah za leto 2019 za vsa naša mesta.

To bomo izvedli v več korakih. Najprej povežemo podatke tako, da navedemo stolpce, ki tvorijo stik – **city_id** kot je bilo prikazano prej.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id;
```

Označili smo dva stolpca, ki ju želimo, in dejstvo, da želimo povezati tabeli prek **city_id**. Zdaj lahko dodamo stavek `WHERE` , da filtriramo podatke in obdržimo samo leto 2019.

```sql
SELECT cities.city,
    rainfall.amount
FROM cities
    INNER JOIN rainfall ON cities.city_id = rainfall.city_id
WHERE rainfall.year = 2019;

-- Output

-- city     | amount
-- -------- | ------
-- Tokyo    | 1874
-- Atlanta  | 1111
-- Auckland |  942
```

## Povzetek

Relacijske zbirke podatkov temeljijo na razdelitvi informacij med več tabel, ki jih nato znova združimo za prikaz in analizo. To omogoča veliko prilagodljivost pri izvajanju izračunov in drugih načinih obdelave podatkov. Spoznali ste temeljne pojme relacijske zbirke podatkov in način povezovanja dveh tabel.

## 🚀 Izziv

Na internetu je na voljo veliko relacijskih zbirk podatkov. Podatke lahko raziskujete z uporabo znanj, ki ste jih pridobili zgoraj.

## [Preverjanje znanja po predavanju](https://ff-quizzes.netlify.app/en/ds/quiz/9)

## Ponovitev in samostojno učenje

Na voljo je več virov na spletnem mestu [Microsoft Learn](https://docs.microsoft.com/learn?WT.mc_id=academic-77958-bethanycheum) s katerimi lahko nadaljujete raziskovanje jezika SQL in pojmov relacijskih zbirk podatkov

- [Opišite pojme relacijskih podatkov](https://docs.microsoft.com//learn/modules/describe-concepts-of-relational-data?WT.mc_id=academic-77958-bethanycheum)
- [Začnite poizvedovati z Transact-SQL](https://docs.microsoft.com//learn/paths/get-started-querying-with-transact-sql?WT.mc_id=academic-77958-bethanycheum) (Transact-SQL je različica jezika SQL)
- [Vsebine o SQL na Microsoft Learn](https://docs.microsoft.com/learn/browse/?products=azure-sql-database%2Csql-server&expanded=azure&WT.mc_id=academic-77958-bethanycheum)

## Naloga

[Prikaz podatkov o letališčih](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->