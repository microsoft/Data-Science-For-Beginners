# Kutathmini Data kutoka kwenye Fomu

Mteja amekuwa akijaribu [fomu ndogo](../../../../2-Working-With-Data/08-data-preparation/index.html) ili kukusanya data za msingi kuhusu wateja wao. Wamekuletea matokeo yao ili uthibitishe data waliyokusanya. Unaweza kufungua `index.html` ukurasa kwenye kivinjari ili kuitazama fomu.

Umepewa [seti ya data ya rekodi za csv](../../../../data/form.csv) yenye maingizo kutoka kwenye fomu pamoja na taswira za msingi za data. Mteja amebainisha kuwa baadhi ya taswira zinaonekana si sahihi, lakini hajui jinsi ya kuzirekebisha. Unaweza kuichunguza katika [daftari la zoezi](assignment.ipynb).

## Maelekezo

Tumia mbinu katika somo hili kutoa mapendekezo kuhusu fomu ili ikusanye taarifa sahihi na zinazolingana. 

## Vigezo vya tathmini

Bora kabisa | Inatosheleza | Inahitaji kuboreshwa
--- | --- | -- |
Hubaini hali zisizolingana za/miezi na matatizo ya uthibitishaji wa fomu, hupendekeza marekebisho yanayoweza kufikiwa, huhifadhi thamani ghafi, na hueleza maingizo yanayokosekana na/yenye utata | Hupata angalau matatizo mawili na kupendekeza marekebisho yanayowezekana, lakini hayana ushahidi au hayashughulikii utata | Huchukulia kila tahajia tofauti kama kategoria mpya au hufuta kimyakimya/thamani zilizokisiwa |

## Mbinu ya marejeleo

HTML ni **mfano wenye kasoro kimakusudi**, si fomu ya kutumika katika uzalishaji. Endesha daftari la zoezi kutoka kwenye saraka hii ukitumia mazingira ya Python ya mzizi; hupakia safu 10 na safu wima 3 kutoka `data/form.csv`.

Kagua thamani za kipekee za `state` na `birth_month` thamani kabla ya kusafisha. Linganisha vifupisho vilivyothibitishwa na majina kamili ya majimbo na thamani moja sanifu, sanifisha nafasi nyeupe/na ukubwa wa herufi, na uthibitishe miezi kwa kutumia orodha inayojulikana. Hifadhi safu wima ghafi, tia alama kwa thamani ambazo hazijatatuliwa, na linganisha hesabu za kabla na/baada ya kusafisha; jumla za kategoria pamoja na maingizo yanayokosekana lazima bado zilingane na safu zote kumi. Usibuni jimbo au mwezi wa kuzaliwa wa mtu.

Pendekeza lebo dhahiri za sehemu, miundo iliyo wazi, vidhibiti vinavyofaa vya kuchagua, ufikiaji kwa kibodi, na ujumbe muhimu wa makosa. Uthibitishaji wa kivinjari huboresha mrejesho, lakini katika programu halisi lazima urudiwe kwenye seva. Kusanya tu taarifa zinazohitajika kwa madhumuni yaliyotajwa. Wasilisha ramani yako, chati zilizorekebishwa, na mapendekezo matatu ya fomu yenye sababu; usiwasilishe data halisi za wateja.

## Marejeleo ya changamoto ya daftari kuu

Kwa TODO tofauti ya mwisho katika `notebook.ipynb`, safu ya 13 inapaswa kuhifadhi `customer_id=13` na `purchase_amount=150.00`, sanifisha jina kuwa `Diana Prince`, weka ramani ya `U.S.A.` kuwa `USA`, na uweke umri wa 250 kuwa haupo hadi ufafanuzi upatikane. Iongeze kwa kutumia `pd.concat` na tia alama kwa ukaguzi mechi zote mbili za majina yaliyosanifishwa; usitupe ununuzi mpya wala kudhani kuwa rekodi hizo mbili zinamtambulisha mtu mmoja. Jibu kamili hueleza kila mabadiliko na huhifadhi vitambulisho vyote 13.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->