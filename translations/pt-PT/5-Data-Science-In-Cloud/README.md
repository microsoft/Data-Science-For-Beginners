# Ciência de Dados na Cloud

![imagem-cloud](../../../translated_images/pt-PT/cloud-picture.f5526de3c6c6387b.webp)

> Fotografia de [Jelleke Vanooteghem](https://unsplash.com/@ilumire) do [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Quando os dados ou as cargas de trabalho de treino ultrapassam a capacidade de um computador portátil, os recursos na cloud podem ajudar.
Estas três lições apresentam a cloud e, em seguida, exploram a classificação tabular clássica
com o Azure Machine Learning Studio e o SDK Python compatível
v2 (`azure-ai-ml`). O conjunto de dados histórico sobre insuficiência cardíaca regista **a morte durante o
período de acompanhamento de doentes com insuficiência cardíaca**, e não ataques cardíacos nem o aparecimento de
insuficiência cardíaca. Este é um exemplo educativo, não uma ferramenta de apoio à decisão clínica.

Ambos os percursos partilham um/contrato de esquema de dados e uma implementação opcional de HTTPS gerida.
A preparação local e as verificações de objetos do SDK não requerem uma conta Azure. O treino e a implementação em direto
requerem aprovação explícita da área de trabalho, das permissões, da quota e do orçamento;
não foram validados pelas verificações offline. **não** foram validados pelas verificações offline.

![esquema-do-projeto](../../../translated_images/pt-PT/project-schema.420e56d495624541.webp)

## Tópicos

1. [Porquê utilizar a cloud para a ciência de dados?](17-Introduction/README.md)
2. [Ciência de Dados na Cloud: a abordagem «low-code/no-code» ](18-Low-Code/README.md)
3. [Ciência de Dados na Cloud: a abordagem do «Azure ML SDK» ](19-Azure/README.md)

## Aprendizagem adicional opcional

da Microsoft [IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners)
explora a criação de aplicações de IA generativa. É um percurso de aprendizagem separado e opcional,
não sendo um pré-requisito nem um substituto da aprendizagem automática tabular clássica deste módulo
com o Azure Machine Learning Studio e o SDK v2.

## Créditos

Estas lições foram escritas com ☁️ e 💕 por [Maud Levy](https://twitter.com/maudstweets) e [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Os exemplos na cloud utilizam o [conjunto de dados UCI Heart failure clinical records](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
licenciado ao abrigo da [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
A lição 19 identifica o ficheiro de origem exato e a soma de verificação utilizados por ambas as lições sobre a cloud.
O conjunto de dados também tem um [espelho no Kaggle partilhado por Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
não substitua silenciosamente os bytes de um espelho pelos da fonte verificada.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->