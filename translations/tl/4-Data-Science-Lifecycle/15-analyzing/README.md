# Siklo ng Data Science: Pagsusuri

|![ Sketchnote ni [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/tl/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Siklo ng Data Science: Pagsusuri - _Sketchnote ni [@nitya](https://twitter.com/nitya)_ |

## [Pagsusulit Bago ang Lektyur](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Mga layunin sa pagkatuto at mga paunang kailangan

Gamitin ang Python environment ng kurso at simulan ang notebook sa lesson na ito
na direktoryo. Batay sa mga lesson 7 at 14, ibuod, kumuha ng mga sample, at
magtanong sa data; tukuyin ang mga hindi pagkakatugma; at ipaliwanag kung bakit hindi kusang nagpapatunay ng sanhi o pagiging kinatawan ang mga pattern.
nang mag-isa.

Sinusuri ng pagsusuri sa siklo ng data kung masusuportahan ng makukuhang data ang sagot sa isang tanong. Maaaring ipakita nito na kailangan ng higit pa o ibang ebidensiya. Maaari ring suriin sa hakbang na ito kung tinutugunan ng isang modelo ang nilalayong problema. Nakatuon ang lesson na ito sa Exploratory Data Analysis (EDA): mga teknik para tumuklas ng mga katangian, ugnayan, at limitasyon bago magmodelo.

 Gagamit tayo ng halimbawang dataset mula sa [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) para ipakita kung paano ito magagamit sa Python at sa library na Pandas. Naglalaman ang dataset na ito ng bilang ng ilang karaniwang salitang matatagpuan sa mga email; hindi kilala ang mga pinagmulan ng mga email na ito. Gamitin ang [notebook](notebook.ipynb) sa direktoryong ito para makasabay.

## Exploratory Data Analysis

Sa yugto ng pagkuha sa siklo, kinukuha ang data at tinutukoy ang mga problemang haharapin at mga tanong na sasagutin; pero paano natin malalaman kung makatutulong ang data para makamit ang ninanais na resulta? 
Tandaan na maaaring itanong ng isang data scientist ang mga sumusunod kapag kinukuha ang data:

-   Sapat ba ang data ko para malutas ang problemang ito?
-   Katanggap-tanggap ba ang kalidad ng data para sa problemang ito?
-   Kung makatuklas ako ng karagdagang impormasyon mula sa data na ito, dapat ba nating isaalang-alang ang pagbabago o muling pagtukoy sa mga layunin?
Ang Exploratory Data Analysis ay proseso ng pagkilala sa data, at magagamit ito para sagutin ang mga tanong na ito at tukuyin ang mga hamon sa paggamit ng dataset. Talakayin natin ang ilan sa mga teknik na ginagamit para magawa ito.

## Pag-profile ng Data, Descriptive Statistics, at Pandas

Paano natin susuriin kung sapat ang data natin para malutas ang problemang ito? Maaaring ibuod at tipunin ng pag-profile ng data ang ilang pangkalahatang impormasyon tungkol sa dataset natin sa pamamagitan ng mga teknik ng descriptive statistics. Tinutulungan tayo ng pag-profile ng data na maunawaan kung ano ang mayroon tayo, samantalang tinutulungan tayo ng descriptive statistics na maunawaan kung gaano karami ang mayroon tayo. 

Sa mga nakaraang lesson, ginamit natin ang [`describe()` pamamaraan](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) ng pandas para ibuod ang mga numerikal na column. Iniuulat nito ang bilang ng mga hindi nawawalang value, minimum at maximum na value, mean, standard deviation, at mga quantile. Nakakatulong ang mga buod na ito para siyasatin ang saklaw at mga di-pangkaraniwang value, pero hindi nito kusang pinatutunayan na sapat o kinatawan ang data.

## Pagkuha ng Sample at Pagtatanong sa Data

Maaaring magtagal ang pagsusuri sa lahat ng laman ng isang malaking dataset. Ang sample ay mas maliit na pagpili ng data na tumutulong sa atin na siyasatin ito. Maaaring mabawasan ng mas malaki at mahusay na idinisenyong sample ang kawalang-katiyakan dahil sa pagkakataon, pero hindi naitatama ng laki lamang ang pagkiling sa pagpili. Para makapagpalahat sa isang populasyon, kailangang maunawaan kung paano pinili ang mga obserbasyon. Ginagamit ng notebook ang `random_state=42` para maulit ang pagsisiyasat sa sampung row; hindi nito ginagawang kinatawan ng lahat ang pinagmulan ng mga email.
May function ang Pandas na [`sample()` sa library nito](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) kung saan maaari kang magpasa ng argumento para tukuyin kung ilang random na sample ang gusto mong makuha at gamitin. 

Makakatulong ang pangkalahatang pagtatanong sa data para masagot ang ilan sa mga pangkalahatang tanong at palagay mo. Di-gaya ng pagkuha ng sample, nagbibigay-daan ang mga query na kontrolin at ituon ang pagsusuri sa mga partikular na bahagi ng data na may mga tanong ka tungkol dito. 
Ang [`query()` pamamaraan](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) ay nagsasala ng **mga row** gamit ang isang kundisyon. Sa notebook, `email_df.query("the < to")` pinipili ang mga email na mas maraming beses naglalaman ng “to” kaysa sa “the”. Hiwalay na operasyon ang pagpili ng mga column, gaya ng `email_df[["the", "to"]]`.

## Pagsusuri Gamit ang mga Visualization

Hindi mo kailangang hintaying lubusang malinis at masuri ang data bago gumawa ng mga visualization. Sa katunayan, makakatulong ang biswal na representasyon habang nagsusuri para matukoy ang mga pattern, ugnayan, at problema sa data. Bukod dito, nagbibigay ang mga visualization ng paraan para makipag-ugnayan sa mga taong hindi namamahala sa data, at pagkakataon itong magbahagi at maglinaw ng mga karagdagang tanong na hindi natalakay sa yugto ng pagkuha. Sumangguni sa [seksyon tungkol sa mga Visualization](../../3-Data-Visualization/README.md) para matuto pa tungkol sa ilang popular na paraan ng biswal na pagsusuri.

## Pagsusuri para matukoy ang mga hindi pagkakatugma

Makakatulong ang lahat ng paksa sa lesson na ito para matukoy ang mga nawawala o hindi magkakatugmang value, pero may mga function ang pandas para tingnan ang ilan sa mga ito. [isna() o isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) ay maaaring gamitin para tingnan kung may mga nawawalang value. Mahalagang bahagi ng pagsisiyasat sa mga value na ito sa data mo ang pag-alam kung bakit naging ganoon ang mga ito noong una. Makakatulong ito sa pagpapasya kung anong [mga hakbang ang gagawin para lutasin ang mga ito](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Pagsusulit Pagkatapos ng Lektyur](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Takdang-aralin

[Pagsisiyasat para makahanap ng mga sagot](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->