# Kazi ya Usindikaji wa Data kwa Python

Katika kazi hii, tutakuomba uendeleze msimbo ambao tumeanza kuandika katika changamoto zetu. Kazi hii ina sehemu mbili:

## Uundaji wa Muundo wa Kuenea kwa COVID-19

 - [ ] Chora uwiano wa ukuaji wa visa vilivyoripotiwa kwa kipindi cha siku nne katika nchi 5–6, kwa tarehe zinazolingana; uweke wazi kuwa ni kiashirio tu, si makadirio ya Rₜ yaliyothibitishwa
 - [ ] Angalia jinsi idadi ya vifo na waliopona inavyohusiana na idadi ya visa vya maambukizi.
 - [ ] Linganisha mikondo ya visa iliyosogezwa/na vifo, na jadili ucheleweshaji na hitilafu za uripoti. Eleza kwa nini mikondo ya jumla haiwezi kubainisha muda wa ugonjwa wa mtu mmoja mmoja.
 - [ ] Kokotoa uwiano wa kimaelezo wa vifo vilivyoripotiwa/kwa visa vilivyoripotiwa, ukishughulikia wazi thamani sifuri/na data zinazokosekana. Eleza kwa nini uwiano huo si kiwango cha vifo miongoni mwa walioambukizwa, na jinsi utambuzi usiokamilika wa visa na ufuatiliaji unavyouathiri.

## Uchambuzi wa Makala za COVID-19

- [ ] Tengeneza matriksi ya kutokea kwa pamoja kwa dawa mbalimbali, na uone ni dawa zipi hutajwa pamoja mara nyingi (yaani, zimetajwa katika muhtasari mmoja). Unaweza kurekebisha msimbo wa kutengeneza matriksi ya kutokea kwa pamoja kwa dawa na utambuzi.
- [ ] Onyesha matriksi hii kwa kutumia ramani-joto.
- [ ] Kama lengo la ziada, onyesha kutokea kwa pamoja kwa dawa kwa kutumia [mchoro wa chord](https://en.wikipedia.org/wiki/Chord_diagram). [Maktaba hii](https://pypi.org/project/chord/) inaweza kukusaidia kuchora mchoro wa chord.
- [ ] Kama lengo lingine la ziada, toa dozi za dawa mbalimbali (kama vile **400mg** katika *tumia 400mg ya klorokwini kila siku*) kwa kutumia misemo ya kawaida, na utengeneze dataframe inayoonyesha dozi mbalimbali za dawa tofauti. **Kumbuka**: kuzingatia thamani za namba zilizo karibu na jina la dawa ndani ya matini.

## Vigezo vya Upimaji

Bora Zaidi | Inaridhisha | Inahitaji Kuboresha
--- | --- | -- |
Hukamilisha kazi zote nne za mfululizo wa wakati na uchanganuzi wa kutokea kwa pamoja kwa dawa/kwa kutumia ramani-joto, huripoti chanzo cha data na vikwazo vyake, na hukagua sifa muhimu zinazopaswa kudumu | Hukamilisha angalau kazi nne za msingi kwa michoro inayoeleweka na kueleza baadhi ya vikwazo | Kazi za msingi zisizofikia nne, au hitimisho la kitabibu/kuhusu sababu na matokeo ambalo halijaungwa mkono na data hizi |

Malengo ya ziada ni ya hiari na hayahitajiki ili kupata alama zote. Tumia muhtasari sanisi chaguomsingi au toleo halisi la CORD-19 lililotambuliwa wazi; usiwahi kuwasilisha matokeo sanisi kana kwamba ni matokeo ya utafiti wa tiba.

## Ukaguzi wa Marejeo

Kwa/kutokea kwa pamoja kwa dawa, tengeneza matriksi ya jozi zenye uwepo au kutokuwepo kwa dawa `present = df[medications].gt(0).to_numpy(dtype=int)` na ukokotoe `present.T @ present`. Matokeo ni 11 × 11, yana ulinganifu, si hasi, na thamani za ulalo wake ni sawa na idadi ya mihtasari inayotaja kila dawa. Kutajwa mara nyingi katika muhtasari mmoja huhesabiwa mara moja tu.

Kwa COVID-19, jumla ya kila nchi kwa/tarehe lazima iwe sawa na jumla ya safu za mikoa yake. Acha vipindi vya uwiano wa ukuaji vikosekane ikiwa vigawanyo ni sifuri au marekebisho ya uripoti ni hasi. Taja tarehe halisi za picha ya data, na tofautisha hesabu za kihistoria zilizoripotiwa na hali za sasa. Maelezo mazuri ya kutokuwa na uhakika ni muhimu zaidi kuliko mkunjo unaoonekana laini.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->