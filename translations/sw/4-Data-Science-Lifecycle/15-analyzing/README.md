# Mzunguko wa Maisha ya Sayansi ya Data: Uchambuzi

|![ Mchoro wa ufafanuzi wa [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/sw/15-Analyzing.b501f3dbdc958f6f.webp)|
|:---:|
| Mzunguko wa Maisha ya Sayansi ya Data: Uchambuzi - _Mchoro wa ufafanuzi wa [@nitya](https://twitter.com/nitya)_ |

## [Jaribio la Kabla ya Somo](https://ff-quizzes.netlify.app/en/ds/quiz/28)

## Malengo ya kujifunza na mahitaji ya awali

Tumia mazingira ya Python ya kozi na uanzishe daftari la somo hili katika saraka ya
. Kwa kutumia maarifa ya somo la 7 na somo la 14, utatoa muhtasari wa data, kuchukua sampuli na
kuuliza maswali kuhusu data; kutambua kutolingana; na kueleza kwa nini ruwaza zenyewe hazithibitishi
sababu au uwakilishi wa data.

Uchambuzi katika mzunguko wa maisha ya data huchunguza kama data inayopatikana inaweza kusaidia kujibu swali. Huenda ukabaini kwamba ushahidi zaidi au wa aina nyingine unahitajika. Hatua hii pia inaweza kutathmini kama modeli inashughulikia tatizo lililokusudiwa. Somo hili linazingatia Uchambuzi wa Data za Uchunguzi (EDA): mbinu za kugundua vipengele, uhusiano na vikwazo kabla ya kuunda modeli.

 Tutatumia mkusanyiko wa data wa mfano kutoka [Kaggle](https://www.kaggle.com/balaka18/email-spam-classification-dataset-csv/version/1) kuonyesha jinsi ya kutumia mbinu hii kwa Python na maktaba ya Pandas. Mkusanyiko huu wa data una idadi ya baadhi ya maneno ya kawaida yanayopatikana katika barua pepe; vyanzo vya barua pepe hizi havijulikani. Tumia [daftari](notebook.ipynb) lililo katika saraka hii kufuatana na somo.

## Uchambuzi wa Data za Uchunguzi

Katika awamu ya ukusanyaji wa mzunguko wa maisha, data hupatikana pamoja na matatizo na maswali yanayohusika. Lakini tutajuaje kama data inaweza kusaidia kufikia matokeo yanayotarajiwa? 
Kumbuka kwamba mwanasayansi wa data anaweza kuuliza maswali yafuatayo anapokusanya data:

-   Je, nina data ya kutosha kutatua tatizo hili?
-   Je, ubora wa data unakubalika kwa tatizo hili?
-   Nikigundua taarifa za ziada kupitia data hii, je, tunapaswa kufikiria kubadilisha au kufafanua upya malengo?
Uchambuzi wa Data za Uchunguzi ni mchakato wa kuifahamu data hiyo, na unaweza kutumika kujibu maswali haya na pia kutambua changamoto za kufanya kazi na mkusanyiko wa data. Tuchunguze baadhi ya mbinu zinazotumika kufanikisha hili.

## Uwekaji Wasifu wa Data, Takwimu Fafanuzi na Pandas

Tathmini vipi kama tuna data ya kutosha kutatua tatizo hili? Uwekaji wasifu wa data unaweza kutoa muhtasari na kukusanya taarifa za jumla kuhusu mkusanyiko wetu wa data kwa kutumia mbinu za takwimu fafanuzi. Uwekaji wasifu wa data hutusaidia kuelewa tulicho nacho, na takwimu fafanuzi hutusaidia kuelewa kiasi cha vitu tulivyo navyo. 

Katika masomo yaliyotangulia, tulitumia [`describe()` mbinu](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.describe.html) ya pandas kutoa muhtasari wa safu za nambari. Huripoti idadi ya thamani zisizokosekana, thamani za chini na za juu, wastani, mikengeuko sanifu na kwantili. Muhtasari huu hukusaidia kukagua ukamilifu wa data na thamani zisizo za kawaida, lakini peke yake hauthibitishi kwamba data inatosha au inawakilisha kundi husika.

## Kuchukua Sampuli na Kuuliza Maswali kuhusu Data

Kuchunguza kila kitu katika mkusanyiko mkubwa wa data kunaweza kuchukua muda mwingi. Sampuli ni sehemu ndogo iliyochaguliwa ambayo hutusaidia kukagua data. Sampuli kubwa iliyoundwa vizuri inaweza kupunguza kutokuwa na uhakika kunakosababishwa na nasibu, lakini ukubwa pekee hauwezi kurekebisha upendeleo wa uteuzi. Ili kufanya hitimisho kuhusu kundi zima, ni lazima kuelewa jinsi uchunguzi ulivyochaguliwa. Daftari linatumia `random_state=42` ili ukaguzi wa rekodi kumi uweze kurudiwa; hata hivyo, hili halifanyi chanzo cha msingi cha barua pepe kiwakilishe kundi husika.
Pandas ina [`sample()` kitendaji katika maktaba yake](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.sample.html) ambapo unaweza kuweka hoja ya idadi ya sampuli za nasibu unazotaka kupata na kutumia. 

Kuuliza maswali ya jumla kuhusu data kunaweza kukusaidia kujibu baadhi ya maswali na nadharia za jumla ulizonazo. Tofauti na kuchukua sampuli, maswali huruhusu kudhibiti na kuelekeza uchunguzi kwenye sehemu mahususi za data unazoulizia. 
Mbinu ya [`query()` huchuja](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.query.html) safu **kwa kutumia sharti. Katika daftari,** huchagua barua pepe zilizo na matukio mengi zaidi ya “to” kuliko “the”. Kuchagua safu wima ni operesheni tofauti, kama vile `email_df.query("the < to")` . `email_df[["the", "to"]]`.

## Kuchunguza kwa Kutumia Taswira

Huhitaji kusubiri hadi data isafishwe na kuchanganuliwa kikamilifu ndipo uanze kuunda taswira. Kwa kweli, kuwa na uwakilishi wa kuona unapochunguza kunaweza kusaidia kutambua ruwaza, uhusiano na matatizo katika data. Zaidi ya hayo, taswira ni njia ya kuwasiliana na watu wasioshiriki katika usimamizi wa data, na zinaweza kutoa fursa ya kushiriki na kufafanua maswali ya ziada ambayo hayakushughulikiwa katika awamu ya ukusanyaji. Rejelea [sehemu ya Taswira](../../3-Data-Visualization/README.md) ili kujifunza zaidi kuhusu baadhi ya njia maarufu za kuchunguza data kwa kutumia taswira.

## Kuchunguza ili kutambua kutolingana

Mada zote katika somo hili zinaweza kusaidia kutambua thamani zinazokosekana au zisizolingana, lakini pandas hutoa vitendaji vya kukagua baadhi ya thamani hizi. [isna() au isnull()](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.isna.html) vinaweza kutumika kukagua thamani zinazokosekana. Jambo moja muhimu unapochunguza thamani hizi katika data yako ni kuchunguza kwa nini ziliishia kuwa hivyo hapo awali. Hii inaweza kukusaidia kuamua [hatua za kuchukua ili kuzitatua](../../2-Working-With-Data/08-data-preparation/notebook.ipynb).

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ds/quiz/29)

## Kazi ya kufanya

[Kuchunguza ili kupata majibu](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->