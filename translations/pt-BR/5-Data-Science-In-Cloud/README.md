# Ciência de Dados na Nuvem

![imagem da nuvem](../../../translated_images/pt-BR/cloud-picture.f5526de3c6c6387b.webp)

> Foto de [Jelleke Vanooteghem](https://unsplash.com/@ilumire) do [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Quando os dados ou as cargas de trabalho de treinamento ultrapassam a capacidade de um laptop, os recursos de nuvem podem ajudar.
Estas três lições apresentam a nuvem e, em seguida, exploram a classificação tabular clássica
com o Azure Machine Learning Studio e o SDK do Python compatível
v2 (`azure-ai-ml`). O conjunto de dados histórico sobre insuficiência cardíaca registra **óbitos ocorridos durante o
acompanhamento de pacientes com insuficiência cardíaca**, não ataques cardíacos nem o início da
insuficiência cardíaca. Este é um exemplo educacional, não uma ferramenta para decisões clínicas.

Os dois caminhos compartilham um/contrato de esquema de dados e implantação HTTPS gerenciada opcional.
A preparação local e as verificações de objetos do SDK não exigem uma conta do Azure. O treinamento ao vivo
e a implantação exigem aprovação explícita do workspace, das permissões, da cota e do orçamento; eles
ainda estão **não** validados pelas verificações offline.

![esquema do projeto](../../../translated_images/pt-BR/project-schema.420e56d495624541.webp)

## Tópicos

1. [Por que usar a nuvem para ciência de dados?](17-Introduction/README.md)
2. [Ciência de Dados na Nuvem: a abordagem de "pouco código/sem código" ](18-Low-Code/README.md)
3. [Ciência de Dados na Nuvem: a abordagem do "Azure ML SDK" ](19-Azure/README.md)

## Aprendizado adicional opcional

A série da Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
explora a criação de aplicativos de IA generativa. É um caminho de aprendizado separado e opcional,
não um pré-requisito nem um substituto para o aprendizado de ML tabular clássico deste módulo
com o Azure Machine Learning Studio e o SDK v2.

## Créditos

Estas lições foram escritas com ☁️ e 💕 por [Maud Levy](https://twitter.com/maudstweets) e [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Os exemplos na nuvem usam o [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
licenciado sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
A Lição 19 identifica o arquivo-fonte exato e a soma de verificação usados pelas duas lições na nuvem.
O conjunto de dados também tem um [espelho no Kaggle compartilhado por Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
não substitua silenciosamente os bytes de um espelho pelos da fonte verificada.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->