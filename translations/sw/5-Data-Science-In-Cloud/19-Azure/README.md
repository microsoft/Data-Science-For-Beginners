# Sayansi ya Data kwenye Wingu: Azure Machine Learning SDK v2

## Utangulizi

Katika somo la 18 ulitumia Azure Machine Learning Studio kueleza
jaribio la mafunzo. Hapa unaeleza kazi ileile ya kawaida ya uainishaji wa data za jedwali kwa
Python. Jukwaa bado ni **Azure Machine Learning**, si huduma tofauti ya
AI.

Anza kwenye mashine ya ndani: unaweza kuthibitisha data na kuunda vipengee vya SDK bila kuingia
au kutumia pesa. Mafunzo na usambazaji wa hiari ni hatua tofauti, zinazohitaji
idhini ya wazi. **Ukaguzi wa nje ya mtandao hauthibitishi kuwa kazi au endpoint ya wingu
inafanya kazi.**

[Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Malengo ya Kujifunza

Utaunganisha hatua za kunasa, kuchanganua na kudumisha katika mzunguko wa maisha na
vipengee vya Azure ML vilivyo na matoleo. Toleo ni picha ya hali iliyotajwa kwa jina, inayowezesha
kutambua ingizo zilizozalisha matokeo.

Mwishoni, utaweza kuandaa mgawanyo unaozingatia uvujaji wa data, kueleza kazi ya AutoML yenye mipaka,
kufuatilia data/ya kazi/na mazingira, pamoja na/nasaba ya modeli, na kueleza jinsi ya kujaribu na
kuondoa endpoint ya hiari inayosimamiwa na inayohitaji uthibitishaji.

## Msingi wa Dhana

Lengo `DEATH_EVENT` linamaanisha **kifo wakati wa ufuatiliaji miongoni mwa wagonjwa wenye
moyo kushindwa kufanya kazi**. Halimaanishi mshtuko wa moyo au mwanzo wa moyo kushindwa kufanya kazi. Seti hii
ndogo ya kihistoria ya data ni kwa ajili ya elimu, si utambuzi, upangaji wa huduma au matibabu.
Vipindi vyake vya ufuatiliaji vinavyotofautiana na idadi ya watu iliyochaguliwa hupunguza uwezo wa kujumlisha matokeo.

Tunaacha `time` (muda wa ufuatiliaji) nje ya viashiria kwa sababu haujulikani wakati wa
muda unaopendekezwa wa utabiri wa msingi. Kuiondoa hakugeuzi zoezi hili
kuwa modeli ya kliniki iliyothibitishwa. Tazama [somo la 18](../18-Low-Code/README.md) kwa
maana za vipengele, uhusishaji wa chanzo na mipangilio inayolingana ya Studio.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Andaa mazingira yako ya ndani

Tumia mazingira ya Python ya kozi kwa daftari za msimbo. Sakinisha kifurushi cha ziada cha
[wasifu wa wingu](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) kwenye mazingira yaliyotengwa, si
mazingira yanayoendesha programu ya uzalishaji. Python 3.10–3.13 inakidhi mahitaji haya ya
kifurushi cha mteja; mazingira ya mafunzo ya AutoML yanayosimamiwa kwa mbali
ni mazingira tofauti.

Matoleo thabiti ya umma yaliyokaguliwa tarehe **11 Desemba 2026** ni
`azure-ai-ml==1.35.2` na `azure-identity==1.27.1`. “SDK v2” ni kizazi cha API;
toleo la kifurushi `1.x` halifanyi **kuwa** SDK v1. Njia iliyoondolewa
`azureml.core`/`azureml-sdk` haitumiki. Usinakili mifano yake ya `AutoMLConfig`,
`AciWebservice` au `Model.deploy` kwenye daftari hili.

Kutoka `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Majaribio haya huunda na kusimba vipengee halisi vya SDK huku mawasiliano ya mtandao yakiwa yamezuiwa.
Pia hukataa ingizo batili za utabiri. Hayathibitishi utambulisho, hayawasilishi
kazi wala kuthibitisha ruhusa za huduma.

### Pata na uandae data

Pakua [faili la ZIP la UCI Heart Failure Clinical Records](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
na utoe `heart_failure_clinical_records_dataset.csv` kwenye `artifacts/source`.
Vinginevyo, pata baiti zilezile kutoka [kioo cha Kaggle cha kozi](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Usipakie data binafsi za wagonjwa. Baiti za chanzo zililinganishwa na SHA-256 hii:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Hati ya [maandalizi](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) hukagua checksum hii, safu 13 za chanzo,
thamani za nambari zenye kikomo, mistari 299 na idadi za lengwa (sifuri 203, moja 96).
Upakuaji tofauti lazima uchunguzwe, usikubaliwe kimyakimya kama toleo la 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Huandika mistari 239 ya mafunzo na 60 ya iliyotengwa kwa majaribio, faili ya `MLTable` karibu na kila CSV,
`request.json` na `data-manifest.json`. MLTable hueleza jinsi ya kusoma jedwali.
Kila faili hubadilisha waziwazi `DEATH_EVENT` kuwa nambari kamili: maandishi ya CSV hayatangazi aina za safu, na Studio hukataa lengwa za desimali zilizokisiwa kwa
uainishaji.
Maelekezo haya ya usomaji hayabadili thamani za CSV.
SDK hupakia folda tu unaposajili data waziwazi.

Mgawanyo hutumia seed 42 ndani ya kila darasa lengwa, ukiwa na kesi 19 chanya kwenye seti ya majaribio.
Usitumie seti hiyo ya majaribio katika kuchagua modeli. CSV zilizoandaliwa zina viashiria 11 vya msingi
pamoja na lengwa; hakuna mojawapo iliyo na `time`.

### Fungua daftari za msimbo

Endesha [daftari la mwongozo](notebook.ipynb) kutoka saraka ya somo hili. Linaanza
na ingizo sintetiki kwa madhumuni ya kujaribu tu muundo wa ombi, si kuiga ushahidi wa kliniki.
Endesha [daftari la marejeleo](solution/notebook.ipynb) kutoka `solution`;
linapata kisaidizi na vizalia vya msingi moja kwa moja.

Swichi zote za wingu katika marejeleo zimezimwa kwa chaguomsingi. `False`. Ziache zimezimwa hadi kigezo cha
hatua inayofuata kitimizwe. Usitumie “Run all” baada ya kuwezesha shughuli za wingu.

## 2. Idhinisha uendeshaji mdogo wa mafunzo

Tumia workspace iliyopo ya Azure ML iliyoidhinishwa waziwazi. Kubaliana kuhusu usajili wake,
kikundi cha rasilimali, eneo, ruhusa zilizoidhinishwa na msimamizi, kiwango cha CPU na
bajeti ya fedha kabla ya kuingia. Daftari halitengenezi workspace wala
kugawa majukumu. Mwombe msimamizi ruhusa zinazohitajika tu za data ya workspace,/kazi,
kompyuta na (ikihitajika) shughuli za endpoint, si ufikiaji wa Owner katika usajili mzima.

Baada ya kupata idhini, thibitisha utambulisho kwa kutumia Azure CLI kwenye kompyuta yako na uchague
usajili ulioidhinishwa. Marejeleo hutumia `AzureCliCredential` ili
utumia kuingia huko kwa makusudi badala ya kujaribu vitambulisho vingine visivyohusiana. Weka
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` na
`AZUREML_TRAINING_SKU` kwenye ganda lako la ndani. Vitambulishi hivi ni usanidi,
si siri; usiweke tokeni au vitambulisho kwenye daftari.

SKU ni chaguo la makusudi baada ya kuangalia upatikanaji wa eneo, kumbukumbu,
bei na kiwango. Ukubwa wa CPU kama vile `Standard_DS3_v2` ni mfano, si
ahadi ya uwezo au bei maalum.

| Mpangilio | Chaguomsingi ya kozi | Sababu |
| --- | --- | --- |
| Nodi za mafunzo | Kima cha chini 0, cha juu 1 | Punguza kompyuta ya mafunzo isiyotumika hadi sifuri. |
| Kupunguza ukubwa bila shughuli | sekunde 120 | Epuka nodi ya chini inayowashwa kila wakati. |
| Ushindani wa majaribio | 1 | Weka kikomo cha mafunzo yanayoendeshwa kwa wakati mmoja. |
| Muda wa AutoML / muda wa jaribio | 20 / dakika 5 | Weka kikomo cha utafutaji; modeli yenye manufaa haihakikishwi. |
| Majaribio / mikunjazo ya uthibitishaji | 3 / 3 | Utafutaji mdogo wenye uthibitishaji mtambuka unaotumia data ya mafunzo pekee. |
| Muunganisho wa modeli / kazi za ufafanuzi | Zimezimwa mwanzoni | Epuka kazi ya ziada nje ya muda mkuu. |
| Nakala ya kompyuta ya daftari | Haihitajiki | Panga shughuli ndani ya kompyuta badala ya kukodisha VM nyingine. |
| Usambazaji wa mtandaoni | Umezimwa | Huduma ya utabiri iliyotolewa inaweza kutoza hata ikiwa haitumiki. |

Muda uliowekwa si kikomo cha fedha: kupanga foleni,/kutoa rasilimali, hifadhi na usafishaji vinaweza
kuongeza muda uliopita. Marejeleo pia hughairi kazi ya mafunzo ambayo haijakamilika
baada ya dirisha la ufuatiliaji la ndani la dakika 30. Fuatilia Cost Management na
kazi katika Studio; kukata muunganisho wa daftari **hakufuti** kazi ya mbali.

## 3. Jenga, kagua na fuatilia kazi

Kisaidizi hujenga kazi bila kuituma Azure. Anza na kipengee kidogo:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Marejeleo husajili folda iliyoandaliwa kama MLTable yenye toleo lililowekwa waziwazi,
kisha huwasilisha kitambulishi cha kipengee kilichorejeshwa kwenye kitendakazi hiki. Hutumia uainishaji,
`AUC_weighted` na uthibitishaji mtambuka wa mikunjo mitatu. AUC hupima upangaji katika
vizingiti; si uwezekano binafsi uliosawazishwa wala idhini ya kliniki.
Kagua pia recall mahususi kwa darasa, matriksi ya mkanganyiko na mipaka ya idadi ya watu.

Baada ya kazi kuu **Kukamilika** tumia **Models + child jobs** ya Studio kukagua
jaribio lililochaguliwa. Rekodi jina halisi la kazi yake ndogo na kipimo cha msingi chenye kikomo
kati ya 0 na 1. Usichague kwa kuangalia matokeo ya seti iliyotengwa ya majaribio.
Marejeleo yanakuomba kimakusudi ukague kazi hiyo ndogo badala ya kuanzisha
mazingira ya pili ya ndani ya AutoML/ya MLflow.

Katika **Outputs + logs**, thibitisha kuwa folda ya `outputs/mlflow-model` matokeo ina
`MLmodel`, saini ya modeli na yake `conda.yaml`Daftari husajili
folda hiyo, si faili ya pickle iliyokisiwa, kwa kutumia jina na toleo la modeli lililowekwa waziwazi.
Kisha hupakua modeli iliyosajiliwa kupitia API ya kipengee cha modeli na kukagua
saini ya vipengele, mahali pa faili ya utegemezi na heshi za faili bila
kuondoa usanifishaji wa pickle wa modeli. Hii pia huepuka `jobs.download()`, ambayo kwa ndani huita
uchukuaji wa kazi ndogo usiotumika kwa baadhi ya uendeshaji wa AutoML.
Hukagua kuwa kazi iliyochaguliwa ni kazi ndogo iliyokamilika iliyoorodheshwa chini ya kazi hii kuu.
Baadhi ya kazi ndogo za AutoML zinaweza kuorodheshwa kupitia SDK lakini haziwezi kurejeshwa kwa kutumia
`jobs.get(child_name)`. Marejeleo hutumia uorodheshaji, si
uchukuaji huo usiotumika. Ikiwa uorodheshaji hauonyeshi mazingira, nakili rejeleo la
toleo lililotatuliwa la **Environment** ya kazi iliyochaguliwa kutoka Studio hadi `REVIEWED_ENVIRONMENT_ID`.
Usibadilishe kwa toleo lililokisiwa au `latest` lebo.

Marejeleo hutafuta toleo hilo halisi la mazingira katika sajili yake au
workspace ya sasa; kitambulishi kilichoandikwa vizuri lakini kisichokuwepo hakitoshi.
Huhifadhi kitambulishi cha mazingira kilichotatuliwa na chanzo chake pamoja na vitambulishi vya data,
kazi kuu, kazi ndogo na modeli katika `lineage.json`. Hifadhi ufafanuzi wa mazingira
na msimbo wa mafunzo uliotengenezwa pamoja na faili za utegemezi wa modeli kama ushahidi wa uendeshaji wako.
Haidaiwi kuwa rejeleo la mazingira lililokaguliwa kwa mikono
lilidokezwa kiotomatiki kutoka SDK.

Marejeleo hukataa kubatilisha `lineage.json`iliyopo. Kabla ya kuanza
uendeshaji mwingine, kamilisha na thibitisha usafishaji, kisha hifadhi risiti hiyo chini ya kitambulishi chake cha uendeshaji
kwenye saraka yako ya ushahidi. Usiondoe kamwe risiti ya kazi ambayo haijakamilika ili tu kukwepa
ukaguzi huu; ndiyo njia ya kupata rasilimali baada ya kipindi cha daftari kushindwa.

AutoML huchagua mazingira yake ya mafunzo yanayosimamiwa; SDK iliyowekewa toleo maalum ndani ya kompyuta
haiweki toleo maalum la mazingira hayo ya mbali. Usilibadilishe kwa picha ya “latest” iliyobuniwa.
Kwa ajili ya uzalishaji upya unaoweza kurudiwa kwa ukali, kagua msimbo wa mafunzo uliotolewa na
mazingira yaliyotatuliwa kabla ya kujenga kazi tofauti ya amri.

## 4. Utabiri wa hiari wa HTTPS unaosimamiwa na usafishaji

Marejeleo huoanisha modeli ya MLflow iliyosajiliwa `python_function` na
[kibadilishaji wazi cha utabiri](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) pamoja na mazingira ya mafunzo yaliyotatuliwa. Kwa mfano huu wa AutoML, tumia mazingira ya Microsoft yaliyosanifiwa
yanayolingana na uthibitishe kwamba yanaunga mkono modeli iliyotolewa na seva ya
utabiri. Usibuni lebo ya picha au kusakinisha vifurushi kwenye
ujenzi wa kontena ambao haujakaguliwa.
kontena.

Hii ndiyo njia iliyoandikwa ya uwekaji alama maalum, si utengenezaji wa kiotomatiki wa mazingira bila msimbo.
Kibadilishaji hupakia modeli iliyothibitishwa mara moja, husoma majina ya vipengele
kutoka kwenye saini ya modeli, hukagua maombi na kurejesha lebo za darasa za nambari.
Hakisakinishi vifurushi. Kutoa mazingira ya mafunzo pekee
hakuthibitishi kuwa kontena la utabiri linalotengenezwa kiotomatiki litaanza.

Kagua [kiasi kilichohifadhiwa cha endpoint inayosimamiwa](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
si idadi ya kiini za VM moja tu. Kwa SKU zinazotegemea hifadhi ya mfano ya 20%,
endpoint ya mfano mmoja huhitaji kiwango cha matumizi cha mbili baada ya kuzungusha juu. Kwa hiyo DS3_v2
DS3_v2 ilihitaji kiini nane za familia zilizokuwa zinapatikana wakati wa uthibitishaji, si sita. Chagua
SKU iliyoidhinishwa inayokidhi mahitaji ya kumbukumbu ya wakati wa utekelezaji na kiwango halisi cha matumizi;
usikwepe ukaguzi huu wala kudhani kuwa mfano mdogo utafanya kazi kila wakati.

Kisaidizi hukagua tena heshi za vizalia vilivyopakuliwa kabla ya usambazaji. Kagua
saini ya modeli kabla ya kutuma `input_data` JSON iliyoandaliwa. Bahasha ya
hati ya utabiri `Inputs` ni **mkataba tofauti** .

Kwa kiasi cha matumizi ya huduma kilichoidhinishwa tofauti/na bajeti, weka `AZUREML_SERVING_SKU` na
uwezeshe usambazaji. Endpoint inayosimamiwa hutumia uthibitishaji wa Microsoft Entra
(`aad_token`), mfano mmoja na HTTPS. Utambulisho unaoita pia unahitaji ruhusa
mwafaka ya utabiri wa endpoint. Usizime uthibitishaji wa TLS wala
kuchapisha tokeni za bearer. Daftari hukagua URI ya utabiri ya HTTPS, huita
deployment mahususi na hukagua matokeo moja ya 0/au 1 kwa kila ingizo. Haihakikishi
lebo maalum. Maombi yenye safu zinazokosekana lazima yashindwe ukaguzi; Azure inaweza
kurejesha HTTP 400/au 422 moja kwa moja, au HTTP 424 yenye kichwa cha hitilafu ya modeli kinachobainisha
400/422. Hitilafu za uthibitishaji si majaribio yaliyofaulu ya ingizo batili.
Usambazaji unaposhindwa, kisaidizi hujaribu kuhifadhi kumbukumbu za uchunguzi ndani ya kompyuta
kabla ya usafishaji. Ziweke kwa faragha. Kushindwa kwa kontena kuanza kunahitaji uchunguzi wa muda wa utekelezaji,
si uthibitishaji dhaifu au dhana kwamba kiwango cha matumizi ndicho chanzo.

Tumia lebo zilizotengwa za majaribio mara moja kuripoti usahihi na recall mahususi kwa darasa,
pamoja na msingi wa darasa lenye wengi na ukubwa mdogo wa seti ya majaribio. Kurekebisha modeli
mara kwa mara kwa kutumia seti hii ya majaribio kungeifanya kuwa seti nyingine ya uthibitishaji. Ufafanuzi wa modeli wa hiari
huongeza kazi na hueleza modeli iliyofitishwa, si sababu na matokeo.

Endesha usafishaji wa marejeleo uliothibitishwa waziwazi hata baada ya kushindwa. Hufuta
endpoint na klasta ya mafunzo pekee zenye majina ya kipekee ya uendeshaji huu
na lebo za umiliki. Kufuta endpoint huondoa deployments zake. Thibitisha ufutaji
na kagua Studio kwa kazi zinazoendelea, nodi na kompyuta zozote zilizoundwa kando
na data za/vipengee, blob zilizopakiwa, picha za sajili na kumbukumbu zinaweza
kubaki na kusababisha gharama. Kuhifadhi kipengee kwenye kumbukumbu hakufuti baiti zake zilizohifadhiwa.
Futa kikundi kizima cha rasilimali kupitia tu mchakato tofauti ulioidhinishwa wa
usafishaji wa rasilimali maalum—si kupitia daftari hili.

Azure ML [ufutaji laini wa workspace](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
unaweza kuhifadhi metadata na kuweka jina la workspace iliyofutwa likiwa limezuiwa kwa siku 14. Kuondoa
kikundi cha rasilimali hakumaanishi kuwa jina litatumika tena mara moja. Kwa workspace
ya muda inayoweza kutupwa iliyoidhinishwa tofauti, kagua ufutaji wa kudumu **kabla ya** kuondoa
kikundi chake cha rasilimali; usifute kamwe workspace/inayotumiwa pamoja ili kukwepa
mgongano wa majina.

## Kuunganisha Yote

Sasa una aina mbili tofauti za ushahidi: ukaguzi wa schema wa ndani/wa API na,
matokeo ya huduma ya moja kwa moja, baada tu ya utekelezaji ulioidhinishwa. Yaandike kando.
Hifadhi pamoja heshi ya chanzo, heshi za sehemu zilizotokana, mali halisi/mazingira/vitambulisho vya kazi,
kipimo, sahihi ya modeli, muundo wa majibu na uthibitisho wa usafishaji.

Mnamo 11 Desemba 2026, ukaguzi wa kawaida wa Azure ML uliotengwa ulikamilisha usajili wa data,
majaribio yote matatu ya AutoML yenye mipaka, usajili wa modeli na uthibitishaji wa faili tano za modeli
zilizopakuliwa. Adapta ya wazi ya utoaji alama ilitumwa kwenye DS2_v2
tukio lenye mazingira yaliyotatuliwa na Microsoft na ikarejesha utabiri 60
wa nambari kupitia kiolesura cha HTTPS kilichothibitishwa.

Usahihi kwenye data ya tathmini iliyotengwa ulikuwa **70%**, ukilinganishwa na **68.3%** msingi wa darasa lenye idadi kubwa zaidi.
Ukumbukaji wa darasa la vifo ulikuwa asilimia 36.8 tu; **36.8%**; ukumbukaji wa darasa la wasiofariki ulikuwa
**85.4%**. AUC ya uthibitishaji mtambuka ya mafunzo ya **0.7738** ni kipimo tofauti
kwenye safu tofauti. Matokeo haya ya kundi dogo si uthibitishaji wa kimatibabu.

Jaribio la kwanza la ombi lililoharibika lilifichua hitilafu ya SDK katika kuchanganua makosa kwa sababu
adapta ilirejesha mfuatano wa hitilafu badala ya kitu chenye msimbo na
ujumbe. Baada ya marekebisho hayo, ufuatiliaji wa moja kwa moja wenye mipaka ulithibitisha matumizi ya SDK
na HTTPS ya moja kwa moja iliyothibitishwa. Kila moja ilirejesha utabiri 60 zilezile
kwa ingizo halali. Maombi yenye safu wima inayokosekana na nambari kamili kubwa kupita kiasi yalirejesha kila moja
HTTP 424 pamoja na hali ya modeli 400 na hitilafu yenye muundo `InvalidRequest` maalum. Hapa,
424 inaonyesha kuwa modeli ilikataa ingizo; haya ni majaribio yanayotarajiwa ya kukataa
maombi, si utabiri uliofanikiwa wala hitilafu za uthibitishaji.

Ufuatiliaji huu ulitumia tena modeli iliyothibitishwa na mazingira halisi yaliyoundwa awali bila
mafunzo mapya, na heshi ya chanzo cha utoaji alama ililingana na adapta iliyochapishwa. Sehemu ya mwisho
ya kufikia na nafasi maalumu ya kazi viliondolewa, na kutokuwepo kwa kikundi cha rasilimali
kulithibitishwa kivyake. Hitilafu za awali za kuanzisha kontena na za mgao wa huduma ya utoaji
zinasalia kuwa hitilafu halisi za kihistoria, si majaribio hasi yanayotarajiwa.

Baadaye, mwongozo tofauti kamili wa kivinjari uliunda mali ya mafunzo yenye toleo,
ulikamilisha kazi yenye mipaka iliyowasilishwa kupitia Studio na kukagua vipimo vyake,
matrixi ya mkanganyiko, faili tano za MLflow na metadata ya wakati wa utekelezaji. Modeli yake iliyoshinda,
VotingEnsemble, ilisajiliwa kupitia Studio. AUC yake ya uthibitishaji mtambuka ilikuwa
**0.7644**; usichanganye utekelezaji huo na modeli iliyofunzwa kwa SDK iliyotathminiwa hapo juu.
Tazama [mwongozo wa somo la 18](../18-Low-Code/README.md#putting-it-together)
kwa usanidi wa kiolesura na ufafanuzi.

Mchawi wa kina wa sehemu za mwisho ulionyesha uthibitishaji wa Entra na utoaji alama maalumu,
lakini kiteuzi chake cha mazingira yaliyohifadhiwa hakikuorodhesha toleo lililotatuliwa la modeli.
Ukurasa wa sajili wenye matoleo uliendelea kupatikana. Njia mbadala iliyoidhinishwa ya SDK
ilituma mazingira hayo halisi na adapta isiyobadilishwa pamoja na modeli iliyosajiliwa kupitia
Studio. Matumizi ya SDK na HTTPS iliyothibitishwa yalirejesha tena utabiri 60 unaolingana,
na hali zote mbili za ingizo lililoharibika zilirejesha HTTP 424 pamoja na
hali ya modeli 400 na `InvalidRequest`.

Kwa modeli hii iliyofunzwa kupitia Studio, usahihi kwenye data ya tathmini iliyotengwa ulikuwa **71.67%** ikilinganishwa na
msingi uleule wa **68.33%** ukumbukaji wa darasa la vifo ulikuwa **26.32%** na ukumbukaji wa darasa la wasiofariki
ulikuwa **92.68%**. Usahihi wa juu zaidi haukumaanisha utambuzi bora wa
darasa la vifo. Matokeo haya ni ya utekelezaji tofauti wa VotingEnsemble,
si RandomForest iliyofunzwa awali kwa SDK. Hakuna AUC ya data iliyotengwa ya tathmini iliyokokotolewa kutoka
lebo za madarasa zilizokusanywa.

Kichupo cha asili cha Studio cha **Jaribio** kilionekana baada ya utumaji kukamilika. Ombi lake la safu moja lililoanzishwa na
mtumiaji lilionyesha **Imeshindwa kujaribu modeli: Hitilafu ya Mtandao**,
ingawa ombi hilo hilo lilifaulu kupitia HTTPS iliyothibitishwa. Kwa hiyo, uhitimishaji
wa modeli kwenye kivinjari haujathibitishwa; mafanikio ya huduma hayafuti hitilafu ya kiolesura.
Usibadilishe mazingira ya utekelezaji kimyakimya, kuzima uthibitishaji au kudhoofisha
ulinzi wa kivinjari. Hifadhi stakabadhi za usafishaji wenye upeo maalumu kwa kila utekelezaji;
bili ya mwisho ya wingu bado haijathibitishwa.

## Wakati wa Mazoezi

Kamilisha [kazi](assignment.md). Bila ufikiaji wa Azure, wasilisha ukaguzi wa ndani
na vipimo vya kazi vilivyokaguliwa, huku ukiweka wazi kwamba hatua za moja kwa moja zimezuiwa.
Huo ni ushahidi muhimu, si dai kwamba modeli imetumwa.

Linganisha maelezo yako ya uainishaji na tathmini na masomo ya Microsoft ya
[uainishaji katika ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Nyenzo hii ya ziada kuhusu ML ya kawaida haichukui nafasi ya jukwaa la Azure ML.

Ikiwa baadaye ungependa kuunda programu za AI zalishi,
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
ya Microsoft ni njia ya hiari na tofauti ya kujifunza. Modeli na mtiririko wake wa kazi za programu
si mbadala wa jaribio la kawaida la Azure ML SDK v2 katika somo hili.

## Mwongozo wa Suluhisho

Daftari la [marejeo](solution/notebook.ipynb) linatenganisha maandalizi, mafunzo,
uteuzi,/usajili, utumaji na usafishaji. Soma seli ya maelezo
kabla ya kuwezesha kila hatua. Kisaidizi kinashirikiwa na daftari lenye mwongozo, kwa hiyo
schema ya data zao na mipangilio salama ya kazi haziwezi kutofautiana kivyake.

Matokeo ya ndani yanayotarajiwa ni safu 239 za/mafunzo na 60 za/majaribio, bila safu wima za lengo/za ufuatiliaji
kwenye maombi, na majaribio ya nje ya mtandao yanayofaulu. Washindi wa moja kwa moja, vipimo na lebo za utabiri
hutegemea utekelezaji; hitilafu na mgao wa rasilimali usiopatikana lazima ziripotiwe.

## Jaribio la Maarifa

1. Kwa nini kuondoa `time` hupunguza kuvuja kwa taarifa wakati wa utabiri bila kuthibitisha uhalali wa kimatibabu?
2. Ni gharama zipi zinaweza kubaki baada ya klasta ya mafunzo yenye kiwango cha chini cha sifuri kutofanya kazi?

## Muhtasari wa Sura

Uliunganisha mkataba wa data na mtiririko wa kazi wa AutoML wenye mipaka na matoleo, na kujifunza
mahali ushahidi wa ndani unapoishia. Kisha, somo la 20 linachunguza jinsi ya kuhoji ushahidi
katika programu za ulimwengu halisi.

[Jaribio la baada ya mhadhara](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Vyanzo na ukaguzi wa matoleo

Imekaguliwa tarehe 11 Desemba 2026:

- [Historia ya matoleo ya Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) na [Historia ya matoleo ya Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): matoleo thabiti ya sasa ya kiteja yamebainishwa hapo juu; matoleo ambayo bado hayajatolewa si lengwa za usakinishaji.
- [Matoleo ya PyYAML](https://github.com/yaml/pyyaml/releases): kichanganuzi kilichobandikwa husoma metadata ya modeli iliyosafirishwa kwa kutumia `safe_load`; wasifu huu si faili kamili ya kufunga matoleo ya vitegemezi vyote.
- [Sanidi AutoML kwa SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, uainishaji na vikomo.
- [Mfano rasmi wa AutoML ya jedwali](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): kazi za watoto na vizalia vinavyozalishwa; seti yake ya data inatofautiana na yetu.
- [Mwongozo wa sehemu ya mwisho inayosimamiwa ya MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): modeli zilizosajiliwa, utoaji alama bila msimbo na utoaji alama maalumu uliofafanuliwa, na `input_data`.
- [Uthibitishaji wa sehemu ya mwisho](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) na [ruhusa za nafasi ya kazi](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Taarifa ya usaidizi wa SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): usaidizi uliisha tarehe 30 Juni 2026; hili halimaanishi kwamba kila kazi iliyopo ya v1 iliacha kufanya kazi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->