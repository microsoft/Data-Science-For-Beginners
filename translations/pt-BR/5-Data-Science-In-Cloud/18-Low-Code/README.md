# Ciência de Dados na Nuvem&#58; a abordagem de baixo código/sem código

## Introdução

Você praticou a captura, a análise e a comunicação de dados&#46; Agora aplique essas
mesmas decisões no **Azure Machine Learning Studio** para configurar um experimento clássico de AutoML
tabular&#46; O AutoML testa algoritmos e configurações; você ainda
decide se os dados, o alvo e a avaliação são adequados&#46;

A preparação local pode ser concluída sem uma conta do Azure&#46; O treinamento e a
implantação opcional usam recursos pagos e exigem autorização explícita&#46;
A criação de dados, o treinamento limitado, a inspeção dos resultados e o registro do modelo foram
verificados em um navegador completo&#46; A disponibilização opcional passou nas verificações do SDK e de HTTPS,
mas o painel Test do navegador informou um erro de rede&#46; O registro da implantação e da
validação abaixo explica esse limite&#46; Os rótulos da interface podem variar; use os
guias oficiais vinculados e registre as diferenças, em vez de tentar adivinhar durante uma
operação paga&#46;

[Questionário pré&#45;aula](https://ff-quizzes.netlify.app/en/ds/quiz/34)

## Objetivos de aprendizagem

Você descreverá um problema de classificação, inspecionará um ativo de dados versionado,
configurará uma pequena busca do AutoML e interpretará os resultados da validação&#46; Essas
habilidades são aplicáveis ao fluxo de trabalho do SDK v2 do Python da lição 19 na mesma plataforma&#46;

Você também aprenderá a separar o treinamento da inferência opcional e a manter um
registro de limpeza&#46; Uma ação bem&#45;sucedida na interface não é evidência de que um modelo seja
seguro ou útil para a população proposta&#46;

## Fundamentos conceituais

Um **experimento** agrupa trabalhos de treinamento relacionados&#46; Um **trabalho** é uma execução específica,
e seus **trabalhos filhos** são as tentativas que testam modelos diferentes&#46; Um **ativo de
dados** identifica um conjunto de dados e sua versão para que você possa rastrear as entradas posteriormente&#46;

Nosso exemplo usa o conjunto de dados histórico Heart Failure Clinical Records&#46;
`DEATH_EVENT` é a morte durante o acompanhamento entre pacientes que já tinham insuficiência
cardíaca — não um ataque cardíaco nem o início da insuficiência cardíaca&#46; Este é um
exercício exclusivamente didático, não um serviço de previsão médica&#46; Os períodos de acompanhamento variam, a
coorte é pequena e um exercício de classificação binária não substitui a análise de sobrevivência
nem a validação clínica&#46;

```text
Define prediction time → validate data → separate final test rows
→ configure AutoML → inspect validation results → record lineage
→ optionally test HTTPS inference → verify cleanup
```

## 1&#46; Entenda e prepare os dados

Comece decidindo quais informações estariam disponíveis no momento em que uma previsão fosse feita&#46; Neste
exercício, usamos medições basais e excluímos a duração do acompanhamento `time`.
Incluir uma medição que só se torna conhecida posteriormente é **vazamento de
dados**: isso pode fazer a validação parecer melhor sem ajudar em uma previsão real&#46;

O CSV original tem estas 13 colunas&#46; Mantenha as colunas numéricas binárias como 0/1;
não as converta arbitrariamente em strings ou valores Booleanos de JSON entre o
treinamento e a inferência&#46;

| Coluna | Significado / unidades |
| --- | --- |
| `age` | Idade em anos |
| `anaemia` | Diminuição dos glóbulos vermelhos ou da hemoglobina, codificada como 0/1 |
| `creatinine_phosphokinase` | Nível da enzima CPK, mcg/L na descrição da fonte |
| `diabetes` | Indicador de diabetes, 0/1 |
| `ejection_fraction` | Porcentagem de sangue bombeado pelo coração a cada contração |
| `high_blood_pressure` | Indicador de hipertensão, 0/1 |
| `platelets` | Plaquetas, milhares de plaquetas/mL na descrição da fonte |
| `serum_creatinine` | Creatinina sérica, mg/dL |
| `serum_sodium` | Sódio sérico, mEq/L |
| `sex` | Codificação binária de sexo da fonte; não infira uma definição abrangente de gênero |
| `smoking` | Indicador de tabagismo, 0/1 |
| `time` | Período de acompanhamento em dias; exclua dos preditores basais |
| `DEATH_EVENT` | Morte durante o acompanhamento, 0/1; alvo, nunca uma variável de entrada |

Use o [conjunto de dados da UCI](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records)
([arquivo ZIP baixado](https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip)).
O [espelho do Kaggle](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data)
é uma fonte alternativa somente se o CSV corresponder à soma de verificação abaixo&#46;
Mantenha a [atribuição CC BY 4&#46;0](https://creativecommons.org/licenses/by/4.0/)
e cite a fonte&#58; Chicco e Jurman (2020), *O aprendizado de máquina pode prever a
sobrevivência de pacientes com insuficiência cardíaca usando apenas creatinina sérica e fração de
ejeção*. A coorte clínica original é descrita na
documentação do conjunto de dados vinculada&#46; O título do artigo não é um endosso clínico&#46;

A fonte verificada contém **299 linhas, 203 zeros e 96 uns no alvo**. O SHA&#45;256 do
CSV é&#58;

```text
9c73cea7468ff5d517801ec050fe9993da5912fce4b56f296f8df3b38dd75912
```

Use as [instruções de preparação local da lição 19](../19-Azure/README.md#acquire-and-prepare-the-data)
para obter a divisão exata de 239 linhas de treinamento e/60 linhas de teste&#46; Executar esse pequeno
auxiliar local é uma preparação opcional para esta lição sem código, não um treinamento com o SDK do Azure&#46;
Um instrutor pode fornecer as pastas preparadas e o manifesto aos alunos que
preferirem um caminho inteiramente baseado na interface&#46; Não substitua silenciosamente por um
conjunto de dados não verificado&#46;

Carregue somente a `artifacts/train` pasta&#46; Ela contém `records.csv`, com 11
preditores basais e `DEATH_EVENT`, além de um arquivo `MLTable` &#46; `MLTable` é um pequeno
arquivo de texto com instruções de leitura&#58; ele identifica o CSV e especifica seu delimitador,
codificação, cabeçalhos e o tipo inteiro de `DEATH_EVENT`&#46; O texto CSV não contém
tipos de coluna&#46; Sem uma conversão explícita para inteiro, o Studio pode inferir rótulos decimais
e rejeitá&#45;los para classificação, mesmo quando todos os valores são 0 ou 1&#46;
O fluxo de trabalho **Table (mltable)** do Studio exige esse arquivo junto com os dados;
carregar somente o CSV não é suficiente&#46;

Verifique se esta pasta contém apenas esses dois arquivos e se `time` foi
removido do CSV&#46; Mantenha `artifacts/test/records.csv` e `request.json` local
para a avaliação final&#46; Há 19 casos positivos no conjunto de teste&#46; Não carregue a pasta inteira de
artefatos, pois ela misturaria linhas de treinamento e teste&#46;

## 2&#46; Configure um pequeno experimento no Studio

Antes de acessar o Studio, combine um workspace existente, uma assinatura, um grupo de/recursos,
uma região, permissões aprovadas pelo administrador, cota de CPU, orçamento monetário
e responsável pela limpeza&#46; Não crie um workspace nem solicite uma função Owner ampla
apenas para contornar uma falha de permissão&#46; Uma oferta de assinatura ou crédito não
garante que este experimento seja gratuito&#46;

Entre no [Azure Machine Learning Studio](https://ml.azure.com) somente após a
aprovação&#46; O [tutorial oficial sem código](https://learn.microsoft.com/azure/machine-learning/tutorial-first-experiment-automated-ml?view=azureml-api-2)
documenta as telas de criação do trabalho, mas usa um **conjunto de dados diferente**. Alguns dos
exemplos de implantação dessa página ainda descrevem disponibilização via ACI/com autenticação desativada;
não use essas configurações aqui&#46; **Nossa implantação opcional segue o**. guia atual de endpoint gerenciado de MLflow&#46;
Use um navegador completo para entrar interativamente e concluir nele qualquer solicitação do Windows Hello,

de chave de segurança ou de autenticação multifator&#46; Verifique
Perfil **e** Alternar **diretório
para que o navegador use a conta, o diretório e a assinatura aprovados&#46;** A autenticação da CLI do Azure é separada&#58; uma sessão funcional da CLI não confirma
qual conta o Studio está usando&#46;
Selecione o workspace aprovado&#46; Acesse

1. Criação → AutoML → Novo **trabalho de AutoML
   O assistente verificado organiza as configurações em**. Método de treinamento **Configurações básicas
   Tipo de tarefa e dados**, **Configurações da tarefa**, **Computação**, **e**,
   **Revisão** Escolha o treinamento automatizado se for solicitado um método&#46; **Em**. Configurações básicas
2. dê ao experimento um nome, como **e atribua ao trabalho um nome exclusivo que você registre&#46;**, Em `heart-failure-education`
   Tipo de tarefa e dados
3. escolha **Classificação**, Para um novo ativo, **escolha**. Criar
   e dê a ele o nome **&#46; Se esse nome** já existir, mantenha o assistente de trabalho aberto e abra a lista de `heart-failure-baseline-studio`Dados
   do workspace em outra aba do navegador&#46; Selecione o ativo existente e escolha **Nova versão**
   em vez de criar um nome duplicado&#46; Em qualquer um dos fluxos, mantenha
   **Table** mltable
   **como tipo e, em seguida, escolha (Dos arquivos locais)** Selecione o datastore aprovado e, em seguida, **Carregar pasta**.
4. e escolha somente **&#46; Seu arquivo** deve fazer referência a
   `artifacts/train`com delimitador de vírgula `MLTable` codificação UTF&#45;8, cabeçalhos na primeira linha e conversão para inteiro de `./records.csv` ; o auxiliar de preparação grava essas configurações&#46; Confirme que os dois
   arquivos terminaram de ser carregados, com a opção
   `DEATH_EVENT`Substituir se já existir
   desativada&#46; Este fluxo usa as
   **instruções de leitura, em vez de uma tela separada de formato CSV&#46;** Revise e crie o ativo&#46; Um novo ativo começa na versão `MLTable`
   ; uma correção
5. cria uma nova versão&#46; Registre o tipo, o ID e a versão&#46; Volte ao assistente do trabalho, `1`Atualize
   a lista de dados e selecione explicitamente o ativo novamente&#58;
   atualizar por si só pode manter a seleção anterior&#46; Não substitua arquivos **que dão suporte a uma versão anterior&#46; O nome distinto evita confundi&#45;lo com o MLTable da lição 19&#46;** Verifique se o arquivo de origem tem 239 linhas
   e 12 colunas numéricas, com ambas as classes do alvo e sem
   , e inspecione
   `heart-failure-baseline-train:1` as colunas que o Studio lê antes do treinamento&#46;
   Selecione `time`como alvo e verifique se o Studio informa um tipo inteiro,
   não
6. Decimal `DEATH_EVENT` Escolha
   AUCWeighted **como métrica principal&#46;**. Grafia no SDK&#58; **&#46; Selecione** validação cruzada k&#45;fold
   (e defina `AUC_weighted`)Número de validações cruzadas **como** Alterar a seleção de dados pode
   **redefinir este campo; portanto, confira&#45;o novamente antes do envio&#46; Deixe** Dados de teste **3**. como
   Nenhum **não use o arquivo de teste retido para selecionar o modelo&#46;** Abra
   **Exibir configurações adicionais**; Desmarque
7. Explicar melhor **modelo**. e **Habilitar empilhamento de ensembles
   Desative** Usar todos os modelos **compatíveis**. e selecione **LogisticRegression
   e**, RandomForest **em** Modelos permitidos **Deixe o campo opcional** Rótulo da classe positiva
   **em branco para**. seleção automática&#46; É uma configuração do modelo, não um campo de entrada&#58; descarte **as sugestões do gerenciador de senhas e remova quaisquer dados de conta preenchidos automaticamente&#46;** Salve essas configurações&#46; Registre uma lista de bloqueio equivalente se a interface
   oferecer essa opção&#46;
   Expanda
   Limites
   Defina
8. Número máximo de tentativas **como**. Número máximo de tentativas simultâneas **como** Número máximo de nós **3**, **como**
   Tempo limite do experimento **1**, **minutos** como **1**, **e (Tempo limite da iteração)** minutos **20**
   como **A interface verificada do Studio (rejeita tempos limite de iteração inferiores a 15 minutos; não copie para este campo o)** limite de cinco minutos do exemplo do SDK&#46; Verifique se há mensagens de validação em linha **15**. antes de continuar&#46;
   Selecione um cluster de computação de CPU
   aprovado,
   com um
9. nó mínimo e máximo, **e**, 120 segundos **0**, antes da redução de escala por inatividade&#46; Não use uma **1** instância de computação sempre em execução nem padrões sem servidor não revisados&#46; Escolha o SKU
   real somente após verificar memória, preço, capacidade regional e cota&#46; **Revise todas as configurações antes de** Enviar trabalho de treinamento
   Se a interface atual não puder
   expressar os limites, pare antes do envio e use a configuração explícita do SDK v2
10. da lição 19, em vez de aceitar padrões sem restrições&#46; **A interface verificada do Studio apresenta uma opção de empilhamento, mas nenhuma opção de votação**. separada&#46; Ambos os métodos combinam modelos treinados; desativar somente o empilhamento não
    comprova que a votação esteja desativada&#46; Um trabalho de ensemble por votação pode adicionar processamento após as
    tentativas de busca&#46; O perfil do SDK da lição 19 desativa explicitamente ambos os métodos e

usa tempos limite de cinco minutos por tentativa&#46; Escolha o perfil que se encaixa no orçamento
aprovado, em vez de considerar as duas configurações idênticas&#46;
Monitore o trabalho e o custo&#46; Se o limite de tempo decorrido de 30 minutos for atingido, cancele no Studio uma execução
inacabada, verifique o cancelamento e, em seguida, faça a limpeza&#46; Os tempos limite da busca não são um
limite rígido de gastos&#58; provisionamento, explicações e outras operações podem adicionar tempo
e custo&#46; É possível que um orçamento pequeno termine legitimamente sem um modelo bem&#45;sucedido&#46;

3&#46; Inspecione o resultado, não apenas a tabela de classificação
Quando o trabalho pai chegar a
Concluído
abra

## Modelos &#43; trabalhos filhos

e inspecione **as métricas**, da tentativa selecionada&#46; Registre os IDs dos trabalhos pai e filho, a versão dos dados de treinamento, **a versão do ambiente resolvida, a métrica e o método de validação&#46;** Examine a matriz de confusão e a revocação por classe, além da AUC&#46;
“Melhor” significa o melhor entre as tentativas realizadas segundo essa métrica — não o melhor possível, **imparcial ou clinicamente válido&#46; As explicações de recursos descrevem o comportamento do modelo ajustado,**. não relações causais&#46; Gerar explicações é um trabalho opcional,
com orçamento separado&#46;
Nos

Resultados &#43; logs
do filho selecionado, localize a pasta do modelo MLflow
que contém
, sua assinatura,

e o modelo salvo&#46; Leia os metadados do ambiente de execução, além **dos nomes dos recursos; o ambiente de execução do treinamento é separado do seu ambiente Python**, local&#46;
Abra a barra de ferramentas do filho e selecione `MLmodel`Mais comandos → Registrar modelo `conda.yaml`, `python_env.yaml`,
`requirements.txt` Selecione a saída nomeada
que contém essa pasta, confirme o tipo
MLflow

e informe um nome e uma versão para o modelo&#46; Revise antes de **Registrar**. Siga o link de sucesso e confira
o tipo e a versão do modelo, além do link **Trabalho que criou** em relação ao filho selecionado&#46;
Se os artefatos estiverem ausentes, investigue o trabalho em vez de selecionar um dos artefatos restantes&#46; **O identificador**. da versão
do modelo e o link **do trabalho que o criou** correspondem ao filho selecionado&#46;
Se os artefatos estiverem ausentes, investigue o trabalho em vez de selecionar um
pickle aleatório. Compare com
[o guia oficial de inscrição](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).

## 4. Implantação HTTPS opcional e limpeza

Você pode concluir a lição de treinamento sem deixar um serviço Web em execução.
A implantação é opcional e tem uma cota separada/de permissões/e um limite de orçamento.
Instâncias online gerenciadas podem gerar cobranças mesmo quando não recebem solicitações.

Para testar a inferência, use **Pontos de extremidade → Pontos de extremidade em tempo real → Criar** e selecione
o modelo do MLflow registrado. Escolha **Mais opções** em vez de enviar imediatamente
o painel de implantação rápida: a opção padrão marcada era de três instâncias.
Em **Ponto de extremidade**, escolha um nome exclusivo, **Computação** Gerenciada e **Microsoft Entra
baseada em token (Azure AD)** autenticação (`aad_token`). Verifique se a identidade conectada
tem permissão para pontuação. Revise as configurações de implantação e computação,
inclusive se há exatamente uma instância de serviço aprovada, antes de enviar qualquer coisa.

A implantação sem código do MLflow pode gerar um ambiente de pontuação a partir do modelo.
Revise as dependências e as fontes de pacotes aprovadas pela sua organização antes de
permitir uma compilação. A Lição 19, em vez disso, fornece um ambiente resolvido e selecionado pela Microsoft,
com um adaptador explícito de pontuação, e verifica os artefatos baixados
do modelo.

A etapa **Código + ambiente** do assistente avançado tem uma opção **Personalizar ambiente
e script de pontuação** . Para esse caminho explícito, selecione
[o adaptador de pontuação da lição 19](../../../../5-Data-Science-In-Cloud/19-Azure/scoring/score.py) e a versão exata do ambiente selecionado
registrada para o modelo. Não substitua pela versão mais recente do seletor. Na interface verificada,
estava listado, mas `ai-ml-automl:65` não foram encontrados resultados
ao filtrar pela versão resolvida do modelo. A `41` página do registro com versões e a referência do SDK continuaram disponíveis. Se a versão ou as configurações de autenticação necessárias
não estiverem disponíveis no assistente, pare antes de
Implantar
**e use, com aprovação, a configuração explícita do SDK da lição 19; não** desative a autenticação nem compile um ambiente substituto que não tenha sido revisado.
Registre se a implantação foi criada pelo Studio ou pelo SDK. Em seguida, confira

o ambiente de serviço real e a assinatura do modelo em relação à solicitação com 11 recursos. Aguarde até que a implantação fique com o status
Com êxito
na interface verificada **não apareceu**; Testar
enquanto a implantação ainda estava sendo criada. Abra **Testar** selecione explicitamente a implantação pretendida e cole o **Este exemplo mais curto mostra a mesma estrutura com uma linha:**,
A linha acima é sintética e demonstra apenas o formato. Nunca inclua o alvo `request.json`.
nem a duração do acompanhamento na solicitação. Este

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

envelope corresponde ao serviço sem código do MLflow
e ao adaptador da lição 19; outros scripts personalizados podem exigir um `input_data` formato diferente. Verifique se
o URI do ponto de extremidade começa com
HTTPS
mantenha a verificação de TLS ativada e nunca **cole credenciais em um notebook salvo.**, Selecione
Testar

e examine a resposta real. Se o painel informar **Erro de rede** não considere essa mensagem uma previsão nem altere
**a autenticação, o TLS ou as proteções do navegador para fazê-la desaparecer. Registre a falha do**, navegador separadamente de quaisquer verificações HTTPS autorizadas pelo SDK. Durante a
validação, uma solicitação de uma linha do conjunto de teste reservado teve êxito por HTTPS
autenticado, mas a mesma solicitação no Studio exibiu/Falha ao testar o modelo: Erro de rede
Espere um rótulo de classe por linha, não uma
sequência garantida. Um zero
**significa que o modelo ajustado selecionou a classe “nenhuma morte registrada durante o acompanhamento”;**.

isso não certifica que uma pessoa está segura ou que não terá um ataque cardíaco. Use `[true, false]` os rótulos reais do conjunto separado uma única vez para informar a acurácia, a revocação e uma
linha de base da classe majoritária. Documente a incerteza em vez de ajustar o modelo ao conjunto de teste final.
Após o teste — ou após uma implantação malsucedida — exclua
apenas o ponto de extremidade e as implantações deste exercício.
Cancele os trabalhos inacabados, exclua o cluster de treinamento dedicado e pare

e exclua qualquer instância de computação criada separadamente. Verifique se esses **nomes não estão mais presentes e se nenhum nó está em execução. Registre um comprovante de limpeza. Dados carregados,**
ativos de modelo, armazenamento, imagens do registro e logs ainda podem gerar cobranças;
arquivar ativos não exclui os bytes. Excluir todo o grupo de recursos/exige uma confirmação separada de que todos os recursos pertencem a este exercício.
A exclusão reversível do Azure ML pode reservar o nome de um workspace removido; use um
nome novo para um novo exercício descartável, em vez de recuperar ou expurgar um
workspace cuja propriedade você não verificou.
Colocando tudo em prática
O Studio e o SDK v2 expressam as mesmas decisões de ML, mesmo quando os assistentes de ativos de dados
são diferentes. Mantenha juntos o hash dos dados originais, o manifesto da divisão preparada, os IDs exatos
dos ativos,

## as versões, o trabalho,

o ambiente,
os IDs dos modelos, a avaliação e a limpeza.
Em 11 de dezembro de 2026, o passo a passo completo no navegador carregou os dados de treinamento preparados,/criou uma versão corrigida do ativo com alvo inteiro e enviou um trabalho limitado pelo/Studio. Ele foi concluído em cerca de 12 minutos. A tabela de classificação continha dois/testes RandomForest e um VotingEnsemble vencedor, com AUC ponderada de validação cruzada de

0,7644. As métricas do vencedor, os arquivos do MLflow e os metadados de execução
foram inspecionados antes de registrá-lo pelo Studio.
A matriz de confusão bruta reuniu as três partições de validação. As linhas são os rótulos verdadeiros
e as colunas são os rótulos previstos:
Classe verdadeira **0.7644**. Previsto 0
Previsto 1

Para a classe 1,
a revocação

| é a fração de positivos reais encontrados: | , ou | Isso é um alerta útil para não julgar o |
| --- | --- | --- |
| 0 | 143 | 19 |
| 1 | 39 | 38 |

modelo apenas pela AUC. Essas contagens descrevem as linhas de validação cruzada do treinamento, **não o conjunto de teste separado de 60 linhas. As proporções calculadas a partir das contagens agrupadas também podem** ser diferentes das médias das métricas por partição do Studio.
`38 / (39 + 38)`O assistente de ponto de extremidade foi inspecionado separadamente: a autenticação Entra e um script **49.35%**. de pontuação personalizado estavam disponíveis, mas o ambiente de execução selecionado exato não estava listado.
A alternativa aprovada pelo SDK implantou o modelo registrado no Studio com o adaptador do curso
e o ambiente de execução exato. A invocação pelo SDK e o HTTPS autenticado retornaram
as mesmas 60 previsões do conjunto separado. Solicitações com colunas ausentes e inteiros grandes demais

foram rejeitadas com HTTP 424 e status 400 do modelo, e não contabilizadas como previsões.
Nesse conjunto intocado, separado para teste, a acurácia foi de
71,67%,
em comparação com uma
linha de base da classe majoritária. A revocação da classe de morte foi de
26,32%

(5 de 19 casos); **71.67%**, a revocação da classe de não morte foi de **68.33%**
92,68% **26.32%** ((38 de 41). Esses são valores de linhas e);
métricas diferentes dos resultados de validação cruzada acima. Apenas os rótulos das classes foram **92.68%** (coletados, portanto não foi calculada uma AUC para o conjunto separado de teste.)A guia Testar nativa foi inspecionada após a implantação. Uma solicitação iniciada pelo usuário
exibiu
Falha ao testar o modelo: Erro de rede

por isso, a inferência pelo navegador continua
sem verificação, apesar dos testes bem-sucedidos do serviço. Isso não é uma alegação de **implantação exclusiva pela interface nem de sucesso de ponta a ponta pela interface. Consulte a lição 19 para ver os resultados distintos**, do modelo treinado com o SDK. Sua própria cota, permissões, compatibilidade do ambiente,
implantação, custo e limpeza ainda precisam ser verificados; uma
verificação anterior não é garantia nem validação clínica.
Hora de praticar
Conclua a
atividade

## . Se o acesso à nuvem não estiver disponível, envie

um contrato de dados e um plano de configuração anotado, marcando explicitamente as etapas práticas como bloqueadas; [não invente capturas de tela nem métricas.](assignment.md)Para saber mais sobre aprendizado de máquina clássico, consulte o currículo de classificação
ML for Beginners da Microsoft
. Ele complementa os conceitos de avaliação sem alterar a plataforma desta lição.

Para um tópico opcional separado, explore
[Generative AI for Beginners da Microsoft](https://github.com/microsoft/ML-For-Beginners/tree/main/4-Classification).
. As lições sobre aplicativos de IA generativa não substituem este experimento clássico do Azure ML Studio

nem acrescentam requisitos à atividade.
[Passo a passo da solução](https://github.com/microsoft/generative-ai-for-beginners).
Compare sua configuração com a tabela e as definições do trabalho limitado na
lição 19

## . A referência inclui verificações locais das solicitações

e um fluxo de trabalho opcional e protegido do Azure. Um algoritmo vencedor ou
[uma previsão diferente não é, por si só, um erro.](../19-Azure/README.md)Em vez disso, verifique se o alvo e os
recursos estão corretos, se o conjunto de teste foi mantido separado,
se as métricas são finitas, se a linhagem foi registrada e se a limpeza foi verificada. A cota ausente

ou uma execução de treinamento malsucedida devem ser documentadas com honestidade./Verificação de conhecimentos
Por que uma medição de acompanhamento deve ser excluída de uma previsão de linha de base?
Por que uma AUC alta de validação não demonstra utilidade clínica?

## Resumo do capítulo

1. Você relacionou as decisões sobre o conjunto de dados ao fluxo de trabalho do AutoML do Studio e aprendeu a
2. distinguir um pequeno experimento educacional de um sistema operacional. Na

## próxima lição, você expressará essas mesmas decisões usando o SDK v2 compatível.

Questionário pós-aula
Revisão e estudo individual
Fontes consultadas em 11 de dezembro de 2026:

[Configurar o AutoML](https://ff-quizzes.netlify.app/en/ds/quiz/35)

## Pontos de extremidade gerenciados do MLflow e formato de entrada

Autenticar pontos de extremidade online

- [Conjunto de dados do UCI e atribuição](https://learn.microsoft.com/azure/machine-learning/how-to-configure-auto-train?view=azureml-api-2).
- [As capturas de tela antigas do repositório são ilustrações históricas, não evidências](https://learn.microsoft.com/azure/machine-learning/how-to-deploy-mlflow-models-online-endpoints?view=azureml-api-2).
- [do comportamento atual da interface. Não há indicação de descontinuação do Azure Container Instances;](https://learn.microsoft.com/azure/machine-learning/how-to-authenticate-online-endpoint?view=azureml-api-2).
- [este curso agora opta por pontos de extremidade gerenciados autenticados.](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records).

O Azure Container Instances não está sendo descontinuado;
este curso agora opta por pontos de extremidade gerenciados autenticados.
este curso agora opta por pontos de extremidade gerenciados autenticados.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->