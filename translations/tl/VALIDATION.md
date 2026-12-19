# Pagpapatunay sa kursong Ingles

Kasama sa kurso ang mga runnable na halimbawang sanggunian, mga sadyang hindi kumpletong
ehersisyo para sa mag-aaral, at mga aktibidad na nangangailangan ng browser, spreadsheet, R, o Azure account.
Nangangailangan ang mga ito ng magkakaibang pagsusuri. Hindi
patunay na gumagana ang bawat aralin ang matagumpay na pag-import ng Python o pagbuo ng JavaScript.

Sundin muna ang [INSTALLATION.md](INSTALLATION.md) . Gumamit ng hiwalay na Python environment
at ng dependency profile na kasama sa repositoryo. Hiwalay ang lokal na profile sa profile ng
[Azure Machine Learning SDK](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
Nananatiling klasikal na tabular machine learning sa Azure ML Studio
at SDK v2 ang cloud track, hindi paglipat sa ibang AI platform.

## Saklaw na Ingles lamang

`scripts/english-manifest.json` tumutukoy sa mga aralin at delivery
na pinagmumulan sa Ingles. `scripts/python-assets.json` inuuri ang mga notebook ayon sa papel at mga
kinakailangan sa pagpapatakbo. Isama ang ginawa naming English quiz catalog sa ilalim ng
`quiz-app/src/assets/translations/en`; ibukod ang lahat ng catalog na hindi Ingles,
root/at mga nested na puno ng pagsasalin, pati ang mga `translated_images`.
Generated `artifacts` directory upang hindi maisama sa bilang ng source ng kurikulum ang lokal na output ng pagpapatunay.
Huwag punan ang mga TODO ng mag-aaral para lamang makakuha ng matagumpay na pagpapatakbo. Huwag ayusin ang

HTML form na sadyang may depekto sa takdang-aralin sa paghahanda na para bang iyon ang
sagot na sanggunian. Huwag baguhin ang mga nabuong seksyon ng pagsasalin sa mga root file.
Kapag nagdaragdag ng asset sa Ingles, i-update ang imbentaryo nito at mga pagsusuri sa pagtanggap.
Mga lokal na Python sample

## Mula sa root ng repositoryo:

Inilulunsad ng mga halimbawang pagsusuri ang mga script mula sa root ng repositoryo, sarili nilang directory,

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

at isang walang kaugnayang directory; sinusuri ng mga ito ang mahahalagang resulta at anim na aktuwal na PNG
file. Sinasaklaw din ng mga ito ang na-redirect na output ng Windows at ang
daloy ng gawain sa bird sa
interactive at/noninteractive na mga mode. Nananatili ang mga nabuong file sa isang pansamantalang directory.

Naresolba ang naka-pin na profile sa Windows/Python 3.13; minarkahan nang naaayon ang mga dependency na Windows lamang.
Ini-install ito ng CI sa mga bagong Linux at Windows environment
para sa eksaktong baseline ng pagtuturo na CPython 3.13.5 at sa kasalukuyang 3.12/at 3.13 na maintenance
release. Hindi rekomendasyon para sa mga update sa seguridad ang mas lumang baseline; tingnan ang
[INSTALLATION.md](INSTALLATION.md). Itala ang aktuwal na bersyon ng interpreter at
resulta ng bawat job sa halip na maghinuha ng compatibility mula sa ibang lokal na pagpapatakbo.
`requirements.in` nagtatala ng mga saklaw ng direktang dependency; dapat resolbahin
at subuking mabuti ng mga maintainer ang mga pagbabago sa halip na alisin ang mga pin sa buong environment para ayusin
ang isang package. Naka-pin sa 2.3 ang pandas sa profile na ito para sa pagtuturo. Hiwalay na Linux/CPython 3.13.5
compatibility job ang nag-a-upgrade lamang ng pandas sa kasalukuyang 3.x release at nagpapatakbo ng
parehong pagsusuri nang hindi binabago ang teaching lockfile. Iulat nang hiwalay ang aktuwal na bersyon ng
pandas at resulta ng job na iyon.

## Mga notebook sa bagong kernel

I-validate muna ang istruktura at iulat ang papel ng bawat asset:

```console
python scripts/validate_notebooks.py
```

Patakbuhin ang mga nasuring lokal na Python reference notebook:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Gamitin ang `--only <path-fragment>` para sa nakatuong muling pagpapatakbo. Ginagamit ng runner ang
kernel ng interpreter na ito, hindi basta anumang Jupyter kernel na na-install ng user. Kinokopya nito ang mga pansuportang
asset sa pansamantalang directory, tumatakbo mula sa idineklarang lokasyon ng bawat notebook,
nililimitahan ang runtime ng cell, at isinusulat ang mga naisagawang notebook pati ang `notebook-results.json`
sa labas ng checkout. Hindi nito isinusulat ang mga output ng pagpapatakbo sa mga source ng aralin.

Nagdudulot ng pagkabigo sa pagpapatakbo ang mga di-inaasahang error. Tinutukoy ang sadyang
eksepsiyon sa pagtuturo sa aralin sa paghahanda ng data ayon sa cell at uri ng eksepsiyon; hindi ito pahintulot
na payagan ang lahat ng error. Tinatanggihan ang mga/shell cell para sa pag-install sa lokal na
landas ng pagpapatakbo. I-install ang mga dependency bago magpatakbo ng pagsusuri.

Iulat nang **tumpak kung pumasa**, **bumagsak**, **na-block**, **sadyang ehersisyo**, o
**pumasa sa istruktura** ang mga ito. Hindi katibayan ng pagpapatakbo ang pagkapasa sa istruktura.
Nananatiling naka-block sa Python runner ang mga entry ng Cloud at R notebook hanggang makumpleto ang kani-kanilang
hiwalay na gate. `--require-all` nagbabalik ng failure kung naka-block pa rin ang isang reference
entry; sadyang lokal na saklaw lamang ang sinusuri ng karaniwang lokal na command.
Mga chart, R, database at takdang-aralin

## Pagkatapos magpatakbo ng plotting notebook, siyasatin ang mga chart nito pati ang exit status: dapat tumugma sa data ang

mga unit, label, pagsasama-sama, legend, babala tungkol sa kakaunting grupo, at mga konklusyon.
Hindi sapat ang larawang may laman lamang upang matiyak na tama ang chart.
Sundin ang

gabay sa R sa Ingles [sa isang aktuwal na R](3-Data-Visualization/R/README.md) environment. Hindi napatutunayan ng mga resulta ng Python at makasaysayang larawan ang R code. Patakbuhin
ang mga halimbawang hindi nangangailangan ng pag-install gamit ang
, pagkatapos ay siyasatin ang mga nabuong plot. `Rscript --vanilla`I-validate ang mga halimbawa ng SQL gamit ang mga bagong lokal na fixture at ang ibinigay na airport

database, kabilang ang inaasahang bilang ng mga join. Nangangailangan ang mga ehersisyo sa spreadsheet ng aktuwal na
aplikasyon ng spreadsheet o katugmang calculation engine; hindi patunay ng tamang formula o chart ang integridad ng ZIP.
Huwag paganahin ang mga macro ng workbook para lamang siyasatin ang aralin sa formula. Sundin ang rubric ng bawat takdang-aralin
para sa malayang pagsusuri sa halip na hingin ang magkakaparehong konklusyon ng mga mag-aaral.
Muling pagkalkula at pag-render ng spreadsheet
Nangangailangan ang nauulit na pagsusuri sa spreadsheet ng naka-install na LibreOffice Calc at

### mga tool ng Poppler

at
. Gumagamit ito ng mga disposable na kopya ng (`pdftotext` financial workbook ng aralin 6 at communication workbook ng aralin 16: `pdftoppm`)Inaalis ng runner ang mga naka-cache na sagot ng formula, inuutusan ang Calc na muling magkalkula, at sinusuri
ang mga kalkulasyon ng gross profit at average. Binabago nito ang mga value ng input sa magkakahiwalay na

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

kopya upang matiyak na nag-a-update ang mga formula at serye ng chart. Nire-render din nito ang mga
communication chart sa PDF at PNG at sinusuri ang inaasahang mga label ng chart.
Napupunta ang mga ulat at disposable na workbook sa ilalim ng
; kailangang manatiling hindi nagbabago ang mga hash ng source workbook.
Kung wala ang engine, ibinabalik ang exit code 2 at itinuturing na
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`naka-block
hindi pumasa. Pinatutunayan ng matagumpay na headless

Calc ang katugmang pagkalkula at pag-render, hindi ang gawi ng UI ng Microsoft **Excel. Magtala ng hiwalay na walkthrough sa Excel para sa paglalagay ng mga formula,**, pagbabago ng data ng chart, at pagmamasid sa mga nagresultang value at label.
Cosmos DB for NoSQL
Hiwalay sa lokal na Python environment ang opsyonal na Cosmos profile:
Sinusuri ng mga unit test na iyon ang mga fixture, paghihigpit sa endpoint, pagmamay-ari sa paglilinis, at

### paghawak ng error nang hindi kumokonekta sa isang serbisyo. Hindi nito pinatutunayan na gumagana ang isang

Emulator o Azure account.

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Para sa umiiral na lokal na Emulator, itakda ang
nang pribado at pagkatiwalaan ang
certificate nito sa pamamagitan ng

kung kinakailangan. Huwag huwag paganahin ang pag-verify ng TLS. `COSMOS_KEY` Ang default na endpoint ay
Nangangailangan din ang live Azure testing ng tahasang awtorisadong dedikadong `COSMOS_CA_BUNDLE` account, isang
database, at `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

at
`dsbeg-validate-*` mga container na may partition key na `dsbeg-validation-*` . Ilaan ang mga ito sa pamamagitan ng mga management `Persons` API, gumamit ng pinakamababang saklaw ng pahintulot sa data plane, at itakda ang
`Tweets` nang pribado sa HTTPS endpoint ng account na iyon. Palitan ang mga placeholder sa ibaba `/id`ng na-verify na subscription at database para sa pagsusuri:
Sinusuri ng runner ang anim na tao, apat na taong wala pang 40, sampung tweet, at anim na `COSMOS_ENDPOINT`
tumutugmang Microsoft na sensitibo sa malaki at maliit na titik. Nangangailangan ito ng HTTP 409 para sa dobleng item
at HTTP 400 para sa maling query, at tinitiyak na hindi

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

nagbago ang mga fixture file. Hindi kasama sa mga ulat ang mga kredensyal at hilaw na teksto ng error mula sa provider.
Hindi naglalaan o nagtatanggal ng inihandang account at
database ang cloud helper:
dapat alisin ng awtorisadong may-ari ng resource group ang mga test resource na iyon at tiyakin ang

paglilinis, kahit magkaproblema. Sa lokal na Emulator, sarili lamang nitong/pansamantalang database ang inaalis. Itinuturing na naka-block ang mga nawawalang dependency o opt-in flag,
hindi
na pumasa. Hindi katibayan ng Emulator UI ang ebidensiya mula sa live NoSQL SDK.
Mga English quiz, website at PDF **I-install ang mga dependency ng root at quiz mula sa kani-kanilang lockfile:**, Gamitin ang mga English validation command na nakalista sa root
para sa mga pagsusuri sa catalog, lokal na link, at browser. Patakbuhin ang lint

## at build ng aralin 13, gayundin ang mga pagsusuri sa gawi ng graph

sa mga directory ng starter at

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

solution nito. Sadyang walang edge ang starter `package.json` bago makumpleto ang ehersisyo nito; hindi sinasadya ang reference solution na nagtalaga
ng edge sa maling character./Para sa mga pagbabago sa Markdown, patakbuhin ang:
Gumagamit ang pagsusuri sa kalidad ng English inventory at kasama rin ang root/. Sinusuri nito ang istruktura ng heading, may label at saradong code fence,
mga column ng talahanayan, pagitan na kailangan para madaling basahin ang mga bloke, walang laman na link at mga lokal na
target

ng anchor. Ibinubukod ang mga nabuong bloke ng pagsasalin nang hindi binabago ang

```console
npm run test:markdown
npm run validate:markdown
```

mga iniulat na numero ng linya sa source. Kailangan pa rin ang pagsusuri ng tao sa
`AGENTS.md`kahulugan ng paliwanag, naa-access na paglalarawan ng chart, o pahayag na siyentipiko; hindi matitiyak ng linter ang katumpakan ng mga katotohanan.
Isinasagawa rin ng panimulang Python test suite nang hiwa-hiwalay ang tatlong nasuring halimbawa
sa/at sinusuri ang mga kalkulasyon ng mga ito at ang gawi sa walang laman na input. Hindi nito isinasagawa ang mga arbitraryong shell command na kinopya mula sa Markdown.
Kasama sa pagtanggap ng browser ang una at huling English quiz, mga di-wastong ID,
pagmamarka
ng pagkumpleto, direktang pag-reload, at dokumentadong base ng deployment. Kasama sa mga pagsusuri sa website ang nabigasyon at mga kinatawang lokal na larawan. Panatilihin ang gawi para sa mga wikang hindi Ingles nang hindi binabago ang nabuong nilalaman nito.

Dapat suriin sa pagtanggap ng PDF ang buong hanay ng 20 kabanata, mga kinatawang teksto at
larawan, at mga destinasyon ng link, hindi lamang ang `study_guide.md` signature. Hindi dapat ilantad ng mga link sa ipinamahaging
PDF ang lokal na path ng checkout ng developer. Hindi pagbabago sa source ang mga nabuong PDF at hiwalay na

test build; huwag i-commit ang mga ito. Sadyang eksepsiyon ang kasalukuyang naka-track na
; buuing muli ito mula sa pinal na source/gamit ang
, huwag kailanman kumopya ng bundle mula sa ibang branch.
Live gate ng Azure Machine Learning

Patakbuhin ang
mga offline test ng aralin 19 `%PDF-` bago humiling ng cloud job. Bumubuo ang mga ito ng aktuwal na SDK entity nang walang access sa network
at bine-validate ang source schema, deterministic split, at scoring payload.
Hindi
`quiz-app/dist` pinatutunayan ng mga ito ang mga pahintulot sa Azure, pagsasanay, pagpaparehistro ng modelo, o inference.
Para sa live acceptance, tahasang piliin ang subscription, workspace `npm --prefix quiz-app run build`resource

## group at rehiyon, pagkatapos ay tiyakin ang mga pahintulot, quota, availability ng SKU, at badyet.

Gumamit ng natatangi at naka-tag na test run; pinakamababang training node na zero, pinakamataas na isa; nililimitahan ang [mga AutoML trial at runtime; opsyonal ang panandalian at awtentikadong HTTPS inference.](5-Data-Science-In-Cloud/19-Azure/README.md)
Huwag kailanman gamitin muli ang endpoint ng iba o pahinain ang mga patakaran ng organisasyon para lamang makapasa ang isang
pagsusuri.
Itala ang mga hash ng source at derived, mga bersyon ng data, **modelo** at environment, mga ID ng parent

at child/job, may hangganang evaluation metric, hugis ng scoring response, at inaasahang gawi sa maling
input. Hindi garantisadong mga label o klinikal na payo ang mga prediction. Subukan
nang hiwalay ang kasalukuyang daloy sa Studio at ang orkestrasyon ng SDK.
Tumatakbo ang scoring adapter ng aralin sa nasuri at may bersyong remote environment,
hindi sa lokal na SDK environment. I-verify ang mga wastong prediction at maling
request laban sa aktuwal na naka-deploy na adapter. HTTP 400 ang inaasahang pagtanggi

o HTTP 424 na may model-error header na tumutukoy sa 400/422. Hindi katibayan na gumagana ang input contract ang pagkabigo sa awtentikasyon,/eksepsiyon sa pag-parse ng SDK, o HTTP 404 pagkatapos ng teardown. Kunin ang response bago maglinis, at itala ang/eksaktong hash ng scoring source upang hindi mapagkamalang live pass ang susunod na lokal na pag-aayos.
Kanselahin ang mga hindi pa tapos na job, alisin lamang ang mga test resource na pinahintulutan,
at tiyakin ang paglilinis. Maaaring patuloy na masingil ang storage, mga image at log kahit
huminto na ang compute. Tanggalin lamang ang isang buong resource group kung tahasang inilaan ito para sa

run na ito at inaprubahan ang pagtanggal. Hindi ipinapatupad ng target sa paggastos ang isang
limitasyon sa singil ng Azure.
Awtomasyon ng pull request/422,
Tumatakbo ang workflow ng kurikulum sa Ingles kapag may pagbabago sa mga aralin sa Ingles, sumusuportang/data, halimbawa, delivery code at sarili nitong mga pagsusuri. Ibinubukod ang mga path na pagsasalin lamang,
at tahasang isinasama ang ginawa naming English quiz catalog.
Sinusuri ng workflow ang Markdown at mga lokal na link, quiz, gawi ng browser, mga interaksiyon sa graph,
PDF delivery, mga Python sample at notebook sa bagong kernel. Sinusubukan ng magkakahiwalay na

job ang R at mga offline na Azure SDK contract. Ini-install at
sinusuri ng SDK job ang magkahiwalay na ML at Cosmos profile, at pinapatakbo ang mga Cosmos fixture at
pagsusuri sa isolation nang walang authentication. Isang naka-lock na Linux
Python 3.13
job ang nag-i-install ng aktuwal na spreadsheet engine at nagpapanatili ng ebidensiya ng muling pagkalkula at

## pag-render nito, kabilang ang mga ulat mula sa mga bigong run.

Sinusuri ng mga workflow contract test at actionlint na naka-pin ang checksum ang mismong awtomasyon.
Gumagamit ang mga action ng mga hindi nagbabagong revision, hindi nagtatagal ng mga kredensyal ang checkout,
at read-only ang mga pahintulot ng PR. Hindi tumatanggap ng mga kredensyal sa Azure o lumilikha ng mga may bayad na

cloud resource ang karaniwang PR run. Nananatiling magkakahiwalay at nangangailangan ng awtorisasyon ang live Azure at mga
portal walkthrough na may authentication bilang mga gate ng pagtanggap.
Ebidensiya ng pagkumpleto
Itala ang mga bersyon ng interpreter,
Node,/R,
browser,
at SDK, eksaktong mga command, resulta, mahahalagang

assertion, at natitirang blocker sa pull request o ulat ng validation.
Huwag i-commit ang mga kredensyal, pribadong URL ng package, setup na partikular sa subscription,
ingay mula sa naisagawang notebook, o mga nabuong dataset at
modelo.
Dapat may nasuring resulta ng pagsasanay at tahasang katayuan ng validation ang lahat ng 20 aralin.

## Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud,

kahit pumasa ang lokal na CI./Mga blocker sa kabuuang pahayag na “ganap na gumagana” ang kurso kahit pumasa ang lokal na CI./Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud./Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud./Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud.
Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud.
Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud.
Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud./Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud.

Dapat may nasuring resulta ng pagsasanay at tahasang katayuan ng validation ang lahat ng 20 aralin.
Mananatiling nakikitang blocker sa pahayag na “ganap na gumagana” ang buong kurso ang mga pagsusuring hindi magagamit para sa R, spreadsheet, Studio o live cloud,
kahit pumasa ang lokal na CI.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->