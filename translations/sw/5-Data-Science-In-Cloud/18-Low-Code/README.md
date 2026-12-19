# Sayansi ya Data kwenye Wingu: njia ya Low-Code/na No-Code

## Utangulizi

Umejifunza kukusanya, kuchanganua na kuwasilisha data. Sasa tumia maamuzi hayo hayo katika
hiyo hiyo kwenye **Azure Machine Learning Studio** ili kusanidi jaribio la kawaida la AutoML la
data ya jedwali. AutoML hujaribu algoriti na mipangilio; bado wewe
ndiye unayeamua kama data, lengo na tathmini vinafaa.

Maandalizi ya ndani yanaweza kukamilishwa bila akaunti ya Azure. Mafunzo na
utekelezaji wa hiari hutumia rasilimali zinazolipiwa na huhitaji idhini ya wazi.
Uundaji wa data, mafunzo yenye mipaka, ukaguzi wa matokeo na usajili wa modeli
vimekaguliwa katika kivinjari kamili. Utoaji wa huduma wa hiari ulifaulu ukaguzi wa SDK na HTTPS,
lakini paneli ya Test ya kivinjari iliripoti hitilafu ya mtandao. Utekelezaji na
rekodi ya uthibitishaji iliyo hapa chini inaeleza mpaka huo. Lebo za UI zinaweza kutofautiana; tumia miongozo rasmi iliyounganishwa na urekodi tofauti badala ya
kubahatisha unapofanya
operesheni inayolipiwa.

[Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Malengo ya Kujifunza

Utaeleza tatizo la uainishaji, kukagua kipengee cha data chenye matoleo,
kusanidi utafutaji mdogo wa AutoML na kutafsiri matokeo yake ya uthibitishaji. Ujuzi huu
unahusika pia katika mtiririko wa kazi wa Python SDK v2 wa somo la 19 kwenye jukwaa hilohilo.

Pia utajifunza kutenganisha mafunzo na utabiri wa hiari na kuweka
rekodi ya usafishaji. Kitendo kilichofaulu kwenye kiolesura si ushahidi kwamba modeli ni
salama au muhimu kwa kundi la watu inayokusudiwa.

## Misingi ya Dhana

Jaribio **hupanga** kazi za mafunzo zinazohusiana. Kazi **ni** uendeshaji mahususi,
na **kazi zake tanzu** ni majaribio yanayojaribu modeli tofauti. Kipengee cha **data
hutaja** seti ya data na toleo ili uweze kufuatilia ingizo baadaye.

Mfano wetu unatumia seti ya data ya kihistoria ya Heart Failure Clinical Records.
`DEATH_EVENT` ni kifo wakati wa ufuatiliaji kwa wagonjwa ambao tayari walikuwa na
moyo kushindwa kufanya kazi—si mshtuko wa moyo wala mwanzo wa kushindwa kwa moyo. Hili ni zoezi
la kujifunza tu, si huduma ya kutabiri kimatibabu. Vipindi vya ufuatiliaji hutofautiana,
kundi la utafiti ni dogo, na zoezi la uainishaji wa makundi mawili halichukui nafasi ya uchanganuzi wa
muda wa kuishi au uthibitishaji wa kitabibu.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Elewa na uandae data

Anza kwa kuamua ni taarifa gani zitakazopatikana wakati utabiri unapofanywa. Kwa
zoezi hili tunatumia vipimo vya mwanzo na kuondoa muda wa ufuatiliaji `time`.
Kujumuisha kipimo kinachojulikana baadaye tu ni **kuvuja kwa taarifa
wakati wa utabiri**: kunaweza kufanya uthibitishaji uonekane bora bila kusaidia utabiri halisi.

CSV ya awali ina safu wima hizi 13. Hifadhi safu wima za nambari za aina mbili kama 0/1;
usizibadilishe kiholela kuwa mifuatano au thamani za Boolean za JSON kati ya
mafunzo na utabiri.

| Safu wima | Maana / vipimo |
| --- | --- |
| `age` | Umri kwa miaka |
| `anaemia` | Kupungua kwa chembe nyekundu za damu au hemoglobini, huwekewa thamani 0/1 |
| `creatinine_phosphokinase` | Kiwango cha kimeng'enya cha CPK, mcg/L katika maelezo ya chanzo |
| `diabetes` | Kiashirio cha kisukari, 0/1 |
| `ejection_fraction` | Asilimia ya damu inayotoka moyoni kwa kila mkazo |
| `high_blood_pressure` | Kiashirio cha shinikizo la damu, 0/1 |
| `platelets` | Platelets, kiloplatelets/mL katika maelezo ya chanzo |
| `serum_creatinine` | Creatinine ya seramu, mg/dL |
| `serum_sodium` | Sodiamu ya seramu, mEq/L |
| `sex` | Uwekaji wa msimbo wa jinsia wa aina mbili katika chanzo; usikisie kuwa ni ufafanuzi kamili wa jinsia |
| `smoking` | Kiashirio cha uvutaji sigara, 0/1 |
| `time` | Kipindi cha ufuatiliaji kwa siku; kiondoe kwenye viashirio vya utabiri wa mwanzo |
| `DEATH_EVENT` | Kifo wakati wa ufuatiliaji, 0/1; lengo, si kipengele cha ingizo |

Tumia [seti ya data ya UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([pakua ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Kioo cha [Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
ni chanzo mbadala tu ikiwa CSV inalingana na checksum iliyo hapa chini.
Hifadhi [sifa ya CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
na taja chanzo: Chicco na Jurman (2020), *Mafunzo ya mashine yanaweza kutabiri
kuishi kwa wagonjwa wenye kushindwa kwa moyo kutokana na creatinine ya seramu na sehemu ya
kutolewa kwa damu pekee*. Kundi la awali la wagonjwa limefafanuliwa katika
nyaraka za seti ya data zilizounganishwa. Kichwa cha makala si idhini ya kitabibu.

Chanzo kilichokaguliwa kina **safu 299, sifuri 203 za lengo na moja 96**. SHA-256 ya CSV yake
ni:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Tumia [maelekezo ya maandalizi ya ndani ya somo la 19](../19-Azure/README.md#acquire-and-prepare-the-data)
ili kupata mgawanyo halisi wa safu 239 za mafunzo/na safu 60 za majaribio. Kuendesha kisaidizi hicho kidogo cha ndani
ni maandalizi ya hiari kwa somo hili la low-code, si mafunzo ya Azure SDK.
Mwalimu anaweza kuwapa wanafunzi folda zilizoandaliwa na faili ya maelezo ya data ikiwa
wanapendelea njia inayotumia UI pekee. Usibadilishe kimyakimya na kutumia
seti ya data ambayo haijathibitishwa.

Pakia tu `artifacts/train` folda. Ina `records.csv`, pamoja na viashirio 11 vya
mwanzo na `DEATH_EVENT`, na faili ya `MLTable` . `MLTable` ni faili ndogo ya
maandishi yenye maelekezo ya kusoma: hutaja CSV na kubainisha kitenganishi chake, usimbaji, vichwa na aina ya nambari kamili ya
. Maandishi ya CSV hayana `DEATH_EVENT`aina za safu wima. Bila ubadilishaji wa wazi kuwa nambari kamili, Studio inaweza kukisia lebo za desimali
na kuzikataa kwa uainishaji, hata kama kila thamani ni 0 au 1.
Mtiririko wa kazi wa
Table **mltable (wa Studio)** unahitaji faili hii pamoja na data;
kupakia CSV pekee hakutoshi.

Hakikisha folda hii ina faili hizo mbili tu na kwamba `time` imeondolewa
kwenye CSV. Hifadhi `artifacts/test/records.csv` na `request.json` ndani
kwa tathmini ya mwisho. Kuna visa 19 chanya katika data ya majaribio. Usipakie folda nzima ya
artifacts, ambayo itachanganya safu za mafunzo na za majaribio.

## 2. Sanidi jaribio dogo la Studio

Kabla ya kuingia Studio, kubaliana kuhusu workspace, usajili na rasilimali/iliyopo
ya kikundi, eneo, ruhusa zilizoidhinishwa na msimamizi, mgao wa CPU, bajeti ya fedha
na mwenye jukumu la usafishaji. Usitengeneze workspace wala kuomba jukumu pana la Owner
ili tu kupita hitilafu ya ruhusa. Ofa ya usajili au salio la mkopo haihakikishi kwamba
jaribio hili halitatozwa.

Ingia kwenye [Azure Machine Learning Studio](https://ml.azure.com) baada tu ya
idhini. Mafunzo rasmi ya [kutumia no-code](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
yanaeleza skrini za kuunda kazi lakini yanatumia **seti tofauti ya data**. Baadhi ya
mifano ya utekelezaji katika ukurasa huo bado inaeleza utoaji wa huduma wa ACI/ambao uthibitishaji wake umezimwa;
usitumie mipangilio hiyo hapa. **Utekelezaji wetu wa hiari unafuata**. mwongozo wa sasa wa endpoint ya managed MLflow badala yake.
Tumia kivinjari kamili kuingia kwa mwingiliano na ukamilishe ombi lolote la Windows Hello,

ufunguo wa usalama au uthibitishaji wa vipengele vingi humo. Angalia
Profile **na** Switch **Directory
ili kivinjari kitumie akaunti, directory na usajili ulioidhinishwa.** Uthibitishaji wa Azure CLI ni tofauti: kipindi cha CLI kinachofanya kazi hakithibitishi
ni akaunti gani inayotumiwa na Studio.
Chagua workspace iliyoidhinishwa. Nenda kwenye

1. Authoring → Automated ML → New **Automated ML job
   Mchawi uliokaguliwa unaweka mipangilio yake chini ya sehemu za**. Training **method
   Basic settings**, **Task type & data**, **Task settings**, **Compute**,
   **na** Review **Ukialikwa kuchagua mbinu, chagua mafunzo ya kiotomatiki.**. Katika
2. Basic settings **taja jaribio, kwa mfano**, na uipe kazi jina la kipekee utakalorekodi. `heart-failure-education`
   Chini ya
3. Task type & data **chagua**, Classification **Kwa kipengee kipya,**. chagua
   Create **na ukiite** . Ikiwa jina hilo `heart-failure-baseline-studio`tayari lipo, acha mchawi wa kazi wazi na ufungue orodha ya
   Data **ya workspace katika kichupo kingine cha kivinjari. Chagua kipengee kilichopo na uchague**
   New version
   **badala ya kuunda jina linalojirudia. Katika mtiririko wowote, hifadhi** Table
   **mltable (kama aina yake, kisha chagua)** From local files **Chagua datastore iliyoidhinishwa, kisha**.
4. Upload folder **na uchague** pekee. Faili yake ya
   `artifacts/train`lazima ijelee `MLTable` kwa kitenganishi cha koma, `./records.csv` usimbaji wa UTF-8, vichwa vya safu ya kwanza na ubadilishaji wa nambari kamili kwa
   ; kisaidizi cha maandalizi huandika mipangilio hii. Thibitisha kuwa
   `DEATH_EVENT`faili zote mbili zimekamilisha kupakiwa, huku
   Overwrite if already exists
   **ikiwa imezimwa. Mtiririko huu hutumia** maelekezo ya kusoma badala ya skrini tofauti ya umbizo la CSV. `MLTable`
   Kagua na uunde kipengee cha data. Kipengee kipya huanza kwa toleo
5. ; marekebisho `1`huunda toleo jipya. Rekodi aina, ID na toleo lake. Rudi kwenye mchawi wa kazi,
   Refresh
   orodha ya data na uchague kipengee hicho tena kwa uwazi: **kuburudisha tu kunaweza kuacha chaguo la awali likiwa limehifadhiwa. Usibadilishe faili** zinazotegemewa na toleo la awali. Jina tofauti huepusha kuchanganya kipengee hiki na MLTable ya somo la 19.
   Hakikisha faili chanzo ina safu 239
   na safu wima 12 za nambari, ina aina zote mbili za lengo na haina
   `heart-failure-baseline-train:1` , na kagua
   safu wima ambazo Studio husoma kabla ya mafunzo. `time`Chagua
   kama lengo na uhakikishe Studio inaripoti aina ya nambari kamili,
6. si `DEATH_EVENT` Decimal
   Chagua **AUCWeighted**. kama kipimo kikuu **Tahajia ya SDK:** . Chagua
   (uthibitishaji wa k-fold `AUC_weighted`)na uweke **Number of cross validations** kuwa
   **Kubadilisha chaguo la data kunaweza** kuweka upya sehemu hii, kwa hiyo ikague tena kabla ya kutuma. Acha **3**. Test data
   ikiwa **None** usitumie faili ya majaribio iliyotengwa kuchagua modeli.
   **Fungua**; View additional configuration settings
7. Zima **Explain best**. model **na
   Enable ensemble stacking** Zima **Use all supported**. models **kisha chagua
   LogisticRegression**, na **RandomForest** chini ya **Allowed models** Acha sehemu ya hiari ya
   **Positive class label**. wazi ili itumie **uchaguzi wa kiotomatiki. Huu ni mpangilio wa modeli, si sehemu ya kuingia: funga** mapendekezo ya kidhibiti nenosiri na uondoe maelezo yoyote ya akaunti yaliyojazwa kiotomatiki.
   Hifadhi mipangilio hii. Rekodi orodha sawia ya modeli zitakazozuiwa ikiwa kiolesura
   chako kinatoa chaguo hilo badala yake.
   Panua
   Limits
8. Weka **Max trials**. kuwa **Max concurrent trials** kuwa **3**, **Max nodes**
   kuwa **1**, **Experiment timeout** dakika **1**, **kuwa (na)** Iteration timeout **20**
   dakika **kuwa (Kiolesura cha Studio kilichokaguliwa)** hukataa muda wa iteration ulio chini ya dakika 15; usinakili kikomo cha dakika tano cha mfano wa SDK **15**. kwenye sehemu hii. Kagua kama kuna ujumbe wa uthibitishaji ndani ya sehemu
   kabla ya kuendelea.
   Chagua kundi la CPU la
   compute
9. lililoidhinishwa **kiwango cha chini cha**, kiwango cha juu cha **0**, nodi, **1** lenye
   sekunde 120 **kabla ya kupunguza ukubwa likiwa halitumiki. Usitumie** compute instance inayofanya kazi daima au mipangilio ya serverless ambayo haijakaguliwa. Chagua SKU halisi
   baada tu ya kukagua kumbukumbu, bei, uwezo wa eneo na mgao.
   Kagua mipangilio yote kabla ya
10. Submit training job **Ikiwa UI ya sasa haiwezi**. kuweka mipaka hiyo, simama kabla ya kutuma na utumie usanidi wa SDK v2 ulio wazi
    katika somo la 19 badala ya kukubali mipangilio chaguomsingi isiyo na vizuizi.
    Kiolesura cha Studio kilichokaguliwa kina kitufe cha stacking, lakini hakina kitufe tofauti cha voting.

Mbinu zote mbili huchanganya modeli zilizofunzwa; kuzima stacking pekee hakuthibitishi
kuwa voting imezimwa. Kazi ya voting-ensemble inaweza kuongeza kazi baada ya majaribio ya
utafutaji. Wasifu wa SDK wa somo la 19 huzima mbinu zote mbili waziwazi na
hutumia muda wa majaribio wa dakika tano. Chagua wasifu unaolingana na bajeti yako iliyoidhinishwa
badala ya kuzichukulia usanidi huo wawili kuwa sawa.
Fuatilia kazi na gharama. Ikiwa muda wa ukuta utafika dakika 30, ghairi kazi ambayo haijakamilika

katika Studio, thibitisha kughairiwa kisha usafishe. Muda wa mwisho wa utafutaji si
kikomo cha juu cha matumizi: utoaji wa rasilimali, maelezo na operesheni nyingine zinaweza kuongeza muda
na gharama. Bajeti ndogo inaweza kuisha kihalali bila kupata modeli iliyofaulu.
3. Kagua matokeo, si ubao wa wanaoongoza pekee

## Baada ya kazi kuu kufikia hali ya

Completed **fungua**, Models + child jobs **na ukague** Metrics
za jaribio lililochaguliwa. **Rekodi vitambulisho vya kazi kuu na kazi tanzu, toleo la data ya mafunzo,**. toleo la mazingira lililotatuliwa, kipimo na mbinu ya uthibitishaji.
Kagua matriki ya mkanganyiko na recall ya kila darasa pamoja na AUC.
“Bora zaidi” humaanisha bora zaidi kati ya majaribio yaliyofanywa kwa kipimo hiki—si bora zaidi iwezekanavyo,

isiyo na upendeleo au halali kitabibu. Maelezo ya vipengele yanaeleza tabia ya modeli iliyofitishwa,
si uhusiano wa kisababishi. Kuzalisha maelezo ni kazi ya hiari,
yenye bajeti yake tofauti.
Katika sehemu ya

Outputs + logs **ya kazi tanzu iliyochaguliwa, tafuta folda ya modeli ya MLflow**, iliyo na
, sahihi yake, `MLmodel`na modeli iliyohifadhiwa. Soma metadata ya mazingira ya utekelezaji pamoja na `conda.yaml`, `python_env.yaml`,
`requirements.txt` majina ya vipengele; mazingira ya utekelezaji wa mafunzo ni tofauti na mazingira yako ya Python ya ndani.
Fungua upau wa zana wa kazi tanzu na uchague
More commands → Register model

Chagua matokeo yaliyotajwa **yenye folda hiyo, thibitisha aina ya**. MLflow
na uweke **jina na toleo la modeli. Kagua kabla ya** Register
Fuata kiungo cha mafanikio na uhakiki **aina na toleo la modeli pamoja na kiungo cha**. Created by job
ikilinganishwa na kazi tanzu iliyochaguliwa. **Ikiwa artifacts hazipo, chunguza kazi badala ya kuchagua nyingine.** Jaribu kutatua tatizo la kazi yenyewe
.
pickle ya nasibu. Linganisha na
[mwongozo rasmi wa usajili](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Utekelezaji wa hiari wa HTTPS na usafishaji

Unaweza kumaliza somo la mafunzo bila kuacha huduma ya wavuti ikiendelea kufanya kazi.
Utekelezaji ni wa hiari na una/ruhusa/na kizuizi cha bajeti tofauti.
Instansi zinazodhibitiwa mtandaoni zinaweza kutozwa hata wakati hakuna maombi yanayofika.

Ili kujaribu makisio, tumia **Endpoints → Real-time endpoints → Create** na uchague
modeli ya MLflow iliyosajiliwa. Chagua **More options** badala ya kuwasilisha mara moja
kidirisha cha utekelezaji wa haraka: chaguo-msingi lililowekwa alama lilikuwa instansi tatu.
Katika **Endpoint**, chagua jina la kipekee, **Managed** compute na **Microsoft Entra
ya tokeni (Azure AD)** uthibitishaji (`aad_token`). Thibitisha kuwa
utambulisho ulioingia una ruhusa ya kufanya scoring. Kagua mipangilio ya utekelezaji na compute,
ikiwemo instansi moja tu ya serving iliyoidhinishwa, kabla ya kuwasilisha chochote.

Utekelezaji wa MLflow usiohitaji msimbo unaweza kutengeneza mazingira ya scoring kutoka kwa modeli.
Kagua vitegemezi vyake na vyanzo vya vifurushi vilivyoidhinishwa na shirika lako kabla ya
kuruhusu build. Somo la 19 badala yake hutoa mazingira yaliyotatuliwa na kuratibiwa na Microsoft
yaliyo na adapta ya scoring iliyoainishwa wazi na kuthibitisha
vizalia vya modeli vilivyopakuliwa.

Hatua ya mchawi wa kina ya **Code + environment** ina hatua ya **Customize environment
na script ya scoring** ya kubadilisha. Kwa njia hiyo iliyoainishwa wazi, chagua
[adapta ya scoring ya somo la 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) na toleo halisi la mazingira lililoratibiwa
lililorekodiwa kwa modeli. Usibadilishe kwa toleo jipya zaidi la kiteuzi. Katika kiolesura kilichokaguliwa,
liliorodheshwa, lakini `ai-ml-automl:65` liliorodheshwa, lakini
uchujaji wa toleo lililotatuliwa la modeli `41` haukuonyesha matokeo. Ukurasa wa sajili wenye matoleo na rejeleo la SDK
bado vilipatikana. Toleo au mipangilio ya uthibitishaji inayohitajika isipopatikana katika mchawi, simama kabla ya
toleo au mipangilio ya uthibitishaji inayohitajika isipopatikana katika mchawi, simama kabla ya
**Deploy** na utumie usanidi wa SDK ulioainishwa wazi wa somo la 19 pamoja na idhini; usi
zime uthibitishaji wala kujenga mazingira mbadala ambayo hayajakaguliwa.

Rekodi kama utekelezaji uliundwa kupitia Studio au SDK. Kisha kagua
mazingira halisi ya serving na sahihi ya modeli dhidi ya ombi la vipengele 11.
Subiri hadi utekelezaji ufikie hali ya **Imefaulu**; kiolesura kilichokaguliwa
hakikuonyesha **Jaribu** wakati bado kilikuwa kinaunda utekelezaji. Fungua **Jaribu**,
chagua utekelezaji unaokusudiwa waziwazi, kisha ubandike kilichoandaliwa `request.json`.
Mfano huu mfupi unaonyesha muundo huohuo ukiwa na safu moja:

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

Safu iliyo hapo juu ni ya kubuni na inaonyesha muundo pekee. Usijumuishe kamwe lengo
au muda wa ufuatiliaji katika ombi. Bahasha hii ya `input_data` maombi inalingana na serving ya MLflow
isiyohitaji msimbo na adapta ya somo la 19; script nyingine maalum zinaweza kuhitaji
muundo tofauti. Thibitisha kuwa
URI ya endpoint inaanza kwa **HTTPS**, acha uthibitishaji wa TLS ukiwa umewashwa, na kamwe
usibandike vitambulisho vya kuingia katika daftari lililohifadhiwa.

Chagua **Jaribu** na ukague jibu halisi. Ikiwa kidirisha kitaonyesha
**Hitilafu ya Mtandao**, usihesabu ujumbe huo kama makisio wala kubadilisha
uthibitishaji, TLS au ulinzi wa kivinjari ili kuufanya utoweke. Rekodi hitilafu ya
kivinjari kando na ukaguzi wowote wa SDK ulioidhinishwa wa/HTTPS. Wakati wa
uthibitishaji, ombi la safu moja kutoka kwenye seti ya majaribio iliyohifadhiwa lilifaulu kupitia
HTTPS iliyothibitishwa, lakini ombi hilohilo katika Studio lilionyesha
**Imeshindwa kujaribu modeli: Hitilafu ya Mtandao**.

Tarajia lebo moja ya darasa kwa kila safu, si mfuatano uliohakikishwa `[true, false]` Sufuri
inamaanisha modeli iliyofitichwa ilichagua darasa la “hakuna kifo kilichorekodiwa wakati wa ufuatiliaji”;
haithibitishi kwamba mtu yuko salama au hatapata mshtuko wa moyo. Tumia
lebo halisi zilizotengwa mara moja kuripoti usahihi, recall na
msingi wa darasa lenye wingi. Andika kutokuwa na uhakika badala ya kurekebisha modeli kwa seti ya mwisho ya majaribio.

Baada ya kujaribu—au baada ya utekelezaji kushindwa—futa **endpoint na deployments za zoezi hili pekee**
Komesha kazi ambazo hazijakamilika, futa klasta maalum ya mafunzo,
na usimamishe/futa instansi yoyote ya compute iliyoundwa kando. Thibitisha kuwa majina hayo
hayapo na hakuna nodi zinazoendeshwa. Rekodi uthibitisho wa usafishaji. Data iliyopakiwa
vipengee vya modeli, hifadhi, picha za sajili na kumbukumbu vinaweza kuendelea kutozwa;
kuhifadhi vipengee kwenye hifadhi si sawa na kufuta baiti zake. Kufuta kikundi kizima cha rasilimali
kunahitaji uthibitisho tofauti kwamba rasilimali zote ni za zoezi hili.
Uhifadhi wa soft-delete wa Azure ML unaweza kuhifadhi jina la workspace iliyoondolewa; tumia
jina jipya kwa zoezi jipya la muda mfupi badala ya kurejesha au kufuta kabisa
workspace ambayo umiliki wake hujathibitisha.

## Kuunganisha Yote

Studio na SDK v2 huonyesha maamuzi yale yale ya ML, hata wakati wachawi wao wa
vipengee vya data wanatofautiana. Hifadhi pamoja hash ya data asilia, faili ya manifest ya mgawanyo iliyotayarishwa,
vitambulisho vya vipengee/matoleo, kazi,/mazingira,/vitambulisho vya modeli, tathmini na usafishaji.

Tarehe 11 Desemba 2026, mwongozo kamili wa kivinjari ulipakia data ya mafunzo iliyotayarishwa,
uliunda toleo lililosahihishwa la kipengee lenye lengo la nambari kamili na kuwasilisha kazi moja ya Studio yenye mipaka
iliyo wazi. Ilikamilika kwa takriban dakika 12. Ubao wa matokeo ulikuwa na majaribio mawili ya
RandomForest na VotingEnsemble moja iliyoshinda, pamoja na AUC ya cross-validation
yenye uzani **0.7644**. Vipimo vya mshindi, faili za MLflow na metadata ya wakati wa utekelezaji
vilikaguliwa kabla ya kuisajili kupitia Studio.

Mchanganyiko ghafi wa matrix ya mkanganyiko uliunganisha folds tatu za uthibitishaji. Safu ni lebo halisi
na safu-wima ni lebo zilizotabiriwa:

| Darasa halisi | Lililotabiriwa 0 | Lililotabiriwa 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Kwa darasa la 1, **recall** ni sehemu ya chanya halisi zilizopatikana:
`38 / (39 + 38)`, au **49.35%**. Hilo ni onyo muhimu dhidi ya kuitathmini
modeli kwa AUC pekee. Hesabu hizi zinaeleza safu za cross-validation za mafunzo,
si seti ya majaribio ya safu 60 iliyotengwa. Uwiano unaokokotolewa kutoka kwa hesabu zilizounganishwa pia
unaweza kutofautiana na wastani wa vipimo vya kila fold katika Studio.

Mchawi wa endpoint ulikaguliwa kando: uthibitishaji wa Entra na script maalum ya
scoring zilipatikana, lakini runtime halisi iliyoratibiwa haikuorodheshwa.
Njia mbadala ya SDK iliyoidhinishwa ilitekeleza modeli iliyosajiliwa na Studio kwa kutumia adapta ya kozi
na runtime halisi. Utekelezaji wa SDK na HTTPS iliyothibitishwa vilirejesha
makisio yale yale 60 yaliyotengwa. Maombi yenye safu-wima zinazokosekana na nambari kamili kubwa mno
yalikataliwa kwa HTTP 424 na hali ya modeli 400; hayakuhesabiwa kuwa makisio.

Kwenye seti hiyo ya majaribio ambayo haikuguswa, usahihi ulikuwa **71.67%**, ikilinganishwa na **68.33%**
msingi wa darasa lenye wingi. Recall ya darasa la vifo ilikuwa **26.32%** (kesi 5 kati ya 19);
recall ya darasa la wasiofariki ilikuwa **92.68%** (38 kati ya 41). Hizi ni safu na
vipimo tofauti na matokeo ya cross-validation yaliyo hapo juu. Lebo za madarasa pekee ndizo
zilikusanywa, kwa hiyo AUC ya seti ya majaribio iliyotengwa haikukokotolewa.

Kichupo asilia cha Test kilikaguliwa baada ya utekelezaji. Ombi lililoanzishwa
na mtumiaji lilionyesha **Imeshindwa kujaribu modeli: Hitilafu ya Mtandao**, hivyo makisio kupitia kivinjari bado
hayajathibitishwa licha ya ukaguzi wa huduma kufaulu. Hii si madai ya
utekelezaji kupitia UI pekee wala mafanikio ya UI kuanzia mwanzo hadi mwisho. Tazama somo la 19 kwa matokeo ya
modeli tofauti iliyofunzwa kwa SDK. Bado unahitaji kuthibitisha quota yako, ruhusa, uoanifu wa mazingira,
utekelezaji, gharama na usafishaji; ukaguzi wa awali
si dhamana wala uthibitishaji wa kimatibabu.

## Wakati wa Mazoezi

Kamilisha [kazi](assignment.md). Ikiwa huna ufikiaji wa wingu, wasilisha
mkataba wa data na mpango wa usanidi uliofafanuliwa kwa maelezo, huku hatua za moja kwa moja zikiwa zime
wekwa wazi kuwa zimezuiwa; usibuni picha za skrini au vipimo.

Kwa maelezo zaidi kuhusu classical ML, tazama mtaala wa Microsoft wa
[ML for Beginners kuhusu uainishaji](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Unaongeza maarifa kuhusu dhana za tathmini bila kubadilisha jukwaa la somo hili.

Kwa mada nyingine ya hiari, chunguza ya Microsoft
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners).
Masomo yake ya programu za generative AI hayachukui nafasi ya jaribio hili la classical Azure ML
Studio wala kuongeza masharti kwenye kazi.

## Mwongozo wa Suluhisho

Linganisha usanidi wako na jedwali pamoja na mipangilio ya kazi yenye mipaka katika
[somo la 19](../19-Azure/README.md). Rejeleo lake linajumuisha ukaguzi wa maombi ya ndani
na mtiririko wa hiari wa Azure wenye ulinzi. Algorithm tofauti iliyoshinda au
makisio tofauti si kosa lenyewe.

Badala yake, hakikisha kuwa lengo/na vipengele ni sahihi, seti ya majaribio ilitengwa,
vipimo ni nambari halali, asili ya data imerekodiwa na usafishaji umethibitishwa. Kukosa quota
au kushindwa kwa uendeshaji wa mafunzo kunapaswa kurekodiwa kwa uaminifu.

## Jaribio la Maarifa

1. Kwa nini kipimo cha ufuatiliaji kinapaswa kuondolewa kwenye makisio ya msingi?
2. Kwa nini AUC ya juu ya uthibitishaji haionyeshi manufaa ya kimatibabu?

## Muhtasari wa Sura

Uliunganisha maamuzi kuhusu seti ya data na mtiririko wa AutoML wa Studio na kujifunza
kutofautisha jaribio dogo la kielimu na mfumo wa kiutendaji. Katika
somo lijalo utaeleza maamuzi hayo hayo kwa kutumia SDK v2 inayotumika.

[Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Mapitio na Kujisomea

Vyanzo vilivyokaguliwa tarehe 11 Desemba 2026:

- [Sanidi AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Endpoints za Managed MLflow na muundo wa ingizo](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Thibitisha utambulisho wa endpoints za mtandaoni](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Seti ya data ya UCI na maelezo ya chanzo](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Picha za skrini za zamani za hazina ni vielelezo vya kihistoria, si ushahidi
wa tabia ya sasa ya UI. Hakuna maana kwamba Azure Container Instances inasitishwa;
kozi hii sasa inachagua endpoints zinazodhibitiwa na kuthibitishwa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->