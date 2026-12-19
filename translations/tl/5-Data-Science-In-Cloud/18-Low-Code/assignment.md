# Planuhin at suriin ang isang low-code na eksperimento sa pag-uuri

## Mga tagubilin

Gamitin ang dataset ng aralin o magmungkahi ng lisensyado at hindi pribadong tabular na dataset.
Ilarawan ang target, oras ng prediksyon, pinagmulan/lisensya, mga uri ng column at mga panganib ng leakage
. Ihanda ang magkakahiwalay na training at final-test na data at bigyang-katwiran ang isang
sukatan sa pagsusuri at simpleng baseline.

I-configure (o, kung walang access, idokumento) ang isang limitadong Azure ML Studio AutoML job:
may bersyon na data, zero-minimum/one-maximum na training node, isang sabayang trial at
tahasang limitasyon sa oras at/mga trial. Nangangailangan ng aprubadong workspace, mga role, quota at budget ang live na execution. Itala lamang ang aktuwal na data
quota at budget. Itala lamang ang aktuwal na data/modelo/kapaligiran/at mga ID at sukatan ng job
kung pinatakbo mo ito; kung hindi, markahan ang mga hakbang na iyon bilang **naka-block**.

Opsyonal ang pinamamahalaang HTTPS deployment at hiwalay ang badyet nito. Kung isinagawa,
suriin ang hugis ng authenticated request/response at paghawak sa malformed input, suriin
ang final holdout nang walang muling pag-tune, at tiyakin ang naka-scope na paglilinis. Ipaliwanag kung bakit hindi
klinikal na tool ang modelo. Huwag sabihing garantisado ang isang partikular na algorithm o label
.

## Rubrik

| Pamantayan | Napakahusay | Katamtaman | Nangangailangan ng pagpapahusay |
| --- | --- | --- | --- |
| Kontrata ng data | Binabanggit ang lisensya/at pinagmulan, sinusuri ang schema at mga bersyon, ipinapaliwanag ang oras ng prediksyon at hindi isinamang leakage. | Tinutukoy ang target at sinusuri ang karamihan sa mga column. | Walang pinagmulan o may kasamang/leakage ng target mula sa hinaharap. |
| Eksperimento | Mga reproducible at limitadong setting, may makatwirang validation/holdout at baseline; nagtatala ng live na ebidensya o tahasang mga blocker. | Inilalarawan ang mga pangunahing setting ngunit may ilang limitasyon o ebidensyang hindi naisama. | Gumagamit ng mga default na walang kontrol o nag-iimbento ng matagumpay na execution. |
| Interpretasyon | Ipinapaliwanag ang sukatan, kawalan ng balanse, kawalang-katiyakan at mga paliwanag na hindi nagpapahiwatig ng sanhi. | Iniuulat ang mga resulta kasama ang isang limitasyon. | Itinuturing na patunay ng kaligtasan sa totoong mundo ang nagwagi sa leaderboard. |
| Mga operasyon | Awtorisado ang opsyonal na serving; naitala ang naka-scope na paglilinis at mga natitirang gastos, o tapat na pinlanong gawin ngunit hindi isinagawa. | May kasamang paglilinis ngunit may ilang resource na hindi napansin. | Hindi isinasaalang-alang ang mga resource na patuloy na tumatakbo o nagmumungkahi ng malawakang pagbura. |

## Opsyonal na karagdagang pag-aaral

Basahin ang [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
upang ihambing ang pagbuo ng content sa paghula sa target ng isang tabular na classification.
Hindi mamarkahan dito ang hiwalay na paksang ito at hindi ito nangangailangan ng karagdagang deployment;
panatilihing nakatuon ang takdang-araling ito sa klasikong Azure ML Studio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->