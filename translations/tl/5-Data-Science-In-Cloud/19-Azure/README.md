# Data Science sa Cloud: Azure Machine Learning SDK v2

## Panimula

Sa aralin 18, ginamit mo ang Azure Machine Learning Studio upang ilarawan ang isang
eksperimento sa pagsasanay. Dito, inilalarawan mo sa Python ang kaparehong klasikong gawain ng pag-uuri ng tabular na datos.
Ang platform ay **Azure Machine Learning**, hindi ibang serbisyo ng AI
.

Magsimula nang lokal: maaari mong patunayan ang datos at buuin ang mga SDK object nang hindi nagsa-sign
in o gumagastos. Hiwalay at tahasang pinapahintulutan ang pagsasanay at opsyonal na pag-deploy.
Pinahihintulutan **ng mga offline na pagsusuri na mapatunayang gumagana ang cloud job o endpoint
..**

[Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Mga Layunin sa Pagkatuto

Iuugnay mo ang mga yugto ng pagkuha, pagsusuri at pagpapanatili sa lifecycle sa
mga naka-bersyong Azure ML asset. Ang isang bersyon ay pinangalanang snapshot na nagbibigay-daan
upang matukoy kung aling mga input ang nagbunga ng resulta.

Sa pagtatapos, maihahanda mo ang paghahating nakaiiwas sa data leakage, mailalarawan ang isang limitadong AutoML
job/ng datos/na environment/at lineage ng modelo, at maipaliliwanag kung paano subukan at
alisin ang opsyonal na authenticated managed endpoint.

## Batayang Konsepto

Ang target `DEATH_EVENT` ay nangangahulugang **pagkamatay habang sinusubaybayan ang mga pasyenteng may
heart failure**. Hindi ito nangangahulugan ng atake sa puso o pagsisimula ng heart failure. Ang
maliit at makasaysayang dataset na ito ay para sa edukasyon, hindi para sa diagnosis, triage o paggamot.
Nililimitahan ng magkakaibang haba ng follow-up at piling populasyon ang kakayahang mailapat sa iba.

Hindi namin isinasama ang `time` (tagal ng follow-up) sa mga predictor dahil hindi ito alam sa
iminungkahing panimulang oras ng prediksyon. Hindi nagiging validated na klinikal na modelo ang pagsasanay na ito
dahil lamang inalis ito. Tingnan ang [aralin 18](../18-Low-Code/README.md) para sa
mga kahulugan ng feature, pagtukoy sa pinagmulan at katugmang mga setting sa Studio.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Ihanda ang iyong lokal na environment

Gamitin ang Python environment ng kurso para sa mga notebook. I-install ang karagdagang
[cloud profile](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) sa isang nakahiwalay na environment, hindi sa
environment na nagpapatakbo ng production application. Natutugunan ng Python 3.10–3.13 ang mga kinakailangang ito
para sa client package; ibang environment ang remotely managed na AutoML training environment.
.

Ang mga stable na pampublikong release na sinuri noong **11 Disyembre 2026** ay
`azure-ai-ml==1.35.2` at `azure-identity==1.27.1`. Ang “SDK v2” ay ang henerasyon ng API;
ang `1.x` bersyon ng package **ay hindi** nangangahulugang SDK v1. Hindi ginagamit ang hindi na ginagamit na
`azureml.core`/`azureml-sdk` path. Huwag kopyahin ang mga halimbawa nito `AutoMLConfig`,
`AciWebservice` o `Model.deploy` papunta sa notebook na ito.

Mula sa `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Binubuo at sine-serialize ng mga pagsubok na ito ang mga aktuwal na SDK entity habang hinaharangan ang networking.
Tinatanggihan din ng mga ito ang maling anyo ng mga input sa scoring. Hindi nag-a-authenticate, nagsusumite ng
mga job, o nagpapatunay ng mga pahintulot sa serbisyo ang mga ito.

### Kunin at ihanda ang datos

I-download ang [UCI Heart Failure Clinical Records ZIP](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
at i-extract ito `heart_failure_clinical_records_dataset.csv` sa `artifacts/source`.
Bilang alternatibo, kunin ang kaparehong mga byte mula sa [Kaggle mirror ng kurso](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Huwag mag-upload ng personal na datos ng pasyente. Sinuri ang mga source byte batay sa SHA-256 na ito:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Sinusuri ng [script sa paghahanda](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) ang checksum na ito, ang 13 source
column, mga numerong may hangganan, 299 row at bilang ng target (203 zero, 96 one).
Dapat siyasatin ang naiibang download, hindi ito tahimik na tanggapin bilang bersyon 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Gumagawa ito ng 239 training row at 60 held-out row, ng `MLTable` file sa tabi ng bawat CSV,
`request.json` at `data-manifest.json`. Inilalarawan ng MLTable kung paano magbasa ng talahanayan.
Tahasan nitong kino-convert ang bawat file `DEATH_EVENT` sa integer: hindi nagtatakda ng mga uri ng column ang CSV text, at
tinatanggihan ng Studio ang mga infer na decimal na target para sa
classification. Hindi binabago ng tagubiling ito sa pagbasa ang mga value sa CSV.
Ina-upload lamang ng SDK ang folder kapag tahasan mong inirehistro ang datos.

Gumagamit ang paghahati ng seed 42 sa bawat target class, na may 19 positibong test case.
Huwag isama ang test set na iyon sa pagpili ng modelo. May 11 baseline predictor at target ang mga inihandang CSV; wala sa dalawa ang naglalaman ng
. `time`.

### Buksan ang mga notebook

Patakbuhin ang [ginabayang notebook](notebook.ipynb) mula sa direktoryo ng araling ito. Nagsisimula ito
sa synthetic na input para lamang subukan ang format ng kahilingan, hindi para gayahin ang klinikal na
ebidensiya. Patakbuhin ang [reference notebook](solution/notebook.ipynb) mula sa `solution`;
tahasang hinahanap nito ang parent helper at mga artifact.

Naka-disable bilang default ang lahat ng cloud switch sa reference `False`. Panatilihing naka-disable ang mga ito hanggang matugunan ang
sumusunod na pamantayan. Huwag gamitin ang “Run all” matapos paganahin ang mga cloud operation.

## 2. Pahintulutan ang maliit na training run

Gumamit ng dati nang Azure ML workspace na tahasang inaprubahan. Bago mag-sign in, magkasundo tungkol sa subscription,
resource group, rehiyon, mga pahintulot na inaprubahan ng administrator, CPU quota at
badyet. Hindi gumagawa ng workspace o nagtatalaga ng mga role ang notebook.
Hilingin sa administrator ang mga kinakailangang operasyon lamang sa workspace data/job,
compute at (kung kailangan) endpoint, hindi ang Owner access sa buong subscription.

Pagkatapos ng pahintulot, mag-authenticate gamit ang Azure CLI sa iyong makina at piliin ang
inaprubahang subscription. Ginagamit ng reference ang `AzureCliCredential` upang
isagawa ang sinadyang pag-sign-in na iyon sa halip na subukan ang ibang kredensyal. Itakda ang
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` at
`AZUREML_TRAINING_SKU` sa iyong lokal na shell. Mga configuration ang mga identifier na ito,
hindi mga lihim; huwag maglagay ng token o kredensyal sa notebook.

Pinipili ang SKU matapos suriin ang availability sa rehiyon, memory,
presyo at quota. Halimbawa ang laki ng CPU gaya ng `Standard_DS3_v2` , hindi ito
pangako ng kapasidad o nakapirming presyo.

| Setting | Default ng kurso | Dahilan |
| --- | --- | --- |
| Mga training node | Minimum 0, maximum 1 | Paliitin ang idle na training compute. |
| Pag-scale down kapag idle | 120 segundo | Iwasan ang node na laging naka-on bilang minimum. |
| Kasabay na trial | 1 | Limitahan ang sabay-sabay na pagsasanay. |
| Timeout ng AutoML / timeout ng trial | 20 / 5 minuto | Limitahan ang paghahanap; hindi garantisado ang kapaki-pakinabang na modelo. |
| Mga trial / validation fold | 3 / 3 | Maliit na paghahanap na may cross-validation sa training data lamang. |
| Ensemble / mga explainability job | Paunang naka-disable | Iwasan ang karagdagang trabahong lampas sa pangunahing timeout. |
| Notebook compute instance | Hindi kailangan | Mag-orchestrate nang lokal sa halip na umupa ng isa pang VM. |
| Online deployment | Naka-off | Maaaring maningil ang naka-provision na inference kahit idle. |

Hindi limitasyon sa halaga ang mga timeout: maaaring/pahabain ng queue, provisioning, storage at paglilinis ang lumipas na oras. Kinakansela rin ng reference ang hindi pa natatapos na training
job matapos ang 30 minutong lokal na monitoring window. Subaybayan ang Cost Management at ang
job sa Studio; hindi
kinakansela ng pagdiskonekta sa notebook ang malayuang gawain. **ang** .

## 3. Buuin, siyasatin at subaybayan ang lineage ng job

Bumubuo ang helper ng job nang hindi nagpapadala ng anuman sa Azure. Magsimula sa maliit na object:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

Inirerehistro ng reference ang inihandang folder bilang tahasang binersyong MLTable,
pagkatapos ay ipinapasa sa function na ito ang ibinalik na asset ID. Gumagamit ito ng classification,
`AUC_weighted` at three-fold cross-validation. Sinusukat ng AUC ang pagraranggo sa iba't ibang
threshold; hindi ito naka-calibrate na indibidwal na posibilidad o klinikal na pag-apruba.
Siyasatin din ang recall ayon sa class, confusion matrix at mga limitasyon ng populasyon.

Pagkatapos ng **Completed** na parent job, gamitin ang **Models + child jobs** ng Studio upang siyasatin
ang napiling trial. Itala ang eksaktong pangalan ng child job nito at isang may hangganang pangunahing metric
sa pagitan ng 0 at 1. Huwag pumili batay sa pagtingin sa mga resulta ng held-out test. Sadyang hinihiling ng
reference na suriin mo ang child na iyon sa halip na magpakilala ng
pangalawang lokal na AutoML/MLflow runtime.

Sa **Outputs + logs**, tiyaking nasa `outputs/mlflow-model` folder ang
`MLmodel`, ang model signature at ang `conda.yaml`. Inirerehistro ng notebook
ang folder na iyon, hindi isang ipinagpalagay na pickle, gamit ang tahasang pangalan at bersyon ng modelo.
Pagkatapos, dina-download nito ang nakarehistrong modelo sa pamamagitan ng model asset API at sinusuri
ang feature signature, lokasyon ng dependency file at mga hash ng file nang hindi
nagse-unpickle ng modelo. Iniiwasan din nito ang `jobs.download()`, na panloob na tumatawag sa
hindi suportadong pagkuha ng child job para sa ilang AutoML run.
Sinusuri nito kung nakalistang completed child sa ilalim ng parent ang napiling job.
May ilang AutoML child na nakalista sa SDK ngunit hindi makuha gamit ang
`jobs.get(child_name)`. Ginagamit ng reference ang listahan, hindi ang hindi suportadong
pagkuha. Kung wala sa listahan ang environment, kopyahin mula sa Studio ang nalutas at binersyong
reference ng **Environment** ng napiling job papunta sa `REVIEWED_ENVIRONMENT_ID`.
. Huwag palitan ito ng ipinagpalagay na bersyon o `latest` label.

Hinahanap ng reference ang eksaktong bersyon ng environment na iyon sa registry nito o sa
kasalukuyang workspace; hindi sapat ang maayos ang pormat ngunit wala namang umiiral na ID.
Itinatala nito ang nalutas na environment ID at pinagmulan nito kasama ng datos,
parent job, child job at mga model ID sa `lineage.json`. Panatilihin ang depinisyon ng environment
at ang nabuong training code at model dependency file kasama ng ebidensiya ng iyong run.
Hindi sinasabing awtomatikong hininuha ito mula sa SDK ang environment reference na sinuri nang manu-mano.
.

Tumatanggi ang reference na patungan ang dati nang `lineage.json`. Bago magsimula
ng panibagong run, tapusin at tiyakin ang paglilinis, saka panatilihin ang resibo sa ilalim ng run
ID nito sa direktoryo ng ebidensiya. Huwag kailanman mag-alis ng hindi pa tapos na resibo para lamang malampasan
ang pagsusuring ito; dito mo mahahanap ang mga resource matapos mabigo ang notebook session.

Pinipili ng AutoML ang managed training environment nito; hindi pinipirmi ng lokal na naka-pin na SDK
ang malayuang runtime na iyon. Huwag itong palitan ng inimbentong “latest” na image.
Para sa mahigpit na reproducibility ng retraining, suriin ang na-export na training code at
nalutas na environment bago bumuo ng hiwalay na command job.

## 4. Opsyonal na managed HTTPS inference at paglilinis

Ipinapares ng reference ang nakarehistrong MLflow `python_function` modelo sa isang
[tahasang scoring adapter](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) at nalutas na training
environment. Para sa halimbawang AutoML na ito, gamitin ang katugmang Microsoft-curated
environment at tiyaking sinusuportahan nito ang na-export na modelo at inference
server. Huwag mag-imbento ng image tag o mag-install ng package sa hindi pa nasusuring
container build.

Ito ang dokumentadong custom-scoring na ruta, hindi ang awtomatikong pagbuo ng environment na walang code.
Minsan lang nilo-load ng adapter ang napatunayang modelo, kinukuha ang mga pangalan ng feature
mula sa model signature, pinapatunayan ang mga kahilingan at ibinabalik ang mga numerong label ng class.
Hindi ito nag-i-install ng package. Hindi patunay ang pagbibigay lamang ng training environment
na magsisimula ang awtomatikong nabuong inference container.

Suriin ang [reservation ng quota ng managed endpoint](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
hindi lamang ang bilang ng core ng iisang VM. Para sa mga SKU na napapailalim sa 20% na reserba ng instance,
kailangan ng quota para sa dalawang instance matapos i-round up ang isa. Kaya ang isang DS3_v2
DS3_v2 ay nangangailangan ng walong available na core ng pamilya sa validation, hindi anim. Pumili ng
inaprubahang SKU na tumutugon sa pangangailangan sa memory habang tumatakbo at sa aktuwal na quota;
huwag lampasan ang pagsusuring ito o ipagpalagay na laging gagana ang mas maliit na instance.

Muling sinusuri ng helper ang mga hash ng na-download na artifact bago mag-deploy. Suriin ang
model signature bago ipadala ang inihandang `input_data` JSON. Iba ang nabuong
envelope ng scoring script `Inputs` at isa itong **naiibang** kontrata.

Kapag hiwalay nang naaprubahan ang serving quota/at badyet, itakda ang `AZUREML_SERVING_SKU` at
paganahin ang deployment. Gumagamit ang managed endpoint ng Microsoft Entra authentication
(`aad_token`), iisang instance at HTTPS. Kailangan din ng invoking identity ang
naaangkop na pahintulot sa endpoint scoring. Huwag i-disable ang TLS verification o
mag-print ng bearer token. Tinitiyak ng notebook na HTTPS ang scoring URI, tinatawag ang
partikular na deployment at sinusuri ang isang resultang 0/o 1 sa bawat input. Hindi ito nangangako ng
mga partikular na label. Dapat mabigo sa validation ang mga kahilingang may nawawalang column; maaaring
direktang ibalik ng Azure ang HTTP 400/o 422, o HTTP 424 na may model-error header na tumutukoy sa
400/422. Hindi matagumpay na mga pagsubok sa maling input ang mga authentication failure.
Kapag nabigo ang deployment, sinusubukan ng helper na lokal na mag-save ng mga diagnostic log
bago maglinis. Panatilihing pribado ang mga ito. Kailangan ng runtime
diagnosis ang pagkabigo sa container startup, hindi mas mahinang authentication o palagay na quota ang sanhi.

Gamitin nang isang beses ang mga label na held-out para mag-ulat ng accuracy at recall ayon sa class,
kasama ang baseline ng majority class at maliit na laki ng test. Kapag paulit-ulit na
nag-tune batay sa test set na ito, magiging isa na naman itong validation set. Nagdudulot ng dagdag na trabaho ang opsyonal na paliwanag ng modelo
at ipinapaliwanag nito ang fitted na modelo, hindi ang sanhi.

Patakbuhin ang tahasang kinumpirmang paglilinis ng reference kahit matapos ang mga pagkabigo. Tanging ang
endpoint at training cluster na may natatanging pangalan at ownership tag ng run na ito ang tatanggalin nito.
Tinatanggal din ng pagbura ng endpoint ang mga deployment nito. Tiyakin ang pagbura at siyasatin sa Studio kung may tumatakbong job, node at anumang hiwalay na ginawang compute
instance. Maaaring manatili ang model
at/data asset, na-upload na blob, registry image at log
at magdulot ng singil. Hindi pagbura sa nakaimbak na mga byte ang pag-archive ng asset.
Burahin lamang ang buong resource group sa pamamagitan ng hiwalay na inaprubahang proseso ng paglilinis para sa
dedikadong resource—hindi sa notebook na ito.

Ang Azure ML [soft deletion ng workspace](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
ay maaaring magpanatili ng metadata at magreserba ng pangalan ng binurang workspace sa loob ng 14 na araw. Ang pag-alis
ng resource group ay hindi nangangahulugang magagamit kaagad muli ang pangalan. Para sa hiwalay na
pinahintulutang disposable na workspace, suriin ang permanenteng pagbura **bago** alisin
ang resource group nito; huwag kailanman i-purge ang dati nang/shared na workspace para malampasan ang salungatan sa
pangalan.

## Pagsasama-sama ng Lahat

Mayroon ka na ngayong dalawang magkaibang uri ng ebidensya: mga pagsusuri sa lokal na schema/API at,
pagkatapos lamang ng awtorisadong pagpapatakbo, mga resulta mula sa live na serbisyo. Itala ang mga ito nang magkahiwalay.
Panatilihing magkakasama ang source hash, mga hash ng hinating dataset, eksaktong mga asset/environment/job ID,
metric, model signature, anyo ng response at resibo ng paglilinis.

Noong 11 Disyembre 2026, nakumpleto sa magkakahiwalay na pagsusuri sa classic Azure ML ang pagpaparehistro ng data,
ang tatlong AutoML trial na may takdang limitasyon, pagpaparehistro ng modelo at pag-verify sa limang
na-download na file ng modelo. Na-deploy ang tahasang scoring adapter sa isang DS2_v2
instance gamit ang natukoy na environment na pinili ng Microsoft at nagbalik ng 60
numerikong prediction sa pamamagitan ng isang authenticated HTTPS endpoint.

Ang accuracy sa nakatabing test set ay **70%**, kumpara sa **68.3%** baseline ng majority class na
Ang recall para sa death class ay **36.8%**; lamang; ang recall para sa non-death class ay
**85.4%**. Ang training cross-validation AUC na **0.7738** ay ibang metric
na nakabatay sa ibang mga row. Ang mga resultang ito mula sa maliit na cohort ay hindi klinikal na validation.

Inilantad ng unang pagsusuri ng maling request ang isang pagkabigo sa pag-parse ng error ng SDK dahil
nagbalik ang adapter ng error string sa halip na object na may code at
message. Pagkatapos itama iyon, na-verify sa isang limitadong live na follow-up ang parehong
pagtawag gamit ang SDK at direktang authenticated HTTPS. Parehong nagbalik ng parehong 60 prediction
para sa wastong input. Ang mga request na may nawawalang column at sobrang laking integer ay parehong nagbalik ng
HTTP 424 na may model status na 400 at isang structured na `InvalidRequest` error. Dito,
ipinapakita ng 424 na tinanggihan ng modelo ang input; ang mga ito ay inaasahang pagsusuri ng pagtanggi,
hindi matagumpay na mga prediction o pagkabigo sa authentication.

Muling ginamit sa follow-up ang na-verify na modelo at ang eksaktong prebuilt na environment nang walang
muling pagsasanay, at tumugma ang scoring-source hash nito sa inilathalang adapter. Inalis ang
endpoint at ang nakatalagang workspace, at hiwalay na na-verify na wala na ang resource group.
Ang mga naunang pagkabigo sa pagsisimula ng container at serving quota
ay nananatiling tunay na mga pagkabigo sa nakaraan, hindi inaasahang negative test.

Sa isang hiwalay na walkthrough na ganap na isinagawa sa browser, nilikha pagkatapos ang may bersyong training
asset, nakumpleto ang isang job na may takdang limitasyon na isinumite sa Studio at sinuri ang mga metric nito,
confusion matrix, limang MLflow file at runtime metadata. Ang nanalong
VotingEnsemble nito ay nirehistro sa pamamagitan ng Studio. Ang cross-validation AUC nito ay
**0.7644**; huwag ipagkamali ang run na iyon sa modelong sinanay gamit ang SDK na sinuri sa itaas.
Tingnan ang [walkthrough ng aralin 18](../18-Low-Code/README.md#putting-it-together)
para sa configuration at interpretasyon sa UI.

Ipinakita ng advanced endpoint wizard ang Entra authentication at custom scoring,
ngunit hindi nakalista sa selector ng curated environment nito ang natukoy na bersyon ng modelo.
Nanatiling naa-access ang registry page ng may bersyong environment. Isang aprubadong alternatibo gamit ang SDK
ang nag-deploy ng eksaktong environment na iyon at ng hindi binagong adapter kasama ang
modelong nakarehistro sa Studio. Ang pagtawag gamit ang SDK at authenticated HTTPS ay muling nagbalik ng
60 magkatugmang prediction, at ang parehong kaso ng maling input ay nagbalik ng HTTP 424 na may
model status na 400 at `InvalidRequest`.

Para sa modelong ito na sinanay sa Studio, ang accuracy sa nakatabing test set ay **71.67%** kumpara sa
parehong baseline na **68.33%** . Ang recall para sa death class ay **26.32%** at ang recall para sa non-death class
ay **92.68%**. Ang mas mataas na accuracy ay hindi nangangahulugang mas mahusay ang pagkilala sa
death class. Ang mga resultang ito ay para sa hiwalay na VotingEnsemble run,
hindi sa naunang RandomForest na sinanay gamit ang SDK. Walang AUC para sa nakatabing test set na nakalkula mula sa
mga nakalap na class label.

Lumitaw ang native na **Test** tab ng Studio nang makumpleto ang deployment. Ang
one-row request na sinimulan ng user ay nagpakita ng **Failed to test model: Network Error**,
bagama't nagtagumpay ang parehong request na iyon sa pamamagitan ng authenticated HTTPS. Samakatuwid, hindi na-verify ang
inference sa browser; hindi binubura ng tagumpay ng serbisyo ang pagkabigo sa UI.
Huwag basta lumipat ng runtime, i-disable ang authentication o pahinain ang
mga proteksyon ng browser. Panatilihin ang mga resibo ng paglilinis na nakatukoy ang saklaw para sa bawat run; hindi pa
na-verify ang pinal na singil sa cloud.

## Oras ng Pagsasanay

Kumpletuhin ang [takdang-aralin](assignment.md). Kung wala kang access sa Azure, isumite ang mga lokal na
pagsusuri at isang nasuring detalye ng job, at tahasang markahan na hindi maisagawa ang mga live na hakbang.
Kapaki-pakinabang na ebidensya iyon, hindi pahayag na may na-deploy nang modelo.

Ihambing ang iyong paliwanag tungkol sa classification at evaluation sa
[mga aralin sa classification ng ML for Beginners ng Microsoft](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Ang karagdagang materyal na ito tungkol sa classical ML ay hindi kapalit ng Azure ML platform.

Kung gusto mo sa hinaharap na bumuo ng mga generative-AI application, ang
[Generative AI for Beginners ng Microsoft](https://github.com/microsoft/generative-ai-for-beginners)
ay isang opsyonal at hiwalay na landas ng pag-aaral. Ang mga modelo at workflow ng application nito ay
hindi kapalit ng classical na eksperimento sa Azure ML SDK v2 sa araling ito.

## Walkthrough ng Solusyon

Ang [reference notebook](solution/notebook.ipynb) ay naghihiwalay sa paghahanda, training,
pagpili/pagpaparehistro, deployment at paglilinis. Basahin ang paliwanag sa cell
bago paganahin ang bawat yugto. Ibinabahagi ang helper sa guided notebook, kaya
hindi maaaring magkaiba nang hiwalay ang kanilang payload schema at mga ligtas na setting ng job.

Ang inaasahang lokal na resulta ay 239/60 row para sa training/test, walang target/follow-up na column
sa mga request, at pumapasang offline test. Ang mga nanalo, metric at prediction
label sa live na pagpapatakbo ay nakadepende sa run; dapat iulat ang mga pagkabigo at hindi available na quota.

## Pagsusuri ng Kaalaman

1. Bakit nababawasan ng pagbubukod sa `time` ang leakage sa oras ng prediction nang hindi pinatutunayan ang klinikal na validity?
2. Aling mga gastos ang maaaring manatili matapos maging idle ang training cluster na may zero minimum?

## Buod ng Kabanata

Iniugnay mo ang isang data contract sa isang AutoML workflow na may takdang limitasyon at bersyon, at natutuhan mo
kung saan nagtatapos ang lokal na ebidensya. Susunod, sa aralin 20, susuriin kung paano kuwestiyunin ang ebidensya
sa mga aplikasyon sa totoong mundo.

[Pagsusulit pagkatapos ng lektura](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Mga sanggunian at pagsusuri ng bersyon

Sinuri noong 11 Disyembre 2026:

- [Kasaysayan ng mga release ng Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) at [kasaysayan ng mga release ng Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): mga kasalukuyang stable na nakapirming bersyon ng client sa itaas; ang mga hindi pa inilalabas na entry ay hindi dapat i-install.
- [Mga release ng PyYAML](https://github.com/yaml/pyyaml/releases): binabasa ng parser na may nakapirming bersyon ang na-export na metadata ng modelo gamit ang `safe_load`; ang profile ay hindi isang buong transitive lockfile.
- [I-configure ang AutoML gamit ang SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, classification at mga limitasyon.
- [Opisyal na halimbawa ng tabular AutoML](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): mga child job at nabuong artifact; iba ang dataset nito sa atin.
- [Gabay sa MLflow managed endpoint](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): mga nakarehistrong modelo, no-code at tahasang custom scoring, at `input_data`.
- [Endpoint authentication](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) at [mga pahintulot sa workspace](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Abiso tungkol sa suporta sa SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): natapos ang suporta noong 30 Hunyo 2026; hindi nito sinasabing huminto sa pagtakbo ang bawat umiiral na v1 job.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->