# Jaribio la Azure ML SDK v2 linaloweza kurudiwa

## Maelekezo

Tumia data ya somo kuhusu kushindwa kwa moyo, au pendekeza seti nyingine ya data ya jedwali yenye leseni ya
uainishaji iliyo na lengo na muda wa utabiri uliofafanuliwa wazi. Usitumie
rekodi za wagonjwa za kibinafsi. Andaa kamusi ya data, chanzo/leseni/checksum,
mafunzo/mgawanyo wa majaribio na sababu ya kuondoa uvujaji wa data.

Tekeleza majaribio ya ndani ya schema/na payload na uunde kazi ya AutoML ya SDK v2 yenye
matoleo ya data yaliyoainishwa wazi, kipimo cha uthibitishaji na mipangilio yenye kikomo ya muda wa/rasilimali za ukokotoaji.
Eleza jinsi unavyoweza kulinganisha na msingi rahisi. Weka seti ya mwisho ya majaribio
nje ya uteuzi wa modeli.

Endesha mafunzo na usajili wa modeli iliyochaguliwa tu baada ya kuidhinishwa kwa workspace, ruhusa, kiasi na bajeti.
Rekodi chanzo/hashi za mgawanyo, toleo la data, kitambulisho cha kazi kuu
na kitambulisho cha kazi tegemezi, toleo lililotatuliwa la mazingira, kipimo na toleo la modeli.
Utekelezaji wa hiari wa HTTPS inayosimamiwa unahitaji idhini tofauti ya bajeti, ukaguzi halali wa
ombi/na jibu na ushahidi wa usafishaji wenye wigo maalum. Eleza mapungufu ya modeli;
usidai kuwa ni mfumo wa utabiri wa kliniki au kwamba lebo zimehakikishwa.

Bila ufikiaji, wasilisha ushahidi wa ndani na uweke alama kwa kila hatua ya moja kwa moja kuwa **imezuiwa**.
Uwasilishaji wa uaminifu wa nje ya mtandao unaweza kutimiza rubriki ya ujifunzaji; si
idhini ya wingu. Linganisha kazi yako na [rejeleo](solution/notebook.ipynb).

## Rubriki

| Kigezo | Bora kabisa | Inatosha | Inahitaji kuboreshwa |
| --- | --- | --- | --- |
| Data/muundo wa tathmini | Inataja leseni na checksum; inahalalisha vipengele, muda wa utabiri, mgawanyo, kipimo na msingi. | Inafafanua lengo na mgawanyo pamoja na baadhi ya mapungufu. | Huvujisha lengo/taarifa za siku zijazo au haina asili ya data. |
| SDK/urudufu | Hutumia SDK v2, matoleo yaliyoainishwa wazi na ukaguzi wa schema wa nje ya mtandao unaofaulu/na wa API; hurekodi mfuatano wa asili wa moja kwa moja au hatua zilizozuiwa waziwazi. | Hutengeneza kazi halali na kurekodi pembejeo nyingi. | Hutumia API zilizopitwa na wakati au kudai hatua ambazo hazikutekelezwa zimefaulu. |
| Tafsiri | Hueleza kutokuwa na uhakika, kutokuwiana kwa madarasa na matumizi ya holdout bila kudai matokeo ya uhakika. | Huripoti matokeo pamoja na kizuizi. | Huchukulia vipimo vya upangaji kama uhalali wa kliniki au ushahidi wa sababu. |
| Gharama/shughuli | Hutumia mafunzo ya zero-min, utafutaji wenye kikomo, huduma ya hiari na risiti ya usafishaji wenye wigo maalum (au mpango wazi wa usafishaji ambao haujatekelezwa). | Hueleza rasilimali za ukokotoaji na usafishaji lakini hukosa gharama zilizobaki. | Huacha rasilimali za kulipia bila kuzihesabu au kupendekeza ufutaji mpana. |

## Kujifunza zaidi kwa hiari

Ya Microsoft [AI Zalishi kwa Wanaoanza](https://github.com/microsoft/generative-ai-for-beginners)
inatoa njia tofauti ya kujenga programu. Kama zoezi la usomaji lisilopewa alama,
linganisha maswali yake ya tathmini na vipimo vya kazi hii ya uainishaji na
seti ya majaribio iliyotengwa. Usibadilishe mtiririko wa kazi wa Azure ML SDK v2 wala kusambaza
rasilimali za ziada kwa ulinganisho huu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->