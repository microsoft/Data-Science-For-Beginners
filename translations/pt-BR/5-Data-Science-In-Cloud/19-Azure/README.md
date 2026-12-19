# Ciência de Dados na Nuvem: Azure Machine Learning SDK v2

## Introdução

Na aula 18, você usou o Azure Machine Learning Studio para descrever um experimento
de treinamento. Aqui, você descreve a mesma tarefa clássica de classificação tabular em
Python. A plataforma continua sendo o **Azure Machine Learning**, e não um serviço de IA
diferente.

Comece localmente: você pode validar dados e construir objetos do SDK sem entrar
na conta nem gastar dinheiro. O treinamento e a implantação opcional são etapas separadas e explicitamente
autorizadas. **As verificações offline não comprovam que um trabalho ou endpoint na nuvem
funcione.**

[Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Objetivos de aprendizagem

Você relacionará as etapas de captura, análise e manutenção do ciclo de vida a
ativos versionados do Azure ML. Uma versão é um instantâneo nomeado que permite
identificar quais entradas produziram um resultado.

Ao final, você poderá preparar uma divisão de dados que evite vazamento, descrever um trabalho AutoML
limitado e rastrear a linhagem de/dados,/trabalho,/ambiente e modelo, além de explicar como testar e
remover um endpoint gerenciado autenticado opcional.

## Fundamentos conceituais

O alvo `DEATH_EVENT` significa **morte durante o acompanhamento entre pacientes com insuficiência
cardíaca**. Isso não significa um ataque cardíaco nem o início da insuficiência cardíaca. Este
pequeno conjunto de dados históricos é para fins educacionais, não para diagnóstico, triagem ou tratamento.
A variação dos períodos de acompanhamento e a população selecionada limitam a generalização.

Omitimos `time` (a duração do acompanhamento) dos preditores porque ela não é conhecida no momento
proposto para a previsão de referência. Removê-la não transforma este exercício
em um modelo clínico validado. Consulte a [aula 18](../18-Low-Code/README.md) para
conhecer os significados das características, a atribuição da fonte e as configurações correspondentes do Studio.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Prepare seu ambiente local

Use o ambiente Python do curso para os notebooks. Instale o perfil adicional de
[nuvem](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) em um ambiente isolado, não no
ambiente que executa um aplicativo de produção. Python 3.10–3.13 atende a esses
requisitos do pacote cliente; o ambiente de treinamento AutoML gerenciado remotamente
é diferente.

As versões públicas estáveis verificadas em **11 de dezembro de 2026** são
`azure-ai-ml==1.35.2` e `azure-identity==1.27.1`. “SDK v2” é a geração da API;
a `1.x` versão do pacote **não** o torna SDK v1. O caminho
`azureml.core`/`azureml-sdk` descontinuado não é usado. Não copie exemplos de `AutoMLConfig`,
`AciWebservice` ou `Model.deploy` para este notebook.

De `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Estes testes criam e serializam entidades reais do SDK com a rede bloqueada.
Eles também rejeitam entradas de pontuação malformadas. Não autenticam, enviam
trabalhos nem validam permissões do serviço.

### Obtenha e prepare os dados

Baixe o arquivo [ZIP dos registros clínicos de insuficiência cardíaca da UCI](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
e extraia-o `heart_failure_clinical_records_dataset.csv` em `artifacts/source`.
Como alternativa, obtenha os mesmos bytes no [espelho do Kaggle do curso](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Não carregue dados pessoais de pacientes. Os bytes da fonte foram verificados com este SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

O [script de preparação](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) verifica essa soma de verificação, as 13 colunas da fonte,
valores numéricos finitos, 299 linhas e contagens do alvo (203 zeros e 96 uns).
Um download diferente deve ser investigado, não aceito silenciosamente como versão 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

Ele grava 239 linhas de treinamento e 60 de teste reservado, um arquivo `MLTable` ao lado de cada CSV,
`request.json` e `data-manifest.json`. Um MLTable descreve como ler uma tabela.
Cada arquivo converte explicitamente `DEATH_EVENT` em um inteiro: o texto CSV não
declara os tipos das colunas, e o Studio rejeita alvos decimais inferidos para
classificação. Essa instrução de leitura não reescreve os valores do CSV.
O SDK carrega a pasta somente quando você registra explicitamente os dados.

A divisão usa a semente 42 dentro de cada classe do alvo, com 19 casos positivos no teste.
Mantenha esse conjunto de teste fora da seleção do modelo. Os CSVs preparados contêm 11 preditores de referência
mais o alvo; nenhum deles inclui `time`.

### Abra os notebooks

Execute [o notebook guiado](notebook.ipynb) a partir do diretório desta aula. Ele começa
com uma entrada sintética apenas para testar o formato da solicitação, não para simular evidências clínicas. Execute
o [notebook de referência](solution/notebook.ipynb) a partir de `solution`;
; ele localiza explicitamente o auxiliar pai e os artefatos.

Todas as opções de nuvem do notebook de referência estão desativadas por padrão `False`. Mantenha-as desativadas até que a
etapa de autorização a seguir seja cumprida. Não use “Executar tudo” após ativar operações na nuvem.

## 2. Autorize uma pequena execução de treinamento

Use um workspace existente do Azure ML, aprovado explicitamente. Antes de entrar na conta, combine a assinatura,
o grupo de recursos, a região, as permissões aprovadas pelo administrador, a cota de CPU e o
orçamento. O notebook nunca cria um workspace nem atribui funções. Peça ao administrador somente as operações necessárias de dados do workspace,
trabalho,/computação e,
se necessário, (endpoint,) não acesso de Proprietário em toda a assinatura.

Após a autorização, autentique-se usando a CLI do Azure em sua máquina e selecione
a assinatura aprovada. A referência usa `AzureCliCredential` para
usar esse login deliberado em vez de tentar credenciais não relacionadas. Defina
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` e
`AZUREML_TRAINING_SKU` no shell local. Esses identificadores são configurações,
não segredos; nunca coloque tokens ou credenciais em um notebook.

A SKU é uma escolha deliberada, feita após verificar disponibilidade regional, memória,
preço e cota. Um tamanho de CPU como `Standard_DS3_v2` é um exemplo, não uma
garantia de capacidade ou de preço fixo.

| Configuração | Padrão do curso | Motivo |
| --- | --- | --- |
| Nós de treinamento | Mínimo 0, máximo 1 | Reduzir a escala da computação de treinamento ociosa. |
| Redução de escala quando ocioso | 120 segundos | Evitar um nó mínimo sempre ativo. |
| Concorrência de testes | 1 | Limitar treinamentos simultâneos. |
| Tempo limite do AutoML / tempo limite do teste | 20 / 5 minutos | Limitar a busca; não há garantia de encontrar um modelo útil. |
| Testes / partições de validação | 3 / 3 | Busca pequena com validação cruzada somente nos dados de treinamento. |
| Ensemble / tarefas de explicabilidade | Desativadas inicialmente | Evitar trabalho adicional fora do tempo limite principal. |
| Instância de computação do notebook | Não necessária | Orquestrar localmente em vez de alugar outra VM. |
| Implantação online | Desativada | A inferência provisionada pode gerar cobranças mesmo quando ociosa. |

Os tempos limite não são um limite monetário: a fila,/o provisionamento, o armazenamento e a limpeza podem
aumentar o tempo decorrido. A referência também cancela um trabalho de treinamento não concluído
após uma janela local de monitoramento de 30 minutos. Monitore o Gerenciamento de Custos e o
trabalho no Studio; desconectar o notebook **não** cancela o trabalho remoto.

## 3. Crie, inspecione e rastreie o trabalho

O auxiliar cria um trabalho sem enviá-lo ao Azure. Comece com um objeto pequeno:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

A referência registra a pasta preparada como uma MLTable com versão explícita
e, em seguida, fornece o ID do ativo retornado a esta função. Ela usa classificação,
`AUC_weighted` validação cruzada com três partições e AUC, que mede a ordenação entre
limiares; não é uma probabilidade individual calibrada nem uma aprovação clínica.
Inspecione também a recuperação específica por classe, a matriz de confusão e as limitações da população.

Após um trabalho pai com status **Concluído** use a opção **Modelos + trabalhos filho** do Studio para inspecionar
o teste selecionado. Registre o nome exato do trabalho filho e uma métrica primária finita
entre 0 e 1. Não faça a seleção observando os resultados do conjunto de teste reservado. A
referência solicita deliberadamente que você examine esse trabalho filho, em vez de introduzir um
segundo runtime local do AutoML/do MLflow.

Em **Saídas + logs**, verifique se a `outputs/mlflow-model` pasta contém
`MLmodel`, a assinatura do modelo e seu arquivo `conda.yaml`. O notebook registra
essa pasta, não um arquivo pickle presumido, usando um nome e uma versão de modelo explícitos.
Em seguida, ele baixa o modelo registrado pela API de ativos de modelo e verifica
a assinatura dos recursos, o local do arquivo de dependências e os hashes dos arquivos sem
desserializar o modelo. Isso também evita `jobs.download()`, que chama internamente
a recuperação não compatível do trabalho filho em algumas execuções do AutoML.
Ele verifica se o trabalho selecionado é um trabalho filho concluído listado sob este trabalho pai.
Alguns trabalhos filho do AutoML podem ser listados pelo SDK, mas não podem ser recuperados com
`jobs.get(child_name)`. A referência usa a listagem, não essa
recuperação. Se a listagem omitir o ambiente, copie do Studio a referência resolvida e versionada
do trabalho selecionado para **Ambiente** em `REVIEWED_ENVIRONMENT_ID`.
. Não substitua por uma versão presumida nem por um `latest` rótulo.

A referência procura essa versão exata do ambiente no registro ou no
workspace atual; um ID bem formado, mas inexistente, não é suficiente.
Ela registra o ID do ambiente resolvido e sua procedência, junto aos IDs dos dados,
do trabalho pai, do trabalho filho e do modelo, em `lineage.json`. Preserve a definição do ambiente,
o código de treinamento gerado e os arquivos de dependências do modelo como evidências da execução.
Não se afirma que a referência de ambiente revisada manualmente tenha sido
inferida automaticamente pelo SDK.

A referência se recusa a substituir um `lineage.json`. Antes de iniciar
outra execução, conclua e verifique a limpeza; depois, preserve esse comprovante no diretório de evidências
sob o ID da execução. Nunca remova um comprovante incompleto apenas para contornar
essa verificação; é assim que você localiza recursos após uma sessão de notebook com falha.

O AutoML escolhe seu ambiente de treinamento gerenciado; fixar uma versão local do SDK não
fixa esse runtime remoto. Não o substitua por uma imagem “latest” inventada.
Para garantir reprodutibilidade rigorosa do retreinamento, revise o código de treinamento exportado e o
ambiente resolvido antes de criar um trabalho de comando separado.

## 4. Inferência HTTPS gerenciada e limpeza opcionais

A referência combina um modelo MLflow `python_function` registrado com um
[adaptador de pontuação explícito](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) e o ambiente de treinamento resolvido. Para este exemplo do AutoML, use o ambiente correspondente, selecionado pela Microsoft,
e verifique se ele oferece suporte ao modelo exportado e ao servidor de inferência.
Não invente uma tag de imagem nem instale pacotes em uma compilação de contêiner não revisada.
Este é o fluxo documentado de pontuação personalizada, não a geração automática de ambiente
sem código.

O adaptador carrega o modelo verificado uma vez, lê os nomes dos recursos
na assinatura do modelo, valida as solicitações e retorna rótulos de classe numéricos.
Ele não instala pacotes. Fornecer apenas um ambiente de treinamento não
comprova que um contêiner de inferência gerado automaticamente será iniciado.
Verifique a

reserva de cota do endpoint gerenciado [e não apenas a contagem de núcleos de uma VM. Para SKUs sujeitas à reserva de instâncias de 20%,](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
uma instância requer cota para duas após o arredondamento para cima. Portanto,
o DS3_v2 DS3_v2
precisava de oito núcleos de família disponíveis na validação, não seis. Escolha
uma SKU aprovada que atenda às necessidades de memória do runtime e à cota real;
não ignore essa verificação nem suponha que uma instância menor sempre funcionará.

O auxiliar verifica novamente os hashes dos artefatos baixados antes da implantação. Confira a
assinatura do modelo antes de enviar o JSON `input_data` preparado. O envelope do
script de pontuação gerado `Inputs` é um contrato **diferente** .

Com cota de serviço aprovada separadamente e/orçamento, defina `AZUREML_SERVING_SKU` e
ative a implantação. O endpoint gerenciado usa autenticação do Microsoft Entra,
(`aad_token`)uma instância e HTTPS. A identidade que faz a chamada também precisa da
permissão adequada para pontuar no endpoint. Não desative a verificação TLS nem
imprima tokens bearer. O notebook verifica uma URI de pontuação HTTPS, invoca a
implantação específica e verifica um resultado entre 0 e 1 para cada entrada. Ele nunca promete/rótulos específicos. Solicitações com colunas ausentes devem falhar na validação; o Azure pode
retornar HTTP 400 ou
422 diretamente, ou HTTP 424 com um cabeçalho de erro do modelo que identifique/422. Falhas de autenticação não são testes bem-sucedidos de entradas malformadas.
400/Quando a implantação falha, o auxiliar tenta salvar localmente os logs de diagnóstico
antes da limpeza. Mantenha-os privados. Uma falha na inicialização do contêiner exige diagnóstico do runtime,
não autenticação mais fraca nem a suposição de que a causa seja a cota.
Use os rótulos reservados para teste uma única vez para informar a acurácia e a recuperação por classe,

incluindo a linha de base da classe majoritária e o tamanho pequeno do teste. Ajustar repetidamente
o modelo com base nesse conjunto de teste o transformaria em outro conjunto de validação. Explicações opcionais do modelo
exigem trabalho adicional e explicam o modelo ajustado, não a causalidade.
Execute a limpeza explicitamente confirmada da referência mesmo após falhas. Ela

exclui somente o endpoint e o cluster de treinamento com nomes exclusivos
e tags de propriedade desta execução. Excluir o endpoint também remove suas implantações. Confirme a exclusão
e inspecione o Studio em busca de trabalhos em execução, nós e quaisquer instâncias de computação
criadas separadamente. Ativos de modelo,
dados, blobs carregados, imagens do registro e logs podem/permanecer e gerar cobranças. Arquivar um ativo não exclui os bytes armazenados.
Exclua um grupo de recursos inteiro somente por meio de um processo separado e aprovado
de limpeza de recursos dedicados — não por este notebook.
A exclusão reversível do workspace do Azure ML

pode reter metadados e reservar o nome de um workspace excluído por 14 dias. Remover [um grupo de recursos não implica que o nome fique disponível imediatamente. Para um workspace](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
descartável autorizado separadamente, revise a exclusão permanente
antes
de remover **seu grupo de recursos; nunca elimine permanentemente um workspace existente** compartilhado para contornar um conflito
de nome./Verifique cuidadosamente antes de excluir recursos
compartilhados.

## Juntando tudo

Agora você tem dois tipos distintos de evidência: verificações locais do esquema/da API e,
somente após a execução autorizada, resultados do serviço em produção. Registre-os separadamente.
Mantenha juntos o hash da origem, os hashes das divisões derivadas, o ativo exato/ambiente/IDs dos trabalhos,
métrica, assinatura do modelo, formato da resposta e comprovante de limpeza.

Em 11 de dezembro de 2026, verificações isoladas do Azure ML clássico concluíram o registro de dados,
todos os três testes limitados de AutoML, o registro do modelo e a verificação de cinco
arquivos de modelo baixados. O adaptador de pontuação explícito foi implantado em uma DS2_v2
instância com o ambiente resolvido, selecionado pela Microsoft, e retornou 60
previsões numéricas por um endpoint HTTPS autenticado.

A acurácia no conjunto de teste foi de **70%**, em comparação com uma **68.3%** classe majoritária como
referência. A revocação da classe de óbito foi de apenas **36.8%**; a revocação da classe sem óbito foi de
**85.4%**. A AUC de validação cruzada do treinamento, de **0.7738** é uma métrica diferente
calculada em linhas diferentes. Esses resultados de uma pequena coorte não constituem validação clínica.

A primeira verificação de solicitação malformada revelou uma falha na análise de erros do SDK, pois
o adaptador retornava uma string de erro em vez de um objeto com um código e uma
mensagem. Após essa correção, um acompanhamento limitado em produção verificou tanto a invocação pelo SDK
quanto o HTTPS autenticado direto. Ambos retornaram as mesmas 60 previsões
para uma entrada válida. As solicitações com coluna ausente e inteiro grande demais retornaram, cada uma,
HTTP 424 com status 400 do modelo e um erro `InvalidRequest` estruturado. Neste caso,
424 indica que o modelo rejeitou a entrada; essas são verificações de rejeição esperada,
não previsões bem-sucedidas nem falhas de autenticação.

O acompanhamento reutilizou o modelo verificado e o ambiente exato, pré-criado, sem
novo treinamento, e o hash do código-fonte de pontuação correspondia ao adaptador publicado. O
endpoint e o workspace dedicado foram removidos, e a ausência do grupo de recursos foi
verificada de forma independente. As falhas anteriores de inicialização do contêiner e de cota de serviço
continuam sendo falhas históricas reais, não testes negativos esperados.

Posteriormente, um passo a passo completo no navegador criou o ativo de treinamento versionado,
concluiu um trabalho limitado enviado pelo Studio e inspecionou suas métricas,
matriz de confusão, cinco arquivos do MLflow e metadados de execução. O modelo vencedor,
VotingEnsemble, foi registrado pelo Studio. Sua AUC de validação cruzada foi de
**0.7644**; Não confunda essa execução com o modelo treinado pelo SDK avaliado acima.
Consulte [o passo a passo da lição 18](../18-Low-Code/README.md#putting-it-together)
para ver a configuração da interface e a interpretação.

O assistente avançado de endpoint expôs a autenticação Entra e a pontuação personalizada,
mas o seletor de ambientes selecionados não listava a versão resolvida do modelo.
A página versionada do registro continuou acessível. Uma alternativa aprovada pelo SDK
implantou exatamente esse ambiente e o adaptador inalterado com o modelo
registrado pelo Studio. A invocação pelo SDK e o HTTPS autenticado retornaram novamente
60 previsões correspondentes, e os dois casos de entrada malformada retornaram HTTP 424 com
status 400 do modelo e `InvalidRequest`.

Para este modelo treinado pelo Studio, a acurácia no conjunto de teste foi de **71.67%** em comparação com a
mesma **68.33%** referência. A revocação da classe de óbito foi de **26.32%** e a revocação da classe sem óbito
foi de **92.68%**. A acurácia mais alta não significou melhor reconhecimento da
classe de óbito. Esses resultados pertencem à execução separada de VotingEnsemble,
não ao RandomForest treinado anteriormente pelo SDK. Nenhuma AUC no conjunto de teste foi calculada a partir
dos rótulos de classe coletados.

A guia nativa **Teste** do Studio apareceu após a conclusão da implantação. Sua
solicitação de uma linha, iniciada pelo usuário, exibiu **Falha ao testar o modelo: Erro de rede**,
embora essa mesma solicitação tenha sido bem-sucedida por HTTPS autenticado. Portanto, a inferência
no navegador não foi verificada; o sucesso do serviço não apaga a falha da interface.
Não troque silenciosamente de ambiente de execução, não desative a autenticação nem enfraqueça
as proteções do navegador. Guarde os comprovantes de limpeza com escopo definido de cada execução; o faturamento
final da nuvem ainda não foi verificado.

## Hora de praticar

Conclua a [atividade](assignment.md). Sem acesso ao Azure, envie as
verificações locais e uma especificação de trabalho revisada, indicando explicitamente as etapas em produção como bloqueadas.
Isso é uma evidência útil, não uma alegação de que um modelo foi implantado.

Compare sua explicação sobre classificação e avaliação com as lições de classificação da Microsoft
[ML for Beginners](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Este material complementar sobre aprendizado de máquina clássico não substitui a plataforma Azure ML.

Se mais tarde você quiser criar aplicações de IA generativa, o curso da Microsoft
[Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
é uma trilha de aprendizado opcional e separada. Seus modelos e fluxos de trabalho de aplicação
não substituem o experimento de aprendizado de máquina clássico com o Azure ML SDK v2 desta lição.

## Passo a passo da solução

O [notebook de referência](solution/notebook.ipynb) separa preparação, treinamento,
seleção,/registro, implantação e limpeza. Leia a célula explicativa
antes de habilitar cada etapa. O auxiliar é compartilhado com o notebook guiado, portanto
o esquema de payload e as configurações seguras do trabalho não podem divergir entre eles.

Os resultados locais esperados são 239/linhas de treinamento, 60/linhas de teste, sem colunas/de acompanhamento do alvo
nas solicitações, e testes offline aprovados. Os vencedores, as métricas e os rótulos de previsão em produção
dependem da execução; falhas e cotas indisponíveis devem ser relatadas.

## Teste de conhecimentos

1. Por que excluir `time` reduz o vazamento de informações no momento da previsão sem comprovar a validade clínica?
2. Quais custos podem permanecer depois que um cluster de treinamento com mínimo zero fica ocioso?

## Resumo do capítulo

Você conectou um contrato de dados a um fluxo de trabalho AutoML limitado e versionado e aprendeu
onde terminam as evidências locais. A seguir, a lição 20 explora como questionar evidências
em aplicações do mundo real.

[Questionário pós-aula](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Fontes e revisão de versões

Revisado em 11 de dezembro de 2026:

- [Histórico de versões do Azure ML](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) e [Histórico de versões do Azure Identity](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md): versões estáveis atuais dos clientes fixadas acima; entradas ainda não lançadas não são alvos de instalação.
- [Versões do PyYAML](https://github.com/yaml/pyyaml/releases): o analisador fixado lê os metadados exportados do modelo com `safe_load`; o perfil não é um arquivo de bloqueio transitivo completo.
- [Configurar AutoML com o SDK v2](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2): MLTable, classificação e limites.
- [Exemplo oficial de AutoML tabular](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing): trabalhos filhos e artefatos gerados; o conjunto de dados é diferente do nosso.
- [Guia de endpoint gerenciado do MLflow](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2): modelos registrados, pontuação sem código e pontuação personalizada explícita, além de `input_data`.
- [Autenticação do endpoint](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) e [permissões do workspace](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [Aviso de suporte do SDK v1](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1): o suporte terminou em 30 de junho de 2026; isso não significa que todos os trabalhos v1 existentes tenham parado de ser executados.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->