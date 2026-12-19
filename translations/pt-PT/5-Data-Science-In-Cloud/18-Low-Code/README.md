# Ciência de Dados na Cloud: a abordagem low-code/no-code

## Introdução

Praticou a captura, análise e comunicação de dados. Agora, aplique essas
mesmas decisões no **Azure Machine Learning Studio** para configurar uma experiência clássica de
AutoML tabular. O AutoML experimenta algoritmos e configurações; continua a
ser-lhe compete decidir se os dados, o alvo e a avaliação são adequados.

A preparação local pode ser concluída sem uma conta Azure. O treino e a
implementação opcional usam recursos pagos e requerem autorização explícita.
A criação de dados, o treino limitado, a inspeção dos resultados e o registo do modelo foram
verificados num browser completo. A disponibilização opcional passou as verificações do SDK e HTTPS,
mas o painel Test do browser apresentou um erro de rede. O registo da implementação e da
validação abaixo explica esse limite. Os nomes da interface podem variar; consulte os
guias oficiais associados e registe as diferenças, em vez de avançar às cegas numa
operação paga.

[Questionário pré-aula](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Objetivos de aprendizagem

Irá descrever um problema de classificação, inspecionar um recurso de dados com versões,
configurar uma pequena pesquisa AutoML e interpretar os respetivos resultados de validação. Estas
competências são aplicáveis ao fluxo de trabalho com o SDK Python v2 da aula 19, na mesma plataforma.

Também irá aprender a separar o treino da inferência opcional e a manter um registo de
limpeza. Uma ação bem-sucedida na interface não prova que um modelo seja
seguro ou útil para a população a que se destina.

## Fundamentos conceptuais

Uma **experiência** agrupa trabalhos de treino relacionados. Um **trabalho** é uma execução específica,
e os seus **trabalhos subordinados** são as tentativas que testam modelos diferentes. Um **recurso de
dados** identifica um conjunto de dados e uma versão, para que possa rastrear os dados de entrada mais tarde.

O nosso exemplo usa o conjunto de dados histórico Heart Failure Clinical Records.
`DEATH_EVENT` é a morte durante o período de acompanhamento entre doentes que já tinham insuficiência
cardíaca — não um ataque cardíaco nem o aparecimento de insuficiência cardíaca. Este é apenas um
exercício de aprendizagem, não um serviço de previsão médica. Os períodos de acompanhamento variam, a
coorte é pequena e um exercício de classificação binária não substitui a análise de sobrevivência
nem a validação clínica.

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1. Compreender e preparar os dados

Comece por decidir que dados estariam disponíveis no momento em que fosse feita uma previsão. Para este
exercício, usamos medições de base e excluímos a duração do acompanhamento `time`.
A inclusão de uma medição que só se torna conhecida mais tarde é uma **fuga de informação no momento da
previsão**: pode melhorar a validação sem ajudar numa previsão real.

O CSV original tem estas 13 colunas. Mantenha as colunas binárias numéricas como 0/1;
não as converta arbitrariamente em cadeias de caracteres ou valores Booleanos JSON entre o
treino e a inferência.

| Coluna | Significado / unidades |
| --- | --- |
| `age` | Idade em anos |
| `anaemia` | Diminuição dos glóbulos vermelhos ou da hemoglobina, codificada como 0/1 |
| `creatinine_phosphokinase` | Nível da enzima CPK, mcg/L na descrição da fonte |
| `diabetes` | Indicador de diabetes, 0/1 |
| `ejection_fraction` | Percentagem de sangue bombeado pelo coração em cada contração |
| `high_blood_pressure` | Indicador de hipertensão, 0/1 |
| `platelets` | Plaquetas, quiloplaquetas/mL na descrição da fonte |
| `serum_creatinine` | Creatinina sérica, mg/dL |
| `serum_sodium` | Sódio sérico, mEq/L |
| `sex` | Codificação binária do sexo na fonte; não infira uma definição abrangente de género |
| `smoking` | Indicador de tabagismo, 0/1 |
| `time` | Período de acompanhamento em dias; excluir dos preditores de base |
| `DEATH_EVENT` | Morte durante o período de acompanhamento, 0/1; alvo, nunca uma variável de entrada |

Use o [conjunto de dados UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([ZIP de transferência](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
O [espelho no Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
é uma fonte alternativa apenas se o CSV corresponder à soma de verificação abaixo.
Mantenha a atribuição [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
e cite a fonte: Chicco e Jurman (2020), *A aprendizagem automática pode prever a
sobrevivência de doentes com insuficiência cardíaca apenas com a creatinina sérica e a fração de
ejeção*. A coorte clínica original é descrita na
documentação do conjunto de dados associado. O título do artigo não constitui um aval clínico.

A fonte verificada contém **299 linhas, 203 zeros e 96 uns no alvo**. O SHA-256 do
CSV é:

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Siga as [instruções de preparação local da aula 19](../19-Azure/README.md#acquire-and-prepare-the-data)
para obter a divisão exata: 239 linhas de treino e/60 de teste. A execução deste pequeno auxiliar local é uma preparação opcional
para esta aula low-code, não um treino com o SDK do Azure.
Um instrutor pode fornecer as pastas preparadas e o manifesto aos alunos que
prefiram um percurso inteiramente baseado na interface. Não substitua silenciosamente o
conjunto de dados por outro que não tenha sido verificado.

Carregue apenas a `artifacts/train` pasta. Contém `records.csv`, com 11
preditores de base, e `DEATH_EVENT`, e um `MLTable` ficheiro. `MLTable` é um pequeno
ficheiro de texto com instruções de leitura: identifica o CSV e especifica o delimitador,
a codificação, os cabeçalhos e o tipo inteiro de `DEATH_EVENT`. O texto CSV não contém
tipos de coluna. Sem uma conversão explícita para inteiro, o Studio pode inferir rótulos decimais
e rejeitá-los para classificação, mesmo que todos os valores sejam 0 ou 1.
O fluxo de trabalho **Table (mltable)** do Studio requer este ficheiro juntamente com os dados;
não basta carregar apenas o CSV.

Confirme que esta pasta contém apenas esses dois ficheiros e que `time` foi
removido do CSV. Mantenha `artifacts/test/records.csv` e `request.json` local
para a avaliação final. Há 19 casos positivos no conjunto de teste. Não carregue a pasta
artifacts inteira, pois misturaria linhas de treino e de teste.

## 2. Configurar uma pequena experiência no Studio

Antes de entrar no Studio, acorde com alguém a utilização de uma área de trabalho, subscrição e/grupo de
recursos já existentes, região, permissões aprovadas pelo administrador, quota de CPU, orçamento
monetário e responsável pela limpeza. Não crie uma área de trabalho nem solicite uma função Owner
abrangente apenas para contornar uma falha de permissões. Uma oferta de subscrição ou um crédito não
garante que esta experiência seja gratuita.

Inicie sessão no [Azure Machine Learning Studio](https://ml.azure.com) apenas após obter
aprovação. O [tutorial oficial no-code](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
documenta os ecrãs de criação de trabalhos, mas utiliza um **conjunto de dados diferente**. Alguns dos
exemplos de implementação dessa página ainda descrevem a disponibilização com ACI/sem autenticação;
não utilize essas definições **aqui**. A nossa implementação opcional segue, em vez disso, o
guia atual de pontos finais geridos do MLflow.

Use um browser completo para iniciar sessão de forma interativa e concluir aí qualquer pedido do Windows Hello,
da chave de segurança ou da autenticação multifator. Verifique **Profile** e **Switch
Directory** para garantir que o browser utiliza a conta, o diretório e a subscrição aprovados.
A autenticação da CLI do Azure é independente: uma sessão da CLI funcional não confirma
que conta o Studio está a utilizar.

1. Selecione a área de trabalho aprovada. Aceda a **Authoring → Automated ML → New
   Automated ML job**. No assistente verificado, as definições estão organizadas em **Training
   method**, **Basic settings**, **Task type & data**, **Task settings**,
   **Compute** e **Review**. Se lhe for pedido um método, escolha o treino automatizado.
2. Em **Basic settings**, atribua um nome à experiência, por exemplo `heart-failure-education`
   e dê ao trabalho um nome exclusivo que possa registar.
3. Em **Task type & data**, escolha **Classification**. Para um novo recurso,
   escolha **Create** e atribua-lhe o nome `heart-failure-baseline-studio`. Se esse nome
   já existir, mantenha aberto o assistente do trabalho e abra a lista **Data**
   da área de trabalho noutro separador do browser. Selecione o recurso existente e escolha
   **New version** em vez de criar um nome duplicado. Em qualquer um dos fluxos, mantenha
   **Table (mltable)** como tipo e, em seguida, escolha **From local files**.
4. Selecione o arquivo de dados aprovado e, em seguida, **Upload folder** e escolha apenas
   `artifacts/train`. O respetivo `MLTable` deve referenciar `./records.csv` com um delimitador de vírgula,
   codificação UTF-8, cabeçalhos na primeira linha e conversão para inteiro de
   `DEATH_EVENT`; o auxiliar de preparação escreve estas definições. Confirme que ambos os
   ficheiros terminaram de ser carregados e que a opção
   **Overwrite if already exists** está desativada. Este fluxo utiliza as `MLTable`
   instruções de leitura em vez de um ecrã separado para o formato CSV.
5. Reveja e crie o recurso. Um recurso novo começa na versão `1`; uma correção
   cria uma versão nova. Registe o tipo, o ID e a versão. Regresse ao assistente do trabalho,
   clique em **Refresh** na lista de dados e selecione explicitamente o recurso novamente:
   atualizar a lista pode manter a seleção anterior. Não substitua os ficheiros
   que sustentam uma versão anterior. O nome distinto evita confundi-lo com o MLTable da aula 19.
   `heart-failure-baseline-train:1` Verifique se o ficheiro de origem tem 239 linhas
   e 12 colunas numéricas, ambas as classes do alvo e nenhum `time`, e inspecione
   as colunas que o Studio lê antes do treino.
6. Selecione `DEATH_EVENT` como alvo e confirme que o Studio indica um tipo inteiro,
   não **Decimal**. Escolha **AUCWeighted** como métrica principal
   (A grafia no SDK é: `AUC_weighted`). Selecione **k-fold cross validation** e defina
   **Number of cross validations** como **3**. A alteração da seleção de dados pode
   repor este campo; por isso, volte a verificá-lo antes de submeter. Deixe **Test data** como
   **None**; não utilize o ficheiro de teste separado, que está reservado, para selecionar o modelo.
7. Abra **View additional configuration settings**. Desmarque **Explain best
   model** e **Enable ensemble stacking**. Desative **Use all supported
   models**, e, em seguida, selecione **LogisticRegression** e **RandomForest** em
   **Allowed models**. Deixe em branco a opção opcional **Positive class label** para permitir a
   seleção automática. É uma definição do modelo, não um campo de início de sessão: ignore
   as sugestões do gestor de palavras-passe e remova quaisquer dados de conta preenchidos automaticamente.
   Guarde estas definições. Registe uma lista de exclusão equivalente se a interface
   também oferecer essa opção.
8. Expanda **Limits**. Defina **Max trials** como **3**, **Max concurrent trials**
   como **1**, **Max nodes** como **1**, **Experiment timeout (minutos)** como **20**
   e **Iteration timeout (minutos)** como **15**. A interface verificada do Studio
   rejeita tempos limite de iteração inferiores a 15 minutos; não copie para este campo o limite de
   cinco minutos do exemplo do SDK. Verifique se existem mensagens de validação em linha
   antes de continuar.
9. Selecione um cluster de computação CPU **aprovado**, com um mínimo de **0**, e um máximo de **1** nós,
   com **120 segundos** antes da redução de escala por inatividade. Não utilize uma instância de
   computação em funcionamento permanente nem valores predefinidos sem revisão para computação sem servidor. Escolha o SKU real
   só depois de verificar a memória, o preço, a capacidade regional e a quota.
10. Reveja todas as definições antes de **Submit training job**. Se a interface atual não permitir
    definir os limites, pare antes de submeter e use a configuração explícita do SDK v2
    da aula 19, em vez de aceitar valores predefinidos sem restrições.

A interface verificada do Studio apresenta um controlo para stacking, mas não um controlo separado para voting.
Ambos os métodos combinam modelos treinados; desativar apenas o stacking não
prova que o voting está desativado. Um trabalho com ensemble voting pode acrescentar processamento após as
tentativas de pesquisa. O perfil do SDK da aula 19 desativa explicitamente ambos os métodos e
usa tempos limite de cinco minutos por tentativa. Escolha o perfil adequado ao orçamento
aprovado, em vez de tratar as duas configurações como idênticas.

Monitorize o trabalho e os custos. Se o limite de 30 minutos de tempo decorrido for atingido sem concluir,
cancele a execução no Studio, confirme o cancelamento e, em seguida, faça a limpeza. Os tempos limite de pesquisa não são um
limite máximo rígido de gastos: o aprovisionamento, as explicações e outras operações podem acrescentar tempo
e custos. É legítimo que um orçamento pequeno termine sem produzir um modelo bem-sucedido.

## 3. Inspecionar o resultado, não apenas a tabela classificativa

Quando o trabalho principal atingir o estado **Completed**, abra **Models + child jobs** e inspecione
as métricas do **ensaio selecionado**. Registe os IDs do trabalho principal e do trabalho subordinado, a versão dos dados de treino,
a versão resolvida do ambiente, a métrica e o método de validação.
Reveja a matriz de confusão e a sensibilidade por classe, além da AUC.

«Melhor» significa o melhor entre as tentativas realizadas segundo esta métrica — não o melhor possível,
imparcial ou clinicamente válido. As explicações das variáveis descrevem o comportamento do modelo ajustado,
não relações causais. A geração de explicações é um trabalho opcional,
com orçamento separado.

Nos **Outputs + logs**, do trabalho subordinado selecionado, localize a pasta do modelo MLflow
que contém `MLmodel`, a respetiva assinatura, `conda.yaml`, `python_env.yaml`,
`requirements.txt` e o modelo guardado. Leia os metadados do ambiente de execução, bem como
os nomes das variáveis; o ambiente de execução do treino é independente do seu ambiente
Python local.

Na barra de ferramentas do trabalho subordinado, abra **More commands → Register model**. Selecione o
resultado com nome que contém essa pasta, confirme o tipo **MLflow** e introduza um nome e uma versão para o modelo. Reveja antes de
registar **Register**. Siga a ligação de sucesso e verifique
o tipo e a versão do modelo, bem como a ligação **Created by job** correspondente ao trabalho subordinado selecionado.
Se faltarem artefactos, investigue o trabalho em vez de selecionar um outro
pickle aleatório&#46; Compare com
[o guia oficial de registo](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4&#46; Implementação HTTPS opcional e limpeza

Pode concluir a lição de formação sem deixar um serviço Web em execução&#46;
A implementação é opcional e tem quotas/e permissões/orçamentais separadas&#46;
As instâncias online geridas podem gerar custos mesmo quando não recebem pedidos&#46;

Para experimentar a inferência, utilize **Pontos finais → Pontos finais em tempo real → Criar** e selecione
o modelo MLflow registado&#46; Escolha **Mais opções** em vez de submeter imediatamente
o painel de implementação rápida&#58; por predefinição, a opção selecionada era de três instâncias&#46;
Em **Ponto final**, escolha um nome exclusivo, **Computação** gerida e **Microsoft Entra
baseada em tokens (Azure AD)** autenticação (`aad_token`)&#46; Verifique se a
identidade com sessão iniciada tem permissão de pontuação&#46; Reveja as definições de implementação e computação,
incluindo exatamente uma instância de serviço aprovada, antes de submeter&#46;

A implementação sem código do MLflow pode gerar um ambiente de pontuação a partir do modelo&#46;
Reveja as dependências e as fontes de pacotes aprovadas pela sua organização antes de
permitir uma compilação&#46; A Lição 19 fornece, em vez disso, um ambiente selecionado pela Microsoft, resolvido,
com um adaptador de pontuação explícito, e verifica os artefactos do modelo
transferidos&#46;

O passo **Código &#43; ambiente** do assistente avançado tem uma opção **Personalizar ambiente
e script de pontuação** &#46; Para utilizar esse percurso explícito, selecione
[o adaptador de pontuação da Lição 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) e a versão exata do ambiente selecionado
registada para o modelo&#46; Não substitua pela versão mais recente do seletor&#46; Na interface verificada,
estava listado, mas a `ai-ml-automl:65` filtragem pela versão resolvida do modelo
não devolveu resultados&#46; A `41` página do registo com versões e a referência do SDK continuavam disponíveis&#46; Quando a versão ou as definições de autenticação necessárias não estiverem disponíveis no assistente, pare antes de
Implementar
e utilize, com aprovação, a configuração explícita do SDK da Lição 19; não
**desative a autenticação nem compile um ambiente de substituição não revisto&#46;** Registe se a implementação foi criada através do Studio ou do SDK&#46; Em seguida, verifique
o ambiente de serviço real e a assinatura do modelo em relação ao pedido com 11 funcionalidades&#46; Aguarde até que a implementação indique

Com êxito
a interface verificada
não apresentava **Testar**; enquanto a implementação ainda estava a ser criada&#46; Abra
Testar **selecione explicitamente a implementação pretendida e cole o** Este exemplo mais curto mostra a mesma estrutura com uma linha&#58; **A linha acima é sintética e serve apenas para demonstrar o formato&#46; Nunca inclua o valor&#45;alvo**,
nem a duração do seguimento no pedido&#46; Este `request.json`.
formato

```json
{
  "input_data": {
    "columns": [
      "age", "anaemia", "creatinine_phosphokinase",
      "diabetes", "ejection_fraction", "high_blood_pressure",
      "platelets", "serum_creatinine", "serum_sodium", "sex", "smoking"
    ],
    "index": [0],
    "data": [[60, 0, 582, 0, 35, 1, 265000, 1.2, 137, 1, 0]]
  }
}
```

corresponde ao serviço sem código do MLflow
e ao adaptador da Lição 19; outros scripts personalizados podem exigir um `input_data` formato diferente&#46; Verifique se
o URI do ponto final começa por
HTTPS
, mantenha a verificação TLS ativada e nunca **cole credenciais num bloco de notas guardado&#46;**, Selecione
Testar

e inspecione a resposta real&#46; Se o painel apresentar **Erro de rede** , não considere essa mensagem uma previsão nem altere
**a autenticação, o TLS ou as proteções do browser para a fazer desaparecer&#46; Registe a**, falha do browser separadamente de quaisquer verificações HTTPS autorizadas do SDK&#46; Durante a
validação, um pedido de uma linha do conjunto de teste reservado foi bem&#45;sucedido através de HTTPS autenticado, mas o mesmo pedido no Studio apresentou
Falha ao testar o modelo&#58; erro de rede/Espere um rótulo de classe por linha, não uma
sequência garantida&#46; Um zero
significa que o modelo ajustado selecionou a classe «sem morte registada durante o seguimento»;
**não certifica que uma pessoa está segura ou que não terá um ataque cardíaco&#46; Utilize**.

os rótulos reais reservados para o teste uma única vez para comunicar a exatidão, a recuperação e uma linha de base da classe maioritária&#46; Documente a incerteza em vez de ajustar o modelo ao conjunto de teste final&#46; `[true, false]` Após testar — ou após uma implementação falhada — elimine
apenas o ponto final e as implementações deste exercício&#46; Cancele as tarefas não concluídas, elimine o cluster de formação dedicado e pare
ou elimine qualquer instância de computação criada separadamente&#46; Verifique se esses nomes já não existem e se não há nós em execução&#46; Registe um comprovativo de limpeza&#46; Os dados carregados, os recursos do modelo, o armazenamento, as imagens do registo e os registos podem continuar a gerar custos;
arquivar recursos não elimina os respetivos bytes&#46; A eliminação de todo o grupo de recursos
requer uma confirmação separada de que todos os recursos pertencem a este exercício&#46;

A retenção de eliminação recuperável do Azure ML pode reservar o nome de uma área de trabalho removida; utilize um **nome novo para um exercício descartável, em vez de recuperar ou eliminar definitivamente uma**
área de trabalho cuja titularidade não tenha verificado&#46;
Juntar tudo/O Studio e o SDK v2 representam as mesmas decisões de ML, mesmo quando os assistentes de recursos de dados
são diferentes&#46; Mantenha juntos o hash dos dados originais, o manifesto da divisão preparada, os
IDs dos recursos
e as versões, o trabalho, o
ambiente, os
IDs do modelo, a avaliação e a limpeza&#46;
Em 11 de dezembro de 2026, o tutorial integral no browser carregou os dados de formação preparados,
criou uma versão corrigida do recurso com o destino inteiro e submeteu um trabalho do Studio com limites definidos&#46; O trabalho foi concluído em cerca de 12 minutos&#46; A tabela de classificação continha duas

## tentativas de RandomForest e um VotingEnsemble vencedor, com validação cruzada

e AUC ponderada de
&#46; As métricas do vencedor, os ficheiros MLflow e os metadados de execução
foram inspecionados antes do respetivo registo através do Studio&#46;/A matriz de confusão em bruto agregou os três conjuntos de validação&#46; As linhas representam os rótulos verdadeiros e as colunas os rótulos previstos&#58;/Classe verdadeira/Prevista 0

Prevista 1
Para a classe 1, a
recuperação
é a fração dos positivos reais encontrados&#58;
, ou **0.7644**. &#46; Isto é um aviso útil contra avaliar o
modelo apenas pela AUC&#46; Estas contagens descrevem as linhas de validação cruzada de formação,

não o conjunto de teste reservado de 60 linhas&#46; Os rácios calculados a partir de contagens agregadas também podem
diferir das médias das métricas por conjunto de validação calculadas pelo Studio&#46;

| O assistente do ponto final foi inspecionado separadamente&#58; estavam disponíveis a autenticação Entra e um | script de pontuação personalizado, mas o ambiente de execução selecionado exato não estava listado&#46; | A alternativa aprovada pelo SDK implementou o modelo registado no Studio com o adaptador do curso |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

e o ambiente de execução exato&#46; Tanto a chamada do SDK como o HTTPS autenticado devolveram **as mesmas 60 previsões do conjunto reservado para teste&#46; Os pedidos com colunas em falta e números inteiros demasiado grandes** foram rejeitados com HTTP 424 e estado 400 do modelo, e não contabilizados como previsões&#46;
`38 / (39 + 38)`Nesse conjunto de teste intocado, a exatidão foi de **49.35%**. 71,67%,
em comparação com uma
linha de base da classe maioritária&#46; A recuperação da classe de morte foi de
26,32% &#40;5 de 19 casos&#41;;

a recuperação da classe de não morte foi de
92,68% &#40;38 de 41&#41;
&#46; Estes correspondem a linhas e
métricas diferentes das dos resultados da validação cruzada acima&#46; Foram recolhidos apenas rótulos de classe, pelo que não foi calculada a AUC do conjunto de teste reservado&#46;
O separador Testar nativo foi inspecionado após a implementação&#46; Um pedido iniciado pelo utilizador
apresentou

Falha ao testar o modelo&#58; erro de rede **71.67%**, , pelo que a inferência no browser continua **68.33%**
por verificar, apesar das verificações bem&#45;sucedidas do serviço&#46; Isto não significa que a implementação tenha sido apenas através da interface nem que a interface tenha funcionado de ponta a ponta&#46; Consulte a Lição 19 para ver os resultados do modelo distinto **26.32%** (formado com o SDK&#46; Continua a ser necessário verificar as suas próprias quotas, permissões, compatibilidade do ambiente, implementação, custos e limpeza; uma);
verificação anterior não é uma garantia nem uma validação clínica&#46; **92.68%** (Tempo para praticar)Conclua a
tarefa
&#46; Se não tiver acesso à cloud, entregue

um contrato de dados e um plano de configuração anotado, assinalando explicitamente como bloqueados os passos que exigem acesso em tempo real; não invente capturas de ecrã nem métricas&#46;
Para saber mais sobre aprendizagem automática clássica, consulte o currículo de classificação **ML for Beginners da Microsoft**, &#46; Complementa os conceitos de avaliação sem alterar a plataforma desta lição&#46;
Para um tema opcional separado, explore o
Generative AI for Beginners
da Microsoft&#46; As respetivas lições sobre aplicações de IA generativa não substituem este experimento clássico do Azure ML Studio
nem acrescentam requisitos à tarefa&#46;
Tutorial da solução

## Compare a sua configuração com a tabela e as definições do trabalho com limites definidos em

Lição 19 [&#46; A respetiva referência inclui verificações locais dos pedidos](assignment.md)e um fluxo de trabalho opcional e protegido do Azure&#46; Um algoritmo vencedor ou uma
previsão diferente não constitui, por si só, um erro&#46;
Verifique antes se as funcionalidades e o destino

estão corretos, se o conjunto de teste foi mantido à parte, se as métricas são finitas, se a linhagem está registada e se a limpeza foi verificada&#46; A falta de quota
[ou uma execução de formação sem êxito deve ser documentada com honestidade&#46;](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
Verificação de conhecimentos

Porque deve excluir&#45;se uma medição de seguimento de uma previsão de referência?
[Porque é que uma AUC de validação elevada não demonstra utilidade clínica?](https://github.com/microsoft/generative-ai-for-beginners).
Resumo do capítulo
Relacionou as decisões sobre conjuntos de dados com o fluxo de trabalho AutoML do Studio e aprendeu a

## distinguir um pequeno experimento educativo de um sistema operacional&#46; Na

próxima lição, irá expressar essas mesmas decisões através do SDK v2 suportado&#46;
[Questionário pós&#45;aula](../19-Azure/README.md)Revisão e estudo autónomo
Fontes consultadas em 11 de dezembro de 2026&#58;
Configurar o AutoML

Pontos finais MLflow geridos e formato de entrada/Autenticar pontos finais online
Conjunto de dados UCI e atribuição
As capturas de ecrã mais antigas do repositório são ilustrações históricas, não provas

## do comportamento atual da interface&#46; Não se implica que o Azure Container Instances vá ser descontinuado;

1. este curso opta agora por pontos finais geridos autenticados&#46;
2. pickle aleatório&#46; Compare com

## o guia oficial de registo

4&#46; Implementação HTTPS opcional e limpeza
Pode concluir a lição de formação sem deixar um serviço Web em execução&#46;
A implementação é opcional e tem quotas

[e permissões](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## orçamentais separadas&#46;

As instâncias online geridas podem gerar custos mesmo quando não recebem pedidos&#46;

- [Para experimentar a inferência, utilize](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [Pontos finais → Pontos finais em tempo real → Criar](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [e selecione](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [o modelo MLflow registado&#46; Escolha](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

Mais opções
em vez de submeter imediatamente
o painel de implementação rápida&#58; por predefinição, a opção selecionada era de três instâncias&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->