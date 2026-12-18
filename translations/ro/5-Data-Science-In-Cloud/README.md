# Știința datelor în cloud

![imagine-cu-nori](../../../translated_images/ro/cloud-picture.f5526de3c6c6387b.webp)

> Fotografie de [Jelleke Vanooteghem](https://unsplash.com/@ilumire) de la [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Când datele sau sarcinile de antrenare depășesc capacitatea unui laptop, resursele cloud pot fi de ajutor.
Aceste trei lecții prezintă cloudul, apoi explorează
clasificarea tabulară clasică cu Azure Machine Learning Studio și SDK-ul Python acceptat
v2 (`azure-ai-ml`). Setul de date istoric despre insuficiența cardiacă înregistrează **decesele în timpul
perioadei de urmărire în rândul pacienților cu insuficiență cardiacă**, nu atacuri de cord sau apariția
insuficienței cardiace. Acesta este un exemplu educațional, nu un instrument de decizie clinică.

Ambele abordări au în comun o/schemă contractuală a datelor și implementare HTTPS gestionată opțională.
Pregătirea locală și verificările obiectelor SDK nu necesită un cont Azure. Antrenarea în timp real
și implementarea necesită aprobarea explicită a spațiului de lucru, a permisiunilor, a cotei și a bugetului; acestea nu au
nu au **fost** validate prin verificările offline.

![project-schema](../../../translated_images/ro/project-schema.420e56d495624541.webp)

## Subiecte

1. [De ce să folosim cloudul pentru știința datelor?](17-Introduction/README.md)
2. [Știința datelor în cloud: abordarea „low-code/fără cod” ](18-Low-Code/README.md)
3. [Știința datelor în cloud: abordarea „Azure ML SDK” ](19-Azure/README.md)

## Învățare suplimentară opțională

Resursa Microsoft intitulată [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
explorează construirea de aplicații de IA generativă. Este o cale de învățare separată și opțională
— nu este o condiție prealabilă și nici un înlocuitor pentru ML-ul tabular clasic din acest modul
cu Azure Machine Learning Studio și SDK v2.

## Mulțumiri

Aceste lecții au fost scrise cu ☁️ și 💕 de către [Maud Levy](https://twitter.com/maudstweets) și [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Exemplele cloud utilizează [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
sub licența [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lecția 19 identifică fișierul sursă exact și suma de control utilizate de ambele lecții despre cloud.
Setul de date are și o [copie oglindă pe Kaggle distribuită de Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
nu înlocuiți în tăcere octeții sursei verificate cu cei ai unei copii oglindă.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->