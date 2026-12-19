# Data Science sa Cloud: ang Low-Code/paraan na No-Code

## Panimula

Nagsanay ka nang kumuha, magsuri, at magpabatid ng datos. Ngayon, gamitin ang mga
parehong pasyang iyon sa **Azure Machine Learning Studio** upang mag-configure ng isang klasikong
tabular na AutoML experiment. Sinusubukan ng AutoML ang mga algorithm at setting; ikaw pa rin ang
magpapasya kung angkop ang datos, target, at pagsusuri.

Maaaring kumpletuhin ang lokal na paghahanda nang walang Azure account. Gumagamit ng may bayad na resource ang pagsasanay at
opsyonal na deployment, at nangangailangan ang mga ito ng tahasang pahintulot.
Nasuri na sa isang buong browser ang paggawa ng datos, limitadong pagsasanay, pagsusuri ng resulta, at pagpaparehistro ng modelo.
Nakapasa sa mga pagsusuri ng SDK at HTTPS ang opsyonal na paglalathala ng serbisyo,
ngunit nag-ulat ng error sa network ang Test panel ng browser. Ipinapaliwanag sa tala sa deployment at
pagpapatunay sa ibaba ang hangganang ito. Maaaring mag-iba ang mga label sa UI; gamitin ang
mga naka-link na opisyal na gabay at itala ang mga pagkakaiba sa halip na manghula sa isang
operasyong may bayad.

[Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Mga Layunin sa Pagkatuto

Ilalarawan mo ang isang problema sa pag-uuri, susuriin ang isang asset ng datos na may bersyon,
magko-configure ng maliit na paghahanap sa AutoML, at magpapakahulugan sa mga resulta ng pagpapatunay nito. Mailalapat ang mga
kasanayang ito sa workflow ng Python SDK v2 sa aralin 19, sa parehong platform.

Matututuhan mo ring ihiwalay ang pagsasanay sa opsyonal na inference at magtago ng
tala ng paglilinis. Hindi patunay na ligtas o kapaki-pakinabang ang isang modelo para sa nilalayong populasyon ang matagumpay na pagkilos sa interface.
para sa nilalayong populasyon.

## Pundasyong Konseptuwal

Ang isang **experiment** ay nagbubuklod sa magkakaugnay na training job. Ang isang **job** ay isang partikular na pagtakbo,
at ang mga **child job** nito ang mga trial na sumusubok ng iba't ibang modelo. Ang isang **data
asset** ay nagbibigay ng pangalan sa dataset at bersyon upang matunton mo ang mga input sa hinaharap.

Ginagamit ng ating halimbawa ang makasaysayang dataset na Heart Failure Clinical Records.
`DEATH_EVENT` ay pagkamatay habang nasa follow-up ang mga pasyenteng nagkaroon na ng
heart failure—hindi atake sa puso at hindi ang pagsisimula ng heart failure. Pagsasanay lamang ito
at hindi serbisyong medikal na panghuhula. Nagkakaiba ang mga panahon ng follow-up, maliit ang
cohort, at hindi kapalit ng survival analysis o klinikal na pagpapatunay ang pagsasanay sa binary classification na ito.
o klinikal na pagpapatunay.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Unawain at ihanda ang datos

Magsimula sa pagpapasya kung anong datos ang makukuha sa oras ng paghula. Para sa pagsasanay na ito,
gagamit tayo ng mga sukat sa baseline at hindi isasama ang tagal ng follow-up `time`.
Kapag isinama ang sukat na malalaman lamang sa bandang huli, magkakaroon ng **pagtagas sa oras ng
paghuhula**: maaari nitong pagandahin ang resulta ng pagpapatunay nang hindi nakatutulong sa tunay na paghula.

May 13 kolum ang orihinal na CSV. Panatilihing 0 ang mga numerikong binary na kolum;/1;
huwag basta-bastang gawing string o Boolean JSON value ang mga ito sa pagitan ng
pagsasanay at inference.

| Kolum | Kahulugan / mga yunit |
| --- | --- |
| `age` | Edad sa mga taon |
| `anaemia` | Pagbaba ng mga pulang selula ng dugo o hemoglobin, naka-code bilang 0/1 |
| `creatinine_phosphokinase` | Antas ng CPK enzyme, mcg/L sa paglalarawan ng pinagmulan |
| `diabetes` | Palatandaan ng diabetes, 0/1 |
| `ejection_fraction` | Porsiyento ng dugo na ibinobomba palabas ng puso sa bawat pag-urong |
| `high_blood_pressure` | Palatandaan ng altapresyon, 0/1 |
| `platelets` | Mga platelet, kiloplatelet/mL sa paglalarawan ng pinagmulan |
| `serum_creatinine` | Serum creatinine, mg/dL |
| `serum_sodium` | Serum sodium, mEq/L |
| `sex` | Binary coding ng kasarian sa pinagmulan; huwag ipakahulugan bilang komprehensibong depinisyon ng gender |
| `smoking` | Palatandaan ng paninigarilyo, 0/1 |
| `time` | Panahon ng follow-up sa mga araw; huwag isama sa mga predictor ng baseline |
| `DEATH_EVENT` | Pagkamatay habang nasa follow-up, 0/1; target, hindi kailanman input feature |

Gamitin ang [UCI dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([i-download ang ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
Ang [Kaggle mirror](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
ay alternatibong pinagmulan lamang kung tugma ang CSV sa checksum sa ibaba.
Panatilihin ang pagkilala sa [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
at banggitin ang pinagmulan: Chicco at Jurman (2020), *Maaaring hulaan ng machine learning ang
survival ng mga pasyenteng may heart failure gamit lamang ang serum creatinine at ejection
fraction*. Inilalarawan ang orihinal na klinikal na cohort sa naka-link na
dokumentasyon ng dataset. Hindi nangangahulugang klinikal na pag-endorso ang pamagat ng papel.

Naglalaman ang nasuring pinagmulan ng **299 na row, 203 target na zero at 96 na one**. Ang SHA-256 ng CSV nito
ay:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Gamitin ang [mga tagubilin sa lokal na paghahanda sa aralin 19](../19-Azure/README.md#acquire-and-prepare-the-data)
upang makuha ang eksaktong 239-row na training/at 60-row na test split. Opsyonal ang pagpapatakbo ng maliit na lokal na
helper na ito bilang paghahanda sa araling low-code na ito, hindi ito Azure SDK training.
Maaaring magbigay ang instruktor ng mga inihandang folder at manifest sa mga mag-aaral na
mas nais ang landas na UI lamang. Huwag basta palitan ito ng hindi beripikadong
dataset.

I-upload lamang ang `artifacts/train` folder. Nilalaman nito ang `records.csv`, na may 11
predictor ng baseline at `DEATH_EVENT`, at isang `MLTable` file. `MLTable` ay isang maliit na
text file na may mga tagubilin sa pagbasa: tinutukoy nito ang CSV at ang delimiter,
encoding, header, at integer type ng `DEATH_EVENT`. Hindi naglalaman ng impormasyon tungkol sa mga uri ng kolum ang CSV text.
Kung walang tahasang conversion sa integer, maaaring mahinuha ng Studio ang mga label bilang decimal
at tanggihan ang mga ito para sa classification, kahit 0 o 1 ang bawat value.
Nangangailangan ang workflow na **Table (mltable)** ng Studio ng file na ito kasama ng datos;
hindi sapat ang pag-upload ng CSV lamang.

Tiyaking ang dalawang file lamang ang nasa folder na ito at `time` naalis na ang
mula sa CSV. Panatilihin ang `artifacts/test/records.csv` at `request.json` lokal
para sa pinal na pagsusuri. May 19 na positibong test case. Huwag i-upload ang buong
artifacts folder, dahil mapaghahalo nito ang mga row ng train at test.

## 2. Mag-configure ng maliit na Studio experiment

Bago buksan ang Studio, magkasundo muna tungkol sa umiiral na workspace, subscription,/resource
group, rehiyon, mga pahintulot na inaprubahan ng administrator, CPU quota, badyet,
at taong mamamahala sa paglilinis. Huwag gumawa ng workspace o humiling ng malawak na Owner role
para lamang lampasan ang pagkabigo sa pahintulot. Hindi garantiya ng libreng paggamit sa experiment na ito ang isang subscription offer o credit.
o credit.

Mag-sign in sa [Azure Machine Learning Studio](https://ml.azure.com) pagkatapos lamang ng
pag-apruba. Inilalarawan ng [opisyal na tutorial na walang code](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
ang mga screen sa paggawa ng job ngunit gumagamit ito ng **ibang dataset**. May ilan sa
mga halimbawa ng deployment sa pahinang iyon na naglalarawan pa rin ng ACI/na walang authentication
para sa paghahatid; **huwag gamitin dito ang mga setting na iyon**. Sa halip, sinusunod ng opsyonal nating deployment ang
kasalukuyang gabay para sa managed MLflow endpoint.

Gumamit ng buong browser para sa interactive na pag-sign in at kumpletuhin doon ang anumang prompt ng Windows Hello,
security key o multifactor. Tingnan ang **Profile** at **Switch
Directory** upang gamitin ng browser ang aprubadong account, directory, at subscription.
Hiwalay ang authentication ng Azure CLI: hindi kinukumpirma ng gumaganang CLI session
kung aling account ang ginagamit ng Studio.

1. Piliin ang aprubadong workspace. Pumunta sa **Authoring → Automated ML → New
   Automated ML job**. Pinagpangkat-pangkat ng nasuring wizard ang mga setting nito sa ilalim ng **Training
   method**, **Basic settings**, **Task type & data**, **Task settings**,
   **Compute** at **Review**. Piliin ang automated training kung hihingan ng paraan.
2. Sa **Basic settings**, pangalanan ang experiment, halimbawa `heart-failure-education`
   at bigyan ang job ng natatanging pangalan na itatala mo.
3. Sa ilalim ng **Task type & data**, piliin ang **Classification**. Para sa bagong asset,
   piliin ang **Create** at pangalanan ito ng `heart-failure-baseline-studio`. Kung umiiral na ang pangalang iyon,
   panatilihing bukas ang job wizard at buksan ang **Data**
   listahan ng workspace sa isa pang tab ng browser. Piliin ang umiiral na asset at piliin ang
   **New version** sa halip na gumawa ng duplicate na pangalan. Sa alinmang paraan, panatilihin ang
   **Table (mltable)** bilang uri nito, pagkatapos ay piliin ang **From local files**.
4. Piliin ang aprubadong datastore, pagkatapos ay **Upload folder** at piliin lamang ang
   `artifacts/train`. Dapat ituro ng `MLTable` nito ang `./records.csv` na may comma
   delimiter, UTF-8 encoding, header sa unang row, at conversion sa integer para sa
   `DEATH_EVENT`; isinusulat ng preparation helper ang mga setting na ito. Tiyaking matapos ang pag-upload ng dalawang
   file, at panatilihing naka-off ang
   **Overwrite if already exists** . Ginagamit ng paraang ito ang `MLTable`
   mga tagubilin sa pagbasa sa halip na hiwalay na screen para sa CSV format.
5. Suriin at gawin ang asset. Nagsisimula sa bersyon `1`ang bagong asset; gumagawa ng bagong bersyon ang pagwawasto.
   Itala ang uri, ID, at bersyon nito. Bumalik sa job wizard,
   i- **Refresh** ang listahan ng datos at tahasang piliin muli ang asset:
   maaaring manatili ang naunang napili kahit mag-refresh lang. Huwag patungan ang mga file
   na sumusuporta sa naunang bersyon. Iniiwasan ng natatanging pangalan ang pagkalito nito sa MLTable ng aralin 19.
   `heart-failure-baseline-train:1` Tingnan kung may 239 na row ang source file
   at 12 numerikong kolum, naglalaman ng parehong target class at walang `time`, at suriin
   ang mga kolum na binabasa ng Studio bago magsanay.
6. Piliin ang `DEATH_EVENT` bilang target at tiyaking nag-uulat ang Studio ng integer
   type, hindi **Decimal**. Piliin ang **AUCWeighted** bilang pangunahing sukatan
   (Baybay sa SDK: `AUC_weighted`). Piliin ang **k-fold cross validation** at itakda ang
   **Number of cross validations** sa **3**. Maaaring
   i-reset ang field na ito kapag binago ang pagpili ng datos, kaya suriin itong muli bago isumite. Panatilihin ang **Test data** bilang
   **None**; huwag gamitin ang nakareserbang test file sa pagpili ng modelo.
7. Buksan ang **View additional configuration settings**. Alisin ang tsek sa **Explain best
   model** at **Enable ensemble stacking**. I-off ang **Use all supported
   models**, pagkatapos ay piliin ang **LogisticRegression** at **RandomForest** sa ilalim ng
   **Allowed models**. Iwanang blangko ang opsyonal na **Positive class label** para sa
   awtomatikong pagpili. Setting ito ng modelo, hindi field para sa pag-sign in: isara
   ang mga suhestiyon ng password manager at alisin ang anumang na-autofill na detalye ng account.
   I-save ang mga setting na ito. Itala ang katumbas na blocklist kung
   nag-aalok nito ang interface.
8. Palawakin ang **Limits**. Itakda ang **Max trials** sa **3**, **Max concurrent trials**
   sa **1**, **Max nodes** sa **1**, **Experiment timeout (minuto)** sa **20**
   at ang **Iteration timeout (minuto)** sa **15**. Hindi tinatanggap ng nasuring Studio interface
   ang iteration timeout na mas mababa sa 15 minuto; huwag kopyahin sa field na ito ang
   limang-minutong limitasyon sa halimbawa ng SDK. Suriin kung may mga inline validation message
   bago magpatuloy.
9. Pumili ng aprubadong CPU **compute cluster**, para sa minimum **0**, at maximum na **1** node,
   na may **120 segundo** bago ang pag-scale pababa habang walang aktibidad. Huwag gumamit ng palaging tumatakbong
   compute instance o mga default ng serverless na hindi nasuri. Piliin lamang ang aktuwal na SKU
   pagkatapos suriin ang memory, presyo, kapasidad sa rehiyon, at quota.
10. Suriin ang lahat ng setting bago **isumite ang training job**. Kung hindi maipahayag ng kasalukuyang UI
    ang mga limitasyon, huminto bago isumite at gamitin ang tahasang SDK v2
    configuration sa aralin 19 sa halip na tanggapin ang mga default na walang limitasyon.

May stacking switch ang nasuring Studio interface, ngunit walang hiwalay na voting
switch. Pinagsasama ng parehong paraan ang mga sinanay na modelo; hindi
patunay na naka-disable ang voting ang pag-disable lamang sa stacking. Maaaring magdagdag ng trabaho ang voting-ensemble job pagkatapos ng mga
trial sa paghahanap. Tahasang idi-disable ng SDK profile sa aralin 19 ang parehong paraan at
gagamit ng limang-minutong timeout para sa mga trial. Piliin ang profile na pasok sa aprubadong
badyet mo sa halip na ituring na magkapareho ang dalawang configuration.

Subaybayan ang job at gastos. Kapag umabot sa 30 minutong wall-clock limit, kanselahin sa Studio ang hindi pa tapos na
pagpapatakbo, tiyaking nakansela ito, at saka maglinis. Hindi mahigpit na limitasyon sa paggastos ang mga timeout ng paghahanap: maaaring magdagdag ng oras
at gastos ang provisioning, explanations, at iba pang operasyon. Maaaring makatwiran na matapos ang maliit na badyet nang walang matagumpay na modelo.
nang walang matagumpay na modelo.

## 3. Suriin ang resulta, hindi lang ang leaderboard

Kapag naging **Completed**, ang parent, buksan ang **Models + child jobs** at suriin ang
mga sukatan ng napiling **trial**. Itala ang mga ID ng parent at child job, bersyon ng training
data, nalutas na bersyon ng environment, sukatan, at paraan ng pagpapatunay.
Suriin ang confusion matrix at recall para sa bawat class gayundin ang AUC.

Ang ibig sabihin ng “pinakamahusay” ay pinakamahusay sa mga sinubukang trial ayon sa sukatan—hindi pinakamahusay na posible,
walang kinikilingan, o klinikal na balido. Inilalarawan ng mga paliwanag sa feature ang
gawi ng na-fit na modelo, hindi ang mga sanhi at bunga. Opsyonal na
job ang paggawa ng mga paliwanag at dapat itong isama sa hiwalay na badyet.

Sa napiling child, buksan ang **Outputs + logs**, at hanapin ang folder ng MLflow model
na naglalaman ng `MLmodel`, lagda nito, `conda.yaml`, `python_env.yaml`,
`requirements.txt` at naka-save na modelo. Basahin din ang runtime metadata, pati
ang mga pangalan ng feature; hiwalay ang training runtime sa lokal mong Python
environment.

Sa toolbar ng child, buksan ang **More commands → Register model**. Piliin ang pinangalanang
output na naglalaman ng folder na iyon, tiyakin ang **MLflow** na uri, at maglagay ng pangalan at bersyon ng modelo. Suriin bago
magparehistro. **Register**. Sundin ang link ng tagumpay at tiyakin ang
uri at bersyon ng modelo, pati ang link na **Created by job** na tumutukoy sa napiling child.
Kung nawawala ang mga artifact, siyasatin ang job sa halip na pumili ng
random pickle. Ihambing sa
[opisyal na gabay sa pagpaparehistro](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Opsyonal na pag-deploy sa HTTPS at paglilinis

Maaari mong tapusin ang aralin sa pagsasanay nang hindi nag-iiwan ng tumatakbong serbisyo sa web.
Opsyonal ang pag-deploy at may hiwalay itong quota/mga pahintulot/at pagsusuri sa badyet.
Maaaring maningil ang mga pinamamahalaang online instance kahit walang dumarating na kahilingan.

Para subukan ang inference, gamitin ang **Endpoints → Real-time endpoints → Create** at piliin ang
nakarehistrong modelo ng MLflow. Piliin ang **More options** sa halip na agad
isumite ang panel ng mabilisang pag-deploy: tatlong instance ang nakatakda bilang default.
Sa **Endpoint**, pumili ng natatanging pangalan, **Managed** compute at **Microsoft Entra
batay sa token na (Azure AD)** pagpapatotoo (`aad_token`). Tiyaking may pahintulot sa pagmamarka ang naka-sign in na
pagkakakilanlan. Suriin ang mga setting ng pag-deploy at compute,
kabilang ang eksaktong isang aprubadong serving instance, bago magsumite.

Makakagawa ang no-code deployment ng MLflow ng scoring environment mula sa modelo.
Suriin ang mga dependency nito at ang mga aprubadong pinagmumulan ng package ng iyong organisasyon bago
pahintulutan ang pagbuo. Sa halip, nagbibigay ang Aralin 19 ng environment na inayos ng Microsoft
na may tahasang scoring adapter at bini-verify ang mga na-download na artifact ng
modelo.

May hakbang na **Code + environment** ang advanced wizard, na may **Customize environment
at scoring script** na switch. Para sa tahasang paraang iyon, piliin ang
[scoring adapter ng aralin 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) at ang eksaktong piniling bersyon ng environment na naitala para sa modelo. Huwag palitan ito ng
pinakabagong bersyon sa picker. Sa sinuring interface, nakalista ang
ngunit `ai-ml-automl:65` walang lumabas na resulta nang salain ayon sa naresolbang bersyon ng modelo. Nananatiling available ang
pagsala para sa naresolbang bersyon ng modelo `41` pahina ng registry na may bersyon at sanggunian ng SDK. Kapag hindi available sa wizard ang kinakailangang
pahina ng registry na may bersyon at sanggunian ng SDK. Kapag hindi available sa wizard ang kinakailangang
bersyon o mga setting ng pagpapatotoo, huminto bago
**Deploy** at gamitin nang may pag-apruba ang tahasang configuration ng SDK sa aralin 19; huwag
i-disable ang pagpapatotoo o bumuo ng kapalit na environment na hindi nasuri.

Itala kung ginawa ang deployment sa pamamagitan ng Studio o SDK. Pagkatapos, suriin ang
aktuwal na serving environment at ang signature ng modelo batay sa kahilingang may 11 feature. Hintaying maging
Succeeded **ang deployment.**; hindi ipinakita ng sinuring interface ang
hindi ipinakita ng sinuring interface ang **Test** habang ginagawa pa ang deployment. Buksan ang **Test**,
piliin nang tahasan ang nilalayong deployment, at i-paste ang inihandang `request.json`.
Ipinapakita ng mas maikling halimbawang ito ang parehong estruktura gamit ang isang row:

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

Sintetiko ang nasa itaas na row at ipinapakita lamang nito ang anyo. Huwag kailanman isama ang target
o ang tagal ng follow-up sa kahilingan. Ang `input_data` envelope na ito ay tumutugma sa no-code serving ng MLflow
at sa adapter ng aralin 19; maaaring mangailangan ng ibang format ang iba pang custom na script. Tiyakin na
nagsisimula sa
ang URI ng endpoint ay **HTTPS**, panatilihing naka-on ang pag-verify ng TLS, at huwag kailanman
mag-paste ng mga kredensyal sa naka-save na notebook.

Piliin ang **Test** at suriin ang aktuwal na tugon. Kung mag-ulat ang panel ng
**Network Error**, huwag ituring na prediksyon ang mensaheng iyon o baguhin ang
pagpapatotoo, TLS o mga proteksyon ng browser para lang mawala ito. Itala nang hiwalay ang
pagpalya ng browser sa anumang awtorisadong pagsusuri sa SDK sa/HTTPS. Sa panahon ng
validation, nagtagumpay sa pamamagitan ng naka-authenticate na HTTPS ang kahilingang may isang row mula sa nakalaang test set,
ngunit ipinakita ng Studio ang
**Failed to test model: Network Error**.

Asahan ang isang label ng klase sa bawat row, hindi isang garantisadong `[true, false]` pagkakasunod-sunod. Ang sero
ay nangangahulugang pinili ng na-fit na modelo ang klaseng “walang naitalang pagkamatay sa panahon ng follow-up”;
hindi nito pinatutunayang ligtas ang isang tao o hindi siya inaatake sa puso. Gamitin nang isang beses ang
aktuwal na mga label na hindi isinama sa pagsasanay upang iulat ang accuracy, recall at baseline ng pinakamaraming-klaseng modelo. I-dokumento ang kawalang-katiyakan sa halip na mag-tune batay sa pinal na test set.
I-dokumento ang kawalang-katiyakan sa halip na mag-tune batay sa pinal na test set.

Pagkatapos subukan—o pagkatapos mabigo ang deployment—burahin **ang endpoint at mga deployment ng pagsasanay na ito lamang.**
Kanselahin ang mga trabahong hindi pa tapos, burahin ang nakalaang training cluster, at ihinto
at/burahin ang anumang hiwalay na ginawang compute instance. Tiyaking wala na ang mga pangalang iyon at walang node na tumatakbo. Itala ang katibayan ng paglilinis. Maaaring patuloy na masingil ang na-upload na
data, asset ng modelo, storage, image ng registry at log;
hindi pagbura ng mga byte ang pag-archive ng mga asset. Kailangan ng hiwalay na kumpirmasyon bago burahin ang buong resource group
at tiyaking pag-aari ng pagsasanay na ito ang lahat ng resource.
nangangailangan ng hiwalay na kumpirmasyon na pag-aari ng pagsasanay na ito ang lahat ng resource.
Maaaring patuloy na magreserba ng pangalan ng workspace na inalis ang soft-delete retention ng Azure ML; gumamit ng
bagong pangalan para sa bagong pansamantalang pagsasanay sa halip na bawiin o permanenteng burahin ang
workspace na hindi mo pa natiyak kung sino ang may-ari.

## Pagsasama-sama

Ipinapahayag ng Studio at SDK v2 ang parehong mga desisyon sa ML, kahit magkaiba ang kanilang wizard para sa asset ng data. Panatilihing magkakasama ang orihinal na hash ng data, inihandang manifest ng paghahati, eksaktong
mga ID ng asset, bersyon, trabaho, environment, ID ng modelo, pagsusuri at paglilinis.
mga ID ng asset/bersyon, trabaho,/environment,/ID ng modelo, pagsusuri at paglilinis.

Noong 11 Disyembre 2026, in-upload ng walkthrough sa buong browser ang inihandang training
data, gumawa ng naiwastong bersyon ng asset na may integer na target at nagsumite ng isang trabahong may takdang limitasyon sa
Studio. Natapos ito sa loob ng humigit-kumulang 12 minuto. May dalawang trial ng
RandomForest at isang nanalong VotingEnsemble sa leaderboard, na may cross-validation na
weighted AUC na **0.7644**. Sinuri ang mga sukatan ng nanalo, mga file ng MLflow at metadata ng runtime
bago ito nirehistro sa pamamagitan ng Studio.

Pinagsama-sama sa raw confusion matrix ang tatlong validation fold. Mga totoong
label ang mga row at mga hinulaang label ang mga column:

| Totoong klase | Hinulaang 0 | Hinulaang 1 |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

Para sa klase 1, ang **recall** ay bahagdan ng aktuwal na positibong natukoy:
`38 / (39 + 38)`, o **49.35%**. Isa itong kapaki-pakinabang na babala laban sa paghatol sa
modelo batay lamang sa AUC. Inilalarawan ng mga bilang na ito ang mga row ng cross-validation sa training,
hindi ang 60-row na test set na hindi isinama sa pagsasanay. Maaari ring
magkaiba ang mga ratio mula sa pinagsama-samang bilang at ang mga average ng Studio para sa bawat fold.

Hiwalay na sinuri ang wizard ng endpoint: available ang pagpapatotoo ng Entra at custom
scoring script, ngunit hindi nakalista ang eksaktong piniling runtime.
Inilunsad ng aprubadong alternatibong SDK ang modelong nakarehistro sa Studio gamit ang adapter ng kurso
at eksaktong runtime. Ibinalik ng paggamit sa SDK at ng naka-authenticate na HTTPS ang
parehong 60 prediksyon para sa holdout. Tinanggihan ang mga kahilingang kulang sa column at may integer na sobrang laki
gamit ang HTTP 424 at status 400 ng modelo, at hindi itinuring na mga prediksyon.

Sa hindi ginalaw na holdout na iyon, ang accuracy ay **71.67%**, kumpara sa **68.33%**
baseline ng pinakamaraming-klase. Ang recall para sa klase ng pagkamatay ay **26.32%** (5 sa 19 na kaso);
at ang recall para sa klaseng walang pagkamatay ay **92.68%** (38 sa 41). Magkaibang row at
sukatan ang mga ito kumpara sa mga resulta ng cross-validation sa itaas. Mga label lang ng klase ang
nakolekta, kaya walang kinalkulang AUC para sa holdout.

Sinuri ang native na tab na Test pagkatapos ng deployment. Ipinakita ng kahilingang sinimulan ng user ang
Failed to test model: Network Error **kaya nananatiling**, hindi napatutunayan ang inference sa browser sa kabila ng matagumpay na pagsusuri sa serbisyo. Hindi ito pahayag na deployment na UI lamang o matagumpay ang UI mula simula hanggang katapusan. Tingnan ang aralin 19 para sa magkakaibang resulta ng
hindi napatutunayan ang inference sa browser sa kabila ng matagumpay na pagsusuri sa serbisyo. Hindi ito pahayag na deployment na UI lamang o matagumpay ang UI mula simula hanggang katapusan. Tingnan ang aralin 19 para sa magkakaibang resulta ng
modelong sinanay sa SDK. Kailangan mo pa ring tiyakin ang sarili mong quota, pahintulot, pagiging tugma ng environment, deployment, gastos at paglilinis; hindi garantiya o klinikal na pagpapatunay ang
pagsasanay sa SDK ng modelo. Kailangan mo pa ring tiyakin ang sarili mong quota, pahintulot, pagiging tugma ng environment, deployment, gastos at paglilinis; hindi garantiya o klinikal na pagpapatunay ang
naunang pagsusuri.
naunang pagsusuri.

## Oras para Magsanay

Kumpletuhin ang [takdang-aralin](assignment.md). Kung hindi available ang access sa cloud, magsumite ng
kontrata ng data at may anotasyong plano ng configuration kung saan tahasang minarkahang naka-block ang mga live na hakbang; huwag gumawa-gawa ng mga screenshot o sukatan.
kontrata ng data at may anotasyong plano ng configuration kung saan tahasang minarkahang naka-block ang mga live na hakbang; huwag gumawa-gawa ng mga screenshot o sukatan.

Para sa karagdagang kaalaman sa classical ML, tingnan ang
[kurikulum ng Microsoft na ML for Beginners tungkol sa classification](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Dagdag ito sa mga konsepto ng pagsusuri nang hindi binabago ang platform ng araling ito.

Para sa hiwalay na opsyonal na paksa, tuklasin ang
[Generative AI for Beginners ng Microsoft](https://github.com/microsoft/generative-ai-for-beginners).
Hindi pinapalitan ng mga aralin nito tungkol sa mga aplikasyon ng generative AI ang eksperimento sa classical Azure ML Studio na ito
o nagdaragdag ng mga kinakailangan sa takdang-aralin.

## Walkthrough ng Solusyon

Ihambing ang iyong configuration sa talahanayan at sa mga setting ng trabahong may takdang limitasyon sa
[aralin 19](../19-Azure/README.md). Kasama sa sanggunian nito ang mga lokal na pagsusuri ng kahilingan
at opsyonal na kontroladong workflow sa Azure. Hindi awtomatikong nangangahulugan ng pagkakamali ang ibang nanalong algorithm o
prediksyon.

Sa halip, tiyaking tama ang mga feature/ng target, hindi isinama sa pagsasanay ang test set,
may hangganan ang mga sukatan, naitala ang pinagmulan at napatunayan ang paglilinis. Dapat tapat na idokumento ang kawalan ng quota
o ang hindi matagumpay na pagtakbo ng pagsasanay.

## Pagsusuri ng Kaalaman

1. Bakit dapat hindi isama sa prediksyon ng baseline ang isang sukat na kinuha sa follow-up?
2. Bakit hindi pinatutunayan ng mataas na AUC sa validation ang klinikal na pakinabang?

## Buod ng Kabanata

Iniugnay mo ang mga desisyon tungkol sa dataset sa workflow ng AutoML ng Studio at natutunan mong
ibukod ang isang maliit na eksperimentong pang-edukasyon sa isang sistemang operasyonal. Sa
susunod na aralin, ipapahayag mo ang mga desisyong iyon gamit ang sinusuportahang SDK v2.

[Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Pagrepaso at Sariling Pag-aaral

Mga sangguniang sinuri noong 11 Disyembre 2026:

- [I-configure ang AutoML](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Mga pinamamahalaang MLflow endpoint at format ng input](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [Mag-authenticate sa mga online endpoint](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [Dataset ng UCI at pagkilala sa pinagmulan](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Mga makasaysayang ilustrasyon ang mas lumang screenshot ng repositoryo, hindi patunay
ng kasalukuyang gawi ng UI. Hindi ipinahihiwatig na ihihinto na ang Azure Container Instances;
pinipili na ngayon ng kursong ito ang mga pinamamahalaang endpoint na gumagamit ng pagpapatotoo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->