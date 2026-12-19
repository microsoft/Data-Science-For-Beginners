# La data science nel cloud

![immagine-nuvola](../../../translated_images/it/cloud-picture.f5526de3c6c6387b.webp)

> Foto di [Jelleke Vanooteghem](https://unsplash.com/@ilumire) da [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Quando i dati o i carichi di lavoro di addestramento superano le capacità di un laptop, le risorse cloud possono essere d'aiuto.
Queste tre lezioni introducono il cloud, poi esplorano la classificazione tabellare classica
con Azure Machine Learning Studio e l'SDK Python supportato
v2 (`azure-ai-ml`). Lo storico set di dati sull'insufficienza cardiaca registra **i decessi durante il
follow-up dei pazienti con insufficienza cardiaca**, non gli infarti o l'insorgenza di
insufficienza cardiaca. È un esempio didattico, non uno strumento per prendere decisioni cliniche.

dati/contratto dello schema e distribuzione HTTPS gestita facoltativa.
La preparazione locale e i controlli degli oggetti SDK non richiedono un account Azure. L'addestramento e la distribuzione in tempo reale
richiedono un'area di lavoro esplicitamente approvata, autorizzazioni, quote e budget;
risultano **non** convalidati dai controlli offline.

![schema del progetto](../../../translated_images/it/project-schema.420e56d495624541.webp)

## Argomenti

1. [Perché usare il cloud per la data science?](17-Introduction/README.md)
2. [Data science nel cloud: l'approccio "low-code/no-code" ](18-Low-Code/README.md)
3. [Data science nel cloud: l'approccio "Azure ML SDK" ](19-Azure/README.md)

## Approfondimenti facoltativi

Il corso di Microsoft [IA generativa per principianti](https://github.com/microsoft/generative-ai-for-beginners)
esplora la creazione di applicazioni di IA generativa. È un percorso di apprendimento
separato e facoltativo, non un prerequisito né un'alternativa all'apprendimento automatico
tabellare classico di questo modulo con Azure Machine Learning Studio e SDK v2.

## Riconoscimenti

Queste lezioni sono state scritte con ☁️ e 💕 da [Maud Levy](https://twitter.com/maudstweets) e [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Gli esempi sul cloud usano il [set di dati UCI sui referti clinici di pazienti con insufficienza cardiaca](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
con licenza [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
La lezione 19 indica il file sorgente esatto e il checksum usati da entrambe le lezioni sul cloud. Il set di dati ha anche un
mirror su [Kaggle condiviso da Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
non sostituire senza accorgersene i byte del mirror a quelli della fonte verificata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->