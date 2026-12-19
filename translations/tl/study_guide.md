# Gabay sa pag-aaral: magkaroon ng kumpiyansa sa paggamit ng data

Maligayang pagdating! Hindi mo kailangang maunawaan ang buong larangan ng data science bago
ka magsimula. Magsimula sa isang tanong na mahalaga sa iyo, pag-aralan ang isang maliit na halimbawa,
at gamitin ang iyong natutuhan upang magtanong nang mas mahusay.

Tinutulungan ka ng gabay na ito na sundan ang [kurikulum na may 20 aralin](README.md#lessons).
Kasama ito ng mga aralin, hindi kapalit ng kanilang mga paliwanag,
dataset, pagsusulit o takdang-aralin. Gumawa ng sarili mong mga tala habang nag-aaral.

## Panimula

Gumagamit ang data science ng mga obserbasyon upang suriin ang mga tanong. Halimbawa, ang isang listahan
ng pang-araw-araw na temperatura ay makatutulong sa iyo na ilarawan ang isang linggo, ngunit hindi nito maipapaliwanag ang lahat ng
dahilan kung bakit nagbago ang panahon. Ang pag-aaral na ibukod ang ipinapakita ng data sa
hindi nito mapatutunayan ay kasinghalaga ng pag-aaral na magsulat ng code.

Magsisimula ka sa mga tanong at responsableng paggamit ng data bago lumipat sa paghahanda, mga chart
at komunikasyon. Ipinapakilala ng mga susunod na aralin ang mga serbisyo sa cloud at machine
learning, kung saan natututo ang isang program ng mga pattern mula sa mga halimbawa. Unahin ang mga lokal na
gawain; hindi mo kailangan ng Azure account upang magsimula.

## Mga layunin sa pag-aaral

Ang layunin ay maipaliwanag ang iyong mga pagpili, hindi lamang makagawa muli ng isang output. Ang isang kapaki-pakinabang na
resulta ay kinabibilangan ng tanong, ginamit na data, mga hakbang na ginawa mo at mga limitasyon
ng iyong konklusyon.

Gamitin ang mga sumusunod na layunin upang suriin ang iyong pag-unlad. Kung may isa pang hindi pamilyar,
balikan ang aralin nito at sumubok ng mas maliit na halimbawa bago magpatuloy.

- **Magtanong ng kapaki-pakinabang**: Tukuyin kung ano ang gusto mong matutuhan at kung ang
  mga magagamit na obserbasyon ay makatutulong na masagot ito.
- **Gumamit ng data nang responsable**: Suriin ang pahintulot, privacy at posibleng bias,
  na nangangahulugang sistematikong pagbaluktot sa data o sa paraan ng iyong pagbibigay-kahulugan dito.
- **Ihanda at siyasatin ang mga obserbasyon**: Hanapin ang mga nawawalang value, ihambing ang mga grupo at
  pumili ng mga kalkulasyong angkop sa tanong.
- **Ipaliwanag nang malinaw ang isang resulta**: Pumili ng angkop na chart, ilarawan ang mga yunit nito
  at iwasang sabihing pinatutunayan ng isang ugnayan ang sanhi at bunga.
- **Gawing maaaring ulitin ang iyong gawain**: Magtala ng sapat na impormasyon upang maulit ng ibang tao
  ang iyong mga hakbang gamit ang parehong data at software.

## Mahalagang pundasyon

Magsimula sa [gabay sa pag-install](INSTALLATION.md), pagkatapos ay patakbuhin ang isa sa mga
[pambungad na halimbawa](examples/README.md). Ang maliliit na program na ito ay nagbibigay sa iyo ng
pagkakataong suriin ang iyong setup bago magbukas ng mas mahabang notebook.

Pinagsasama ng notebook ang mga paliwanag at mga code cell na maaaring patakbuhin. Ang *kernel* nito ay
ang prosesong nagpapatakbo ng code at nagtatanda ng mga value sa pagitan ng mga cell. Ang pag-restart
ng kernel at pagpapatakbo ng mga cell nang sunod-sunod ay nakatutulong na matuklasan ang mga hakbang na hindi sinasadyang
umaasa sa isang naunang eksperimento.

- **Mga pangunahing kaalaman sa Python**: Magsanay sa pag-imbak ng mga value, paggamit ng listahan ng mga item at pagtawag
  ng function, na isang pinangalanang operasyon na maaaring tumanggap ng mga input at magbalik ng
  resulta. Pinauunlad ng Aralin 07 ang mga ideyang ito sa halip na ituro ang lahat tungkol sa Python.
- **Isang hiwalay na environment**: Gamitin ang Python environment na nakadokumento para sa kurso,
  isang koleksiyon ng mga package na nakahiwalay sa iyong iba pang proyekto. Sundin ang
  mga suportadong bersyon at paalala sa seguridad sa gabay sa pag-install sa halip na
  mag-install ng anumang bersyong nagkataong available.
- **Isang lugar para sa iyong gawain**: Panatilihing hiwalay ang iyong mga tala at kopya ng pagsasanay sa
  mga reperensiyang solusyon. Huwag mag-commit ng mga credential, pribadong rekord o nabuong
  output kapag nagbabahagi ng fork.

## Planuhin ang iyong landas

Nagmumungkahi ang kurso ng sampung linggo, na may dalawang aralin bawat linggo. Ituring ito bilang
gabay sa pagpaplano sa halip na deadline: maaaring kailanganin ng estadistika o ng bagong programming tool
ang dagdag na sesyon ng pag-aaral.

Nagbibigay ang talahanayan ng isang maliit na resulta na maaari mong hangarin sa bawat yugto. Kumpletuhin din ang
mga gawain ng mismong aralin; hindi pinapalitan ng maiikling checkpoint na ito ang
takdang-aralin o gabay nito sa pagmamarka.

| Linggo | Mga aralin | Isang kapaki-pakinabang na checkpoint |
| --- | --- | --- |
| 1 | [01: Pagbibigay-kahulugan sa data science](1-Introduction/01-defining-data-science/README.md) at [02: Etika](1-Introduction/02-ethics/README.md) | Sumulat ng tanong at tukuyin kung sino ang maaaring maapektuhan ng paggamit ng data. |
| 2 | [03: Pagbibigay-kahulugan sa data](1-Introduction/03-defining-data/README.md) at [04: Estadistika at probabilidad](1-Introduction/04-stats-and-probability/README.md) | Ilarawan ang mga uri ng value sa isang dataset at ipaliwanag ang isang buod nang hindi nagsasabing may ugnayang sanhi at bunga. |
| 3 | [05: Relational na data](2-Working-With-Data/05-relational-databases/README.md) at [06: Non-relational na data](2-Working-With-Data/06-non-relational/README.md) | Ipaliwanag kung kailan angkop sa isang tanong ang magkakaugnay na talahanayan o mga rekord na hugis-dokumento. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) at [08: Paghahanda](2-Working-With-Data/08-data-preparation/README.md) | Mag-load ng talahanayan, siyasatin ang mga nawawalang value at ipaliwanag ang isang pasya sa paglilinis. |
| 5 | [09: Mga dami](3-Data-Visualization/09-visualization-quantities/README.md) at [10: Mga distribusyon](3-Data-Visualization/10-visualization-distributions/README.md) | Ihambing ang mga grupo at ipakita kung paano nakakalat ang mga sukat. |
| 6 | [11: Mga proporsyon](3-Data-Visualization/11-visualization-proportions/README.md) at [12: Mga ugnayan](3-Data-Visualization/12-visualization-relationships/README.md) | Lagyan ng label ang paghahambing ng bahagi sa kabuuan at ipaliwanag kung bakit hindi patunay ng sanhi at bunga ang korelasyon. |
| 7 | [13: Makabuluhang mga visualization](3-Data-Visualization/13-meaningful-visualizations/README.md) at [14: Siklo ng buhay ng data science](4-Data-Science-Lifecycle/14-Introduction/README.md) | Pumili ng chart para sa isang audience at itala kung saan nanggaling ang data. |
| 8 | [15: Pagsusuri](4-Data-Science-Lifecycle/15-analyzing/README.md) at [16: Komunikasyon](4-Data-Science-Lifecycle/16-communication/README.md) | Maglahad ng isang natuklasan kasama ang sumusuportang ebidensiya at mga limitasyon nito. |
| 9 | [17: Mga konsepto ng cloud](5-Data-Science-In-Cloud/17-Introduction/README.md) at [18: Low-code machine learning](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Ipaliwanag kung kailan nakatutulong ang mga resource sa cloud at tukuyin ang mga pahintulot, gastos at pangangailangan sa paglilinis ng mga ito. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) at [20: Mga halimbawa sa totoong mundo](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Ihiwalay ang training (pagkatuto ng mga pattern) sa inference (paggamit ng sinanay na model upang gumawa ng mga prediksiyon), at suriin ang isang pahayag tungkol sa totoong mundo. |

Bilang alternatibong wika para sa pag-plot, ang
[track ng R visualization](3-Data-Visualization/R/README.md) ay sumasaklaw sa mga aralin 09-12.
Gamitin ang sarili nitong mga tagubilin sa setup; hindi ini-install ng isang gumaganang Python environment ang R.

## Bumuo ng rutina sa pag-aaral ng aralin

Mayroon ka na ngayong landas sa kurso. Pinadadali ng isang nauulit na rutina
ang pagtukoy kung ang isang kahirapan ay dulot ng bagong ideya, data o iyong setup.

Subukan ang parehong pagkakasunod-sunod sa bawat aralin. Ang mga pagsusulit ay pagkakataong mapansin
kung ano ang kailangang balikan, hindi dahilan upang magmadali o ihambing ang iyong bilis sa
bilis ng iba.

1. **Subukan ang pagsusulit bago ang aralin** at itala ang anumang hindi pamilyar na termino.
2. **Basahin ang aralin sa maliliit na seksiyon**, na ipinapaliwanag ang bawat bagong ideya sa sarili mong
   mga salita bago kopyahin ang code nito.
3. **Patakbuhin ang halimbawa sa nakadokumentong environment at working directory nito**.
   Ang working directory ay ang folder na ginagamit upang tukuyin ang mga relative file path.
4. **Baguhin ang isang input at hulaan ang magiging resulta**. Ihambing ang iyong prediksiyon sa
   aktuwal na nangyari, pagkatapos ay subukan ang takdang-aralin bago buksan ang solusyon nito.
5. **Sagutan ang pagsusulit pagkatapos ng aralin at magtala ng maikling pagninilay**: ano ang gumana,
   ano ang ikinagulat mo at ano ang gusto mong balikan.

Kung minsan, sadyang hindi tinatapos ang isang cell ng pagsasanay. Gamitin ang
mga tagubilin ng aralin at ang [gabay sa pag-validate](VALIDATION.md) upang maibukod ang isang
TODO para sa mag-aaral sa isang reperensiyang halimbawa na dapat gumana nang walang pagbabago.

## Magsanay ng isang maliit na kalkulasyon

Bago gumamit ng mas malaking dataset, subukan ang isang kalkulasyong maaari mong suriin nang mano-mano.
Ang tatlong masa ng ibon sa ibaba ay **mga inimbentong value sa gramo para sa pagsasanay**, hindi
mga obserbasyon mula sa dataset ng ibon ng kurso o isang sample ng totoong populasyon.

Patakbuhin ang bawat halimbawa sa sarili nitong Python cell. Kasama sa bawat block ang mga input na
kailangan nito, kaya maaari mo rin itong patakbuhin nang hiwalay. Bibilangin muna natin ang mga obserbasyon,
pagkatapos ay kakalkulahin ang mean ng mga ito, at sa huli ay gagawing maaaring gamitin muli ang kalkulasyon.

### Hakbang 1: bilangin ang mga obserbasyon

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Ang mga square bracket ay lumilikha ng isang *listahan*, isang nakaayos na koleksiyon ng mga value.
`len` ang nagbibilang ng mga item nito, at `print` ang nagpapakita ng resulta: `3`. Isipin ito bilang
pagsuri kung ilang sukat ang nasa isang recording sheet bago ito ibuod.

### Hakbang 2: kalkulahin ang mean

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

Ang *mean* ay ang kabuuan ng mga sukat na hinati sa bilang ng mga ito.
Dito, ang `20 + 35 + 45` ay `100`, at ang `100 / 3` ay humigit-kumulang `33.3` gramo.
Maaari mo ring isipin ang pantay na paghahati ng kabuuang masa sa tatlong obserbasyon.

Ipinapakita ng program ang `Mean mass: 33.3 g`. Ang `f` bago ang mga panipi
ay nagbibigay-daan upang lumitaw sa teksto ang isang value sa loob ng mga brace; ang `:.1f` ay nagpapakita ng isang digit
pagkatapos ng decimal point. Hindi binabago ng pag-round sa display ang nakaimbak na kalkulasyon.

### Hakbang 3: gamitin muli ang kalkulasyon

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` ang nagtatakda ng isang function, at ang `masses` ang nagbibigay ng pangalan sa listahang ibinigay kapag ito ay
tinawag. Ang `return` ang nagbabalik ng nakalkulang mean sa tumawag dito. Ang resulta ay
pa ring `Mean mass: 33.3 g`, ngunit maaari mo nang gamitin muli ang parehong operasyon sa ibang
listahan ng mga sukat na numerikal sa gramo.

`if not masses` ang sumusuri kung walang laman ang listahan. Sa kasong iyon, ang
`raise ValueError(...)` ay humihinto na may malinaw na mensahe sa halip na maghati sa zero.
Ang listahang walang laman ay hindi nangangahulugang zero ang mean; nangangahulugan itong walang makakalkulang mean
mula sa mga ibinigay na obserbasyon.

## Pagsasama-sama ng lahat

Sinusunod ng maliit na halimbawa ang parehong pattern ng mas malaking pagsusuri: magtanong,
suriin ang mga obserbasyon, magsagawa ng angkop na kalkulasyon at ipaliwanag
kung ano ang kahulugan ng resulta. Nagdaragdag ng mga tool sa prosesong ito ang isang chart o sinanay na model;
hindi nito inaalis ang pangangailangan ng pagpapasya.

Gamitin ang paulit-ulit na prosesong ito upang pag-ugnayin ang mga seksiyon ng kurso. Mahalaga sa kabuuan nito ang pahintulot, privacy at posibleng
bias, at ang hindi inaasahang resulta ay maaaring magbalik sa iyo sa iyong
orihinal na tanong.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

Gumagamit ang diagram ng Mermaid, isang text-based na format ng diagram na sinusuportahan ng GitHub.
Kung ang source nito ang ipinapakita ng iyong reader sa halip na isang guhit, basahin ang mga hakbang bilang:
tanong, data, paghahanda, pagsusuri, komunikasyon, at pagkatapos ay isa pang tanong.

## Ginabayang pagsasanay

Nakabilang ka na ng mga obserbasyon at nakalkula ang isang mean. Ngayon, baguhin ang mga input
upang makita kung aling mga bahagi ng resulta ang nakadepende sa data at alin ang nakadepende sa
pagkakasunod-sunod nito.

Gumawa ng prediksiyon bago ang bawat pagbabago, pagkatapos ay patakbuhin muli ang ikatlong halimbawa.
Panatilihin ang mga orihinal na value sa iyong mga tala upang maihambing mo ang mga resulta sa halip
na subukang alalahanin ang mga ito.

1. Idagdag ang `100` sa listahan ng pagsasanay. Hulaan kung tataas o bababa ang mean.
2. Ibalik ang mga orihinal na value at ayusin muli ang mga ito bilang `[45, 20, 35]`. Hulaan
   kung binabago ng muling pag-aayos ang mean.
3. Subukan ang `mean_mass([])` pagkatapos tukuyin ang function. Basahin ang error message
   at ipaliwanag kung bakit magiging mapanlinlang ang pagbabalik ng zero.
4. Sumulat ng dalawang pangungusap: isa na naglalarawan sa nakalkulang mean at isa pa na
   nagpapaliwanag kung bakit hindi mailalarawan ng mga inimbentong obserbasyong ito ang lahat ng ibon.

Bilang susunod na hakbang gamit ang aktuwal na data ng kurso, subukan ang
[mga halimbawa ng pag-load at pagsusuri](examples/README.md). Suriin ang pinagmulan ng data ng mga ito,
mga paglalarawan ng column at mga yunit bago bigyang-kahulugan ang isang value.

## Paliwanag ng solusyon

Ihambing ang iyong pangangatwiran sa mga paliwanag na ito pagkatapos subukan ang pagsasanay.
Kapaki-pakinabang na ebidensiya ang isang hindi inaasahang resulta: suriin ang mga input value at ang
operasyon bago ipagpalagay na kailangan mo ng mas komplikadong paraan.

Kayang hawakan ng parehong function ang unang dalawang pagbabago dahil tumatanggap ito ng listahan bilang
input. Sadyang sinusubukan ng ikatlong pagbabago ang pagsusuri nito sa input na walang laman; ang
error na iyon ay inaasahan, hindi palatandaang may sira ang iyong installation.

- **Pagdaragdag ng mas malaking obserbasyon**: Ang kabuuan ay nagiging `200` at ang bilang
  ay nagiging `4`, kaya ang mean ay `50.0 g`. Maaaring baguhin nang malaki ng mas malaking value
  ang mean, kaya isa itong dahilan upang siyasatin din ang distribusyon.
- **Pagbabago ng pagkakasunod-sunod**: Nananatiling `100` at `3`ang kabuuan at bilang, kaya ang
  ipinapakitang mean ay nananatiling `33.3 g`.
- **Pag-aalis ng lahat ng obserbasyon**: Naglalabas ang function ng `ValueError` na may
  `Provide at least one mass in grams.` Mangolekta o magbigay ng mga balidong obserbasyon
  bago kalkulahin ang mean.
- **Pagpapaliwanag ng limitasyon**: Maaari mong isulat, "Ang mean ng tatlong value na ito
  para sa pagsasanay ay humigit-kumulang 33.3 g. Inimbento ang mga ito para sa pagsasanay na ito, kaya hindi nila
  pinatutunayan ang mean na masa ng anumang populasyon ng ibon."

## Pagsusuri ng kaalaman

Huminto upang ipaliwanag ang mga ideyang ito nang hindi tumitingin sa code. Ang kakayahang magbigay
ng paliwanag sa simpleng pananalita ay isang kapaki-pakinabang na paraan upang suriin kung
nauunawaan mo ang kalkulasyon.

Kung hindi malinaw ang isang sagot, balikan ang maliit na halimbawa sa halip na magdagdag ng iba pang
tool. Maaari mong ihambing ang iyong pangangatwiran sa mga iminumungkahing sagot sa ibaba.

1. Bakit hindi dapat magbigay ng mean na zero ang listahang walang laman?
2. Kung may dalawang sukat na karaniwang sabay na tumataas, pinatutunayan ba nito na ang isa ang sanhi ng
   pagbabago ng isa pa?

<details>
<summary>Ihambing ang iyong pangangatwiran</summary>

Ang listahang walang laman ay hindi naglalaman ng mga obserbasyon. Ang zero ay isang posibleng resulta ng pagsukat,
hindi kapalit ng nawawalang ebidensiya.

Hindi. Maaaring sumasalamin ang isang ugnayan sa iba pang impluwensiya, sa paraan ng
pagpili sa mga obserbasyon, o sa pagkakataon. Nangangailangan ng karagdagang ebidensiya at
angkop na disenyo ng pag-aaral upang maitatag ang sanhi at bunga.

</details>

## Ipagdiwang ang iyong pag-unlad at pumili ng susunod na hakbang

Mayroon ka nang landas sa pag-aaral, paulit-ulit na gawain sa aralin, at isang maliit na kalkulasyon
na kaya mong ipaliwanag at iakma. Panatilihin ang mga gawi na ito habang lumalaki ang mga dataset:
siyasatin ang input, suriin ang operasyon, at sabihin ang mga limitasyon ng resulta.

Ituloy muna ang susunod na aralin sa kurikulum bago magdagdag ng isa pang platform.
Nangangailangan ang mga aktibidad sa cloud ng sarili nilang mga pahintulot at paglilinis, at ang matagumpay na
lokal o awtomatikong pagsusuri ay hindi nagpapatunay na ang bawat naka-host na serbisyo ay
available sa iyong account.

- **Palalimin ang kaalaman sa klasikal na machine learning**: Magpatuloy sa
  [Machine Learning for Beginners](https://github.com/microsoft/ML-For-Beginners)
  kapag gusto mo pang magsanay sa pagpili at pagsusuri ng mga modelo.
- **Tuklasin ang mas malawak na mga konsepto ng AI**: Gamitin ang
  [AI for Beginners](https://github.com/microsoft/AI-For-Beginners) upang pag-aralan ang
  mga pamamaraang lampas sa kursong ito sa data science.
- **Hiwalay na tuklasin ang generative AI**: Gamitin ang
  [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
  para sa mga sistemang lumilikha ng nilalaman. Hindi kapalit ang opsyonal na karugtong na ito ng
  klasikal na track ng Azure Machine Learning ng kurso.

Kung hindi gumana ang isang hakbang, sumangguni sa [pag-troubleshoot](TROUBLESHOOTING.md) at
[suporta](SUPPORT.md), o magtanong sa
[nakalaang channel sa Discord](https://aka.ms/foundry/discord).
Kapag humihingi ng tulong, isama ang aralin, utos,
mga bersyon ng software at mensahe ng error, pero alisin ang mga kredensyal at personal na data.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->