# Ciência de Dados na Cloud: Azure Machine Learning SDK v2

## Introdução

Na lição 18, utilizou o Azure Machine Learning Studio para descrever uma
experiência de treino. Aqui, descreve a mesma tarefa clássica de classificação tabular em
Python. A plataforma continua a ser o **Azure Machine Learning**, e não um serviço de IA
diferente.

Comece localmente: pode validar dados e construir objetos do SDK sem iniciar
sessão nem gastar dinheiro. O treino e a implementação opcional são passos distintos, explicitamente
autorizados. **As verificações offline não demonstram que uma tarefa ou ponto final na cloud
funciona.**

[Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/36)

## Objetivos de aprendizagem

Irá relacionar as fases de captura, análise e manutenção do ciclo de vida com
ativos versionados do Azure ML. Uma versão é um instantâneo com nome que permite
identificar os dados de entrada que produziram um resultado.

No final, poderá preparar uma divisão de dados que evite fugas, descrever uma tarefa AutoML
limitada e acompanhar a linhagem dos dados/da tarefa/do ambiente/e do modelo, bem como explicar como testar e
remover um ponto final gerido opcional, autenticado.

## Fundamentos conceptuais

O alvo `DEATH_EVENT` significa **morte durante o acompanhamento de doentes com insuficiência cardíaca
(mortalidade)**. Não significa um ataque cardíaco nem o início de insuficiência cardíaca. Este
pequeno conjunto de dados históricos destina-se à aprendizagem, não ao diagnóstico, à triagem nem ao tratamento.
Os diferentes períodos de acompanhamento e a população selecionada limitam a generalização.

Omitimos `time` (a duração do acompanhamento) dos preditores, porque não é conhecida no momento
de previsão de referência proposto. Removê-la não transforma este exercício
num modelo clínico validado. Consulte a [lição 18](../18-Low-Code/README.md) para conhecer
os significados das características, a atribuição da fonte e as definições correspondentes no Studio.

```text
source CSV + checksum → fixed train/test split → versioned training data
                                            → AutoML parent/child jobs
                                            → resolved training environment
                                            → versioned MLflow model
                                            → optional HTTPS deployment
```

## 1. Preparar o ambiente local

Utilize o ambiente Python do curso para os notebooks. Instale o perfil adicional
[da cloud](../../../../5-Data-Science-In-Cloud/19-Azure/requirements.txt) num ambiente isolado, não no
ambiente que executa uma aplicação de produção. Python 3.10–3.13 cumpre estes
requisitos do pacote cliente; o ambiente de treino AutoML gerido remotamente
é um ambiente diferente.

As versões públicas estáveis verificadas em **11 de dezembro de 2026** são
`azure-ai-ml==1.35.2` e `azure-identity==1.27.1`. «SDK v2» é a geração da API;
a `1.x` versão do pacote **não** faz dele SDK v1. O percurso descontinuado
`azureml.core`/`azureml-sdk` não é utilizado. Não copie os exemplos `AutoMLConfig`,
`AciWebservice` nem `Model.deploy` para este notebook.

A partir de `5-Data-Science-In-Cloud/19-Azure`:

```console
python -m pip install -r requirements.txt
python -m unittest discover -s . -p test_cloud_workflow.py -v
```

Estes testes criam e serializam entidades reais do SDK com a rede bloqueada.
Também rejeitam entradas de pontuação malformadas. Não autenticam, submetem
tarefas nem validam permissões do serviço.

### Obter e preparar os dados

Transfira o ZIP dos [registos clínicos de insuficiência cardíaca da UCI](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)
e extraia-o `heart_failure_clinical_records_dataset.csv` para `artifacts/source`.
Em alternativa, obtenha os mesmos bytes a partir do [espelho do Kaggle do curso](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data).
Não carregue dados pessoais de doentes. Os bytes da fonte foram verificados com este SHA-256:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

O [script de preparação](../../../../5-Data-Science-In-Cloud/19-Azure/cloud_workflow.py) verifica esta soma de verificação, as 13
colunas de origem, valores numéricos finitos, 299 linhas e contagens do alvo (203 zeros, 96 uns).
Uma transferência diferente deve ser investigada, não aceite silenciosamente como versão 1.

```console
python cloud_workflow.py artifacts/source/heart_failure_clinical_records_dataset.csv --output artifacts
```

O script cria 239 linhas de treino e 60 linhas retidas para teste, um ficheiro `MLTable` ao lado de cada CSV,
`request.json` e `data-manifest.json`. Um MLTable descreve como ler uma tabela.
Cada ficheiro converte explicitamente `DEATH_EVENT` para um inteiro: o texto CSV não
declara os tipos das colunas, e o Studio rejeita alvos decimais inferidos para
classificação. Esta instrução de leitura não altera os valores CSV.
O SDK só carrega a pasta quando regista explicitamente os dados.

A divisão utiliza a semente 42 dentro de cada classe-alvo, com 19 casos positivos no conjunto de teste.
Mantenha esse conjunto de teste fora da seleção do modelo. Os CSV preparados contêm 11
preditores de referência e o alvo; nenhum inclui `time`.

### Abrir os notebooks

Execute [o notebook guiado](notebook.ipynb) a partir do diretório desta lição. Começa
com entradas sintéticas exclusivamente para testar o formato do pedido, não para simular
evidências clínicas. Execute [o notebook de referência](solution/notebook.ipynb) a partir de `solution`;
; este localiza explicitamente o auxiliar e os artefactos principais.

Todas as opções de cloud do notebook de referência estão desativadas por predefinição `False`. Mantenha-as desativadas até cumprir o
requisito seguinte. Não utilize «Run all» depois de ativar operações na cloud.

## 2. Autorizar uma pequena execução de treino

Utilize uma área de trabalho existente do Azure ML, explicitamente aprovada. Combine a subscrição,
o grupo de recursos, a região, as permissões aprovadas pelo administrador, a quota de CPU e o
orçamento monetário antes de iniciar sessão. O notebook nunca cria uma área de trabalho nem
atribui funções. Peça ao administrador apenas as operações necessárias de dados da área de trabalho,/tarefas,
computação e, (se necessário,) operações de ponto final, não acesso de Proprietário a toda a subscrição.

Depois de obter autorização, autentique-se com a CLI do Azure no seu computador e selecione
a subscrição aprovada. A referência utiliza `AzureCliCredential` para que
utilize esse início de sessão deliberado, em vez de tentar credenciais não relacionadas. Defina
`AZURE_SUBSCRIPTION_ID`, `AZURE_RESOURCE_GROUP`, `AZUREML_WORKSPACE_NAME` e
`AZUREML_TRAINING_SKU` na sua shell local. Estes identificadores são configuração,
não são segredos; nunca coloque tokens nem credenciais num notebook.

A SKU é uma escolha deliberada, feita depois de verificar a disponibilidade regional, a memória, o
preço e a quota. Um tamanho de CPU como `Standard_DS3_v2` é um exemplo, não uma
garantia de capacidade ou de preço fixo.

| Definição | Predefinição do curso | Motivo |
| --- | --- | --- |
| Nós de treino | Mínimo 0, máximo 1 | Reduzir a escala da computação de treino inativa. |
| Redução da escala por inatividade | 120 segundos | Evitar um nó mínimo sempre ativo. |
| Concorrência experimental | 1 | Limitar o treino simultâneo. |
| Tempo limite do AutoML / tempo limite da experiência | 20 / 5 minutos | Limitar a pesquisa; não há garantia de encontrar um modelo útil. |
| Experiências / partições de validação | 3 / 3 | Pesquisa reduzida com validação cruzada apenas nos dados de treino. |
| Conjunto combinado / tarefas de explicabilidade | Inicialmente desativadas | Evitar trabalho adicional fora do tempo limite principal. |
| Instância de computação do notebook | Não necessária | Orquestrar localmente em vez de alugar outra VM. |
| Implementação online | Desativada | A computação de inferência aprovisionada pode gerar custos mesmo quando está inativa. |

Os tempos limite não são um limite monetário: a fila, o/aprovisionamento, o armazenamento e a limpeza podem
prolongar o tempo decorrido. A referência também cancela uma tarefa de treino inacabada
após uma janela local de monitorização de 30 minutos. Monitorize a Gestão de Custos e a
tarefa no Studio; desligar o notebook não **a** cancela o trabalho remoto.

## 3. Criar, inspecionar e acompanhar a tarefa

O auxiliar cria uma tarefa sem a enviar para o Azure. Comece com um objeto pequeno:

```python
from cloud_workflow import build_training_job
job = build_training_job("approved-compute", "azureml:heart-failure-baseline-train:1", "ds19-example")
```

A referência regista a pasta preparada como uma MLTable com versão explícita,
e, em seguida, fornece o ID do ativo devolvido a esta função. Utiliza classificação,
`AUC_weighted` e validação cruzada com três partições. A AUC mede a ordenação entre
limiares; não é uma probabilidade individual calibrada nem uma aprovação clínica.
Inspecione também a recuperação por classe, a matriz de confusão e as limitações da população.

Depois de uma tarefa principal **concluída** , utilize « **Models + child jobs** » no Studio para inspecionar
a experiência selecionada. Registe o nome exato da tarefa subordinada e uma métrica primária finita
entre 0 e 1. Não selecione modelos com base nos resultados do conjunto de teste retido. A
referência pede deliberadamente que reveja essa tarefa subordinada, em vez de introduzir um
segundo runtime local do AutoML,/como o MLflow.

Em **Outputs + logs**, , verifique se a `outputs/mlflow-model` pasta contém
`MLmodel`, a assinatura do modelo e o seu `conda.yaml`. O notebook regista
essa pasta, não um ficheiro pickle presumido, com um nome e uma versão de modelo explícitos.
Em seguida, transfere o modelo registado através da API de ativos do modelo e verifica
a assinatura das características, a localização do ficheiro de dependências e os hashes dos ficheiros, sem
desserializar o modelo com pickle. Evita também `jobs.download()`, que chama internamente
a obtenção não suportada da tarefa subordinada em algumas execuções do AutoML.
Verifica que a tarefa selecionada é uma tarefa subordinada concluída, listada sob esta tarefa principal.
Algumas tarefas subordinadas do AutoML podem ser listadas através do SDK, mas não podem ser obtidas com
`jobs.get(child_name)`. A referência utiliza a listagem, não essa operação
de obtenção não suportada. Se a listagem não incluir o ambiente, copie a referência resolvida e versionada
da tarefa selecionada, **Environment** no Studio para `REVIEWED_ENVIRONMENT_ID`.
. Não substitua por uma versão presumida nem por uma `latest` etiqueta.

A referência procura essa versão exata do ambiente no respetivo registo ou na
área de trabalho atual; um ID bem formado, mas inexistente, não é suficiente.
Regista o ID do ambiente resolvido e a sua proveniência, juntamente com os IDs dos dados,
da tarefa principal, da tarefa subordinada e do modelo, em `lineage.json`. Preserve a definição do ambiente,
o código de treino gerado e os ficheiros de dependências do modelo como evidências da execução.
Não se afirma que a referência ao ambiente, revista manualmente, tenha sido
inferida automaticamente através do SDK.

A referência recusa-se a substituir um `lineage.json`existente. Antes de iniciar
outra execução, conclua e verifique a limpeza e, em seguida, preserve o respetivo comprovativo no seu
diretório de evidências, sob o ID da execução. Nunca remova um comprovativo de uma execução inacabada
apenas para contornar esta verificação; é assim que encontra recursos após uma sessão de notebook falhada.

O AutoML escolhe o seu ambiente de treino gerido; fixar localmente a versão do SDK não
fixa esse runtime remoto. Não o substitua por uma imagem «latest» inventada.
Para garantir a reprodutibilidade estrita do novo treino, reveja o código de treino exportado e o
ambiente resolvido antes de criar uma tarefa de comando separada.

## 4. Inferência HTTPS gerida opcional e limpeza

A referência associa um modelo MLflow registado `python_function` a um
[adaptador de pontuação explícito](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) e ao ambiente de treino resolvido. Para este exemplo de AutoML, utilize o ambiente selecionado
pela Microsoft correspondente e verifique se é compatível com o modelo exportado e o servidor de
inferência. Não invente uma etiqueta de imagem nem instale pacotes numa compilação de
contentor que não tenha sido revista.
Esta é a via documentada de pontuação personalizada, não a geração automática de um ambiente

sem código. O adaptador carrega o modelo verificado uma vez, lê os nomes das características
a partir da assinatura do modelo, valida os pedidos e devolve rótulos de classe numéricos.
Não instala pacotes. Fornecer apenas um ambiente de treino não
demonstra que um contentor de inferência gerado automaticamente será iniciado.
Verifique a

reserva de quota para pontos finais geridos [e não apenas a contagem de núcleos de uma VM. Para SKUs sujeitas à reserva de 20% de instâncias,](https://learn.microsoft.com/azure/machine-learning/reference-managed-online-endpoints-vm-sku-list?view=azureml-api-2),
uma instância requer quota para duas, após arredondamento por excesso. Um
DS3_v2 DS3_v2
de quatro núcleos precisou, por isso, de oito núcleos de família disponíveis na validação, e não seis. Escolha
uma SKU aprovada que satisfaça tanto os requisitos de memória do runtime como a quota efetiva;
não contorne esta verificação nem presuma que uma instância mais pequena funcionará sempre.

O auxiliar volta a verificar os hashes dos artefactos transferidos antes da implementação. Verifique a
assinatura do modelo antes de enviar o `input_data` JSON preparado. O envelope de um
script de pontuação gerado é um `Inputs` contrato **diferente** .

Com quota de serviço aprovada separadamente e um/orçamento, defina `AZUREML_SERVING_SKU` e
ative a implementação. O ponto final gerido utiliza autenticação Microsoft Entra,
(`aad_token`)uma instância e HTTPS. A identidade que efetua a chamada também precisa da
permissão de pontuação adequada para o ponto final. Não desative a verificação TLS nem
imprima tokens de portador. O notebook verifica um URI de pontuação HTTPS, invoca a
implementação específica e verifica um resultado entre 0 e 1 por entrada. Nunca garante/rótulos específicos. Os pedidos com colunas em falta devem falhar a validação; o Azure pode
devolver diretamente HTTP 400 ou
422, ou HTTP 424 com um cabeçalho de erro do modelo que indique/422. As falhas de autenticação não são testes bem-sucedidos de entradas malformadas.
400/Quando a implementação falha, o auxiliar tenta guardar localmente os registos de diagnóstico
antes da limpeza. Mantenha-os privados. Uma falha ao iniciar o contentor requer diagnóstico do runtime,
não uma autenticação mais fraca nem a presunção de que a causa é a quota.
Utilize os rótulos retidos para teste uma única vez para comunicar a exatidão e a recuperação por classe,

incluindo a linha de base da classe maioritária e a pequena dimensão do conjunto de teste. Ajustar
repetidamente o modelo a este conjunto de teste faria dele outro conjunto de validação. As explicações
opcionais do modelo implicam trabalho adicional e explicam o modelo ajustado, não a causalidade.
Execute a limpeza da referência, cuja confirmação é explícita, mesmo após falhas. Esta

elimina apenas o ponto final e o cluster de treino com nomes únicos
e etiquetas de propriedade desta execução. A eliminação do ponto final remove as respetivas implementações.
Confirme a eliminação e inspecione o Studio para verificar se existem tarefas, nós e instâncias de computação
em execução que tenham sido criados separadamente. Os ativos de modelo,
os ativos de dados, os blobs carregados, as imagens do registo e os registos podem/permanecer e gerar custos. Arquivar um ativo não elimina os respetivos bytes
armazenados. Elimine um grupo de recursos inteiro apenas através de um processo de limpeza separado,
aprovado e dedicado aos recursos — não através deste notebook.
A

eliminação recuperável da área de trabalho do Azure ML [pode manter metadados e reservar o nome de uma área de trabalho eliminada durante 14 dias. Remover](https://learn.microsoft.com/azure/machine-learning/concept-soft-delete?view=azureml-api-2)
um grupo de recursos não implica que o nome fique imediatamente disponível. Para uma área de trabalho
descartável com autorização separada, reveja a eliminação permanente
antes de **remover** o respetivo grupo de recursos; nunca elimine definitivamente uma área de trabalho existente
partilhada para contornar um conflito de/nomes
.

## Juntando tudo

Dispõe agora de dois tipos distintos de evidência: verificações locais do esquema/da API e,
apenas após execução autorizada, resultados do serviço em produção. Registe-os separadamente.
Mantenha juntos o hash da origem, os hashes das divisões derivadas, o ativo exato/ambiente/IDs de tarefa,
métrica, assinatura do modelo, formato da resposta e comprovativo de limpeza.

A 11 de dezembro de 2026, as verificações isoladas do Azure ML clássico concluíram o registo dos dados,
as três experiências AutoML com limites definidos, o registo do modelo e a verificação de cinco
ficheiros de modelo transferidos. O adaptador explícito de pontuação foi implementado numa DS2_v2
instância com o ambiente selecionado pela Microsoft já resolvido e devolveu 60
previsões numéricas através de um ponto final HTTPS autenticado.

A precisão no conjunto de teste reservado foi de **70%**, em comparação com uma **68.3%** linha de base da classe maioritária
linha de base. O recall da classe de óbito foi apenas de **36.8%**; o recall da classe sem óbito foi de
**85.4%**. O AUC da validação cruzada do treino, de **0.7738** é uma métrica diferente
calculada sobre linhas diferentes. Estes resultados de uma pequena amostra não constituem validação clínica.

A primeira verificação de pedido malformado revelou uma falha na análise de erros do SDK, porque
o adaptador devolveu uma cadeia de erro em vez de um objeto com um código e uma
mensagem. Após essa correção, um acompanhamento em produção com limites definidos verificou tanto a invocação do SDK
como o HTTPS autenticado direto. Ambos devolveram as mesmas 60 previsões
para entradas válidas. Os pedidos com uma coluna em falta e com um inteiro demasiado grande devolveram, cada um,
HTTP 424, com o estado 400 do modelo e um erro estruturado `InvalidRequest` de erro. Neste caso,
424 indica que o modelo rejeitou a entrada; estas são verificações de rejeição esperada,
não previsões bem-sucedidas nem falhas de autenticação.

O acompanhamento reutilizou o modelo verificado e o ambiente exato, pré-criado, sem
voltar a treinar, e o hash do código-fonte de pontuação correspondia ao do adaptador publicado. O
ponto final e a área de trabalho dedicada foram removidos, tendo a ausência do grupo de recursos sido
verificada de forma independente. As falhas anteriores de arranque do contentor e de quota de disponibilização
continuam a ser falhas históricas reais, não testes negativos esperados.

Uma sessão guiada completa e separada no navegador criou posteriormente o ativo de treino
com versão, concluiu uma tarefa limitada submetida pelo Studio e inspecionou as respetivas métricas,
matriz de confusão, cinco ficheiros MLflow e metadados de execução. O modelo vencedor
VotingEnsemble foi registado através do Studio. O respetivo AUC de validação cruzada foi de
**0.7644**; não confunda essa execução com o modelo treinado com o SDK avaliado acima.
Consulte o [passo a passo da lição 18](../18-Low-Code/README.md#putting-it-together)
para ver a configuração da interface e a interpretação.

O assistente avançado de pontos finais apresentou a autenticação Entra e a pontuação personalizada,
mas o seletor de ambientes selecionados não apresentava a versão resolvida do modelo.
A página do registo com versões continuou acessível. Uma alternativa aprovada através do SDK
implementou esse ambiente exato e o adaptador inalterado com o modelo
registado no Studio. A invocação do SDK e o HTTPS autenticado voltaram a devolver
60 previsões coincidentes, e ambos os casos de entrada malformada devolveram HTTP 424 com
o estado 400 do modelo e `InvalidRequest`.

Para este modelo treinado no Studio, a precisão no conjunto de teste reservado foi de **71.67%** face à
mesma **68.33%** linha de base. O recall da classe de óbito foi de **26.32%** e o recall da classe sem óbito
foi de **92.68%**. A maior precisão não significou um melhor reconhecimento da
classe de óbito. Estes resultados pertencem à execução separada do VotingEnsemble,
não ao RandomForest treinado anteriormente com o SDK. Não foi calculado qualquer AUC no conjunto de teste reservado a partir
dos rótulos de classe recolhidos.

O separador nativo do Studio **Test** ficou disponível assim que a implementação foi concluída. O seu
pedido de uma linha, iniciado pelo utilizador, apresentou **Failed to test model: Network Error**,
apesar de esse mesmo pedido ter sido bem-sucedido através de HTTPS autenticado. A inferência no navegador
não foi, portanto, verificada; o sucesso do serviço não apaga a falha da interface.
Não mude de ambiente de execução em silêncio, não desative a autenticação nem enfraqueça
as proteções do navegador. Guarde comprovativos de limpeza com âmbito limitado para cada execução; a faturação final
na cloud ainda não foi verificada.

## Hora de praticar

Conclua a [tarefa](assignment.md). Sem acesso ao Azure, entregue as verificações locais e uma especificação de tarefa revista, assinalando explicitamente as etapas em produção como bloqueadas.
Isso constitui evidência útil, não uma alegação de que o modelo foi implementado.
Compare a sua explicação da classificação e da avaliação com as lições da Microsoft sobre classificação

do ML para Iniciantes
[Este material suplementar sobre aprendizagem automática clássica não substitui a plataforma Azure ML.](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Se mais tarde quiser criar aplicações de IA generativa, o percurso

IA Generativa para Iniciantes
[da Microsoft é uma opção de aprendizagem separada. Os respetivos modelos e fluxos de trabalho de aplicações](https://github.com/microsoft/generative-ai-for-beginners)
não substituem a experiência clássica com o Azure ML SDK v2 desta lição.
Passo a passo da solução

## O

bloco de notas de referência [separa a preparação, o treino,](solution/notebook.ipynb) a seleção,
o registo, a implementação e a limpeza. Leia a célula explicativa/antes de ativar cada etapa. O auxiliar é partilhado com o bloco de notas guiado, pelo que
o esquema dos respetivos dados de entrada e as definições seguras das tarefas não podem divergir de forma independente.
Os resultados locais esperados são 239

linhas de treino e/linhas de teste, sem colunas de destino/de acompanhamento/nos pedidos, e testes offline aprovados. Os vencedores, as métricas e os rótulos das previsões em produção
dependem da execução; as falhas e a quota indisponível devem ser comunicadas.
Verificação de conhecimentos

## Porque é que excluir

1. reduz a fuga de informação no momento da previsão sem comprovar a validade clínica? `time` Que custos podem subsistir depois de um cluster de treino com mínimo zero ficar inativo?
2. Recapitulação do capítulo

## Relacionou um contrato de dados com um fluxo de trabalho AutoML limitado e com versões, e aprendeu

onde termina a evidência local. A seguir, na lição 20, explorará como questionar a evidência
em aplicações do mundo real.
Questionário pós-aula

[Fontes e revisão de versões](https://ff-quizzes.netlify.app/en/ds/quiz/37)

## Revisto a 11 de dezembro de 2026:

Histórico de versões do Azure ML

- [e](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/ml/azure-ai-ml/CHANGELOG.md) Histórico de versões do Azure Identity [: as versões estáveis atuais dos clientes estão fixadas acima; as versões ainda não lançadas não são alvos de instalação.](https://github.com/Azure/azure-sdk-for-python/blob/main/sdk/identity/azure-identity/CHANGELOG.md)Versões do PyYAML
- [: o analisador fixado lê os metadados do modelo exportado com](https://github.com/yaml/pyyaml/releases); o perfil não é um ficheiro de bloqueio transitivo completo. `safe_load`Configurar o AutoML com o SDK v2
- [: MLTable, classificação e limites.](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2)Exemplo oficial de AutoML tabular
- [: tarefas secundárias e artefactos gerados; o conjunto de dados é diferente do nosso.](https://github.com/Azure/azureml-examples/tree/main/sdk/python/jobs/automl-standalone-jobs/automl-classification-task-bankmarketing)Guia de pontos finais geridos pelo MLflow
- [: modelos registados, pontuação sem código e pontuação personalizada explícita, e](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2)Autenticação de pontos finais `input_data`.
- [e](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2) permissões da área de trabalho [Aviso de fim de suporte do SDK v1](https://learn.microsoft.com/azure/machine-learning/how-to-assign-roles?view=azureml-api-2).
- [: o suporte terminou a 30 de junho de 2026; isto não significa que todas as tarefas v1 existentes tenham deixado de ser executadas.](https://learn.microsoft.com/previous-versions/azure/machine-learning/how-to-deploy-azure-container-instance?view=azureml-api-1).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->