# Agham ng Datos sa Cloud

![larawan-ng-cloud](../../../translated_images/tl/cloud-picture.f5526de3c6c6387b.webp)

> Larawan ni [Jelleke Vanooteghem](https://unsplash.com/@ilumire) mula sa [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Kapag lumampas na sa kakayahan ng laptop ang datos o mga workload sa pagsasanay, makatutulong ang mga resource sa cloud.
Ipinapakilala ng tatlong araling ito ang cloud, saka tinatalakay ang klasikong tabular
na pag-uuri gamit ang Azure Machine Learning Studio at ang sinusuportahang Python SDK
v2 (`azure-ai-ml`). Itinatala ng makasaysayang dataset tungkol sa pagpalya ng puso ang **pagkamatay habang
sinusubaybayan ang mga pasyenteng may pagpalya ng puso**, hindi ang mga atake sa puso o pagsisimula ng
pagpalya ng puso. Halimbawa ito para sa pag-aaral, hindi isang kasangkapan para sa klinikal na pagpapasya.

Parehong landas ay may iisang iskema ng datos/kontrata at opsyonal na pinamamahalaang deployment sa HTTPS.
Hindi nangangailangan ng Azure account ang lokal na paghahanda at pagsusuri ng mga SDK object. Nangangailangan ng tahasang pag-apruba para sa workspace, mga pahintulot, quota at badyet ang live na pagsasanay
at deployment; hindi pa
ito **na** napatunayan ng mga offline na pagsusuri.

![iskema-ng-proyekto](../../../translated_images/tl/project-schema.420e56d495624541.webp)

## Mga Paksa

1. [Bakit Gagamit ng Cloud para sa Agham ng Datos?](17-Introduction/README.md)
2. [Agham ng Datos sa Cloud: Ang paraang "Mababang-code/Walang-code" ](18-Low-Code/README.md)
3. [Agham ng Datos sa Cloud: Ang paraang "Azure ML SDK" ](19-Azure/README.md)

## Karagdagang pag-aaral (opsyonal)

Ang [Generative AI para sa mga Baguhan](https://github.com/microsoft/generative-ai-for-beginners)
ng Microsoft ay tumatalakay sa pagbuo ng mga application ng generative AI. Hiwalay at opsyonal itong landas ng pag-aaral
—hindi ito kailangan o kapalit ng klasikong tabular ML sa modyul na ito
gamit ang Azure Machine Learning Studio at SDK v2.

## Mga Pasasalamat

Isinulat ang mga araling ito nang may ☁️ at 💕 nina [Maud Levy](https://twitter.com/maudstweets) at [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Ginagamit ng mga halimbawa sa cloud ang dataset na [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
na lisensyado sa ilalim ng [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Tinutukoy sa Aralin 19 ang eksaktong source file at checksum na ginamit ng dalawang aralin tungkol sa cloud. Mayroon ding
salamin sa [Kaggle na ibinahagi ni Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
huwag tahimik na ipalit ang mga byte ng salamin sa nasuring source.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->