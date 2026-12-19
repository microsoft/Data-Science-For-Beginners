# Isang nauulit na eksperimento sa Azure ML SDK v2

## Mga tagubilin

Gamitin ang data tungkol sa heart failure mula sa aralin, o magmungkahi ng isa pang lisensyadong tabular
dataset para sa klasipikasyon na may tahasang target at oras ng prediksiyon. Huwag gumamit ng
pribadong rekord ng pasyente. Maghanda ng diksyunaryo ng data, at tukuyin ang pinagmulan/lisensya/checksum,
pagsasanay/at paghahati sa test set, pati ang paliwanag kung bakit hindi isinama ang data leakage.

Patakbuhin ang mga lokal na pagsusuri sa schema/at payload, at bumuo ng AutoML job sa SDK v2 na may
tahasang mga bersyon ng data, sukatan ng validation, at limitadong mga setting ng/oras ng compute.
Ipaliwanag kung paano mo ihahambing ito sa isang simpleng baseline. Huwag isama ang panghuling test set
sa pagpili ng modelo.

Kung may aprubadong workspace, mga pahintulot, quota, at badyet lamang, patakbuhin ang pagsasanay at
irehistro ang napiling modelo. Itala ang mga hash ng pinagmulan/at paghahati, bersyon ng data, mga ID ng parent
at child job, nalutas na bersyon ng kapaligiran, sukatan, at bersyon ng modelo.
Nangangailangan ng hiwalay na pag-apruba sa badyet ang opsyonal na pinamamahalaang HTTPS deployment, at dapat may valid na
kahilingan/mga pagsusuri sa tugon at ebidensiya ng limitadong paglilinis. Ipaliwanag ang mga limitasyon ng modelo;
huwag itong tawaging sistemang klinikal na prediksiyon o sabihing garantisado ang mga label.

Kung wala kang access, isumite ang lokal na ebidensiya at markahan ang bawat live na hakbang bilang **hindi maisagawa**.
Maaaring matugunan ng tapat na offline na pagsusumite ang pamantayan sa pagkatuto; hindi ito
pag-apruba sa cloud. Ihambing ang iyong gawa sa [sanggunian](solution/notebook.ipynb).

## Rubrik

| Pamantayan | Napakahusay | Katamtaman | Nangangailangan ng Pagpapahusay |
| --- | --- | --- | --- |
| Disenyo ng/pagsusuri ng data | Binabanggit ang lisensya at checksum; ipinapaliwanag ang mga feature, oras ng prediksiyon, paghahati, sukatan, at baseline. | Tinutukoy ang target at paghahati, kalakip ang ilang limitasyon. | Naglalaman ng target/o impormasyong mula sa hinaharap, o walang pinagmulan. |
| Pagiging/nauulit ng SDK | Gumagamit ng SDK v2, mga tahasang bersyon, at pumapasang offline na pagsusuri sa schema/at API; itinatala ang live na lineage o malinaw na minamarkahang hindi naisagawang mga hakbang. | Bumubuo ng wastong job at itinatala ang karamihan sa mga input. | Gumagamit ng mga hindi na ginagamit na API o nagsasabing pumasa ang mga hakbang na hindi naman naisagawa. |
| Pagpapakahulugan | Ipinapaliwanag ang kawalang-katiyakan, hindi pantay na dami ng mga klase, at paggamit ng holdout nang walang garantisadong resulta. | Iniuulat ang mga resulta kasama ng isang limitasyon. | Itinuturing na patunay ng klinikal na bisa o sanhi ang mga sukatan ng ranking. |
| Mga operasyon sa/gastos | Gumagamit ng zero-min na pagsasanay, limitadong paghahanap, opsyonal na serving, at resibo ng limitadong paglilinis (o tahasang plano para sa paglilinis na hindi naisagawa). | Inilalarawan ang compute at paglilinis ngunit hindi isinasaalang-alang ang natitirang gastos. | Hindi isinasaalang-alang ang mga bayad na resource o nagmumungkahi ng malawakang pagbura. |

## Opsyonal na karagdagang pag-aaral

Ang [Generative AI for Beginners ng Microsoft](https://github.com/microsoft/generative-ai-for-beginners)
ay nag-aalok ng hiwalay na landas para sa pagbuo ng application. Bilang hindi mamarkahang pagsasanay sa pagbasa,
ihambing ang mga tanong nito tungkol sa pagsusuri sa mga sukatan ng gawaing ito sa klasipikasyon at sa
nakalaang test set. Huwag palitan ang daloy ng trabaho sa Azure ML SDK v2 o mag-deploy ng
karagdagang resource para sa paghahambing na ito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->