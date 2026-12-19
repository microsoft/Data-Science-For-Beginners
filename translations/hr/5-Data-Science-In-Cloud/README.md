# Znanost o podacima u oblaku

![slika oblaka](../../../translated_images/hr/cloud-picture.f5526de3c6c6387b.webp)

> Fotografija: [Jelleke Vanooteghem](https://unsplash.com/@ilumire) na [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Kad podaci ili radna opterećenja treniranja prerastu mogućnosti prijenosnog računala, resursi u oblaku mogu pomoći.
Ove tri lekcije predstavljaju oblak, a zatim istražuju klasičnu tabličnu
klasifikaciju uz Azure Machine Learning Studio i podržani Python SDK
v2 (`azure-ai-ml`). Povijesni skup podataka o zatajenju srca bilježi **smrt tijekom
praćenja među pacijentima sa zatajenjem srca**, a ne srčane udare ili pojavu
zatajenja srca. Ovo je edukativni primjer, a ne alat za donošenje kliničkih odluka.

Oba pristupa dijele ugovor o shemi/podacima i neobaveznu upravljanu implementaciju putem HTTPS-a.
Lokalna priprema i provjere objekata SDK-a ne zahtijevaju Azure račun. Treniranje uživo
i implementacija zahtijevaju izričito odobrenje radnog prostora, dozvola, kvote i proračuna; oni
nisu **provjereni** offline provjerama.

![shema-projekta](../../../translated_images/hr/project-schema.420e56d495624541.webp)

## Teme

1. [Zašto koristiti oblak za znanost o podacima?](17-Introduction/README.md)
2. [Znanost o podacima u oblaku: način „s malo koda/bez koda” ](18-Low-Code/README.md)
3. [Znanost o podacima u oblaku: način „Azure ML SDK” ](19-Azure/README.md)

## Dodatno učenje (neobavezno)

Microsoftov [Generativni AI za početnike](https://github.com/microsoft/generative-ai-for-beginners)
bavi se izradom aplikacija generativne umjetne inteligencije. To je zaseban, neobavezan obrazovni
put — nije preduvjet ni zamjena za klasično tablično strojno učenje u ovom modulu
uz Azure Machine Learning Studio i SDK v2.

## Zahvale

Ove su lekcije napisane uz ☁️ i 💕, a napisale su ih [Maud Levy](https://twitter.com/maudstweets) i [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Primjeri u oblaku koriste skup podataka [UCI Heart failure clinical records](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
licenciran pod licencom [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lekcija 19 navodi točnu izvornu datoteku i kontrolni zbroj koje koriste obje lekcije o oblaku. Skup podataka ima i
zrcalnu kopiju na [Kaggleu koju je podijelio Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
nemojte neprimjetno zamijeniti bajtove zrcalne kopije za provjereni izvor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->