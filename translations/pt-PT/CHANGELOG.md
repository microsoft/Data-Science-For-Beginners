# Registo de alterações

Este registo de alterações documenta as alterações ao currículo de inglês destinadas aos alunos e
as verificações utilizadas para o manter. Se estiver a regressar ao curso, comece pela entrada
mais recente.

Para encontrar um percurso pelas lições, consulte o [guia de estudo](study_guide.md).
Para obter comandos reproduzíveis e conhecer os limites de cada verificação, consulte
[VALIDATION.md](VALIDATION.md). Uma entrada ainda não publicada não significa que as
alterações já tenham sido integradas ou implementadas.

## Ainda não publicado

As dúvidas sobre o curso e a configuração passam a ser colocadas no
[canal dedicado do Discord](https://aka.ms/foundry/discord).
Os erros reproduzíveis e os pedidos de funcionalidades continuam a ser apresentados no GitHub Issues, e os relatórios de segurança
continuam a ser privados, conforme descrito em `SECURITY.md`.

Estas correções de acompanhamento do Studio e notas de validação não foram incluídas
na atualização integrada abaixo.

### Acompanhamento do Studio

- **Disposição do PDF**: Foram adicionadas margens laterais e os títulos foram mantidos junto do conteúdo
  seguinte para melhorar a legibilidade do curso exportado.
- **Instruções de início de sessão no Studio**: Foram adicionadas instruções e verificações para iniciar sessão num navegador completo, confirmando
  que o Studio utiliza a conta aprovada, em vez de presumir que partilha a identidade da CLI
  .
- **Validação de evidências de disponibilização**: Um acompanhamento corrigido em ambiente real confirmou pedidos válidos
  e malformados através do SDK e de HTTPS autenticado, tendo também confirmado a limpeza delimitada. As evidências da interface do Studio continuam separadas destas
  verificações de disponibilização em ambiente real e das regressões de tratamento de erros offline.
  As verificações de disponibilização em ambiente real são distintas das evidências da interface do Studio e das regressões offline de tratamento de erros.
- **Carregamento de dados no Studio**: Foram corrigidas as instruções exclusivas para CSV para o
  assistente (mltable) atual. Carregue apenas a pasta de treino preparada que contém
  o CSV e as respetivas `MLTable` instruções de leitura; mantenha os dados de validação localmente.
- **Esquema da variável-alvo de classificação**: O auxiliar de preparação passa agora a
  converter explicitamente `DEATH_EVENT` num inteiro nas instruções do MLTable. O Studio
  rejeitou os rótulos decimais inferidos, apesar de os valores serem 0 e 1.
  A correção preserva os bytes do CSV e a divisão dos dados retidos; os recursos existentes
  precisam de uma nova versão, em vez de se substituírem os ficheiros subjacentes. O Studio confirmou
  a variável-alvo Integer corrigida. O tutorial também volta a selecionar os recursos atualizados
  e a verificar novamente as partições de validação após alterar a seleção de dados.
- **Limites das tarefas do Studio**: Foi documentado o tempo limite mínimo de 15 minutos da avaliação de interface
  e o controlo de stacking separado. As avaliações de cinco minutos do SDK e a
  desativação explícita de ambos os métodos de ensemble constituem um perfil diferente;
  nem os tempos limite de pesquisa nem um cluster sem tempo mínimo garantem um limite de gastos.
- **Inspeção dos resultados no Studio**: As evidências limitadas à navegação foram substituídas por um
  experimento concluído e submetido pelo navegador, interpretação da matriz de confusão,
  inspeção do tempo de execução do MLflow e registo do modelo. As instruções de implementação avançada
  distinguem agora o suporte a pontuação personalizada do Entra/da disponibilidade
  de uma versão exata de ambiente selecionado; uma versão não listada requer a
  alternativa explícita do SDK, não um ambiente de execução mais recente que não tenha sido revisto.
- **Evidências de disponibilização no Studio**: O modelo treinado no Studio foi verificado através do SDK
  e de HTTPS autenticado com pedidos válidos e malformados. O painel
  Test do navegador apresentou antes um erro de rede; o tutorial regista este percurso da interface ainda por resolver,
  sem afirmar que as verificações do serviço comprovam a inferência no navegador
  ou sugerir uma autenticação mais fraca.

## 2026-12-11

A atualização em inglês foi integrada em
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Mantém a estrutura existente de 20 lições e o percurso clássico do Azure Machine Learning,
ao mesmo tempo que atualiza exemplos, explicações e validação.

As traduções e as secções de tradução geradas não fazem parte desta atualização.
Os exercícios existentes para os alunos continuam a ser exercícios: os TODO intencionais não são preenchidos
apenas para fazer passar as verificações automatizadas.

### Adicionado

- **Um guia de estudo para principiantes**: Um percurso de dez semanas, pontos de controlo por lição, exemplos progressivos de
  Python, explicações dos exercícios e cursos opcionais de continuação para principiantes da Microsoft.
  Cursos de continuação para principiantes da Microsoft, opcionais.
- **Cobertura de validação explícita**: Os inventários distinguem referências executáveis,
  configurações de exercícios, modelos iniciais vazios e percursos separados de R/Cloud.
  A execução dos notebooks utiliza kernels novos e grava os resultados fora da cópia de trabalho.
  Os resultados são gravados fora da cópia de trabalho.
- **Verificações de regressão**: Os testes abrangem scripts introdutórios, ficheiros SQL locais de teste,
  estatística, preparação com pandas, cálculos em R, gráficos, questionários, percursos no navegador,
  comportamento de grafos, geração de PDFs e contratos offline do SDK do Azure.
- **Controlos de qualidade de Markdown e dos fluxos de trabalho**: As verificações exclusivas para inglês abrangem a estrutura dos documentos
  e as referências locais. As verificações de PR também validam os contratos e a sintaxe dos fluxos de trabalho,
  bem como a limpeza do navegador em caso de falha.
- **Verificações com um motor de folhas de cálculo real**: Cópias descartáveis de livros
  são recalculadas e os respetivos gráficos são apresentados num perfil de CI Linux; os casos com entradas alteradas
  detetam resultados de fórmulas desatualizados e séries de gráficos obsoletas.
- **Validação NoSQL opcional**: Um perfil e um executor separados do SDK Cosmos verificam
  as importações, consultas e casos de rejeição da lição. As PR executam apenas as verificações de isolamento
  do ficheiro de teste offline;/os testes em ambiente real requerem um destino dedicado autorizado
  e uma responsabilidade explícita pela limpeza.
- **Perfis reproduzíveis**: As verificações em Linux e Windows abrangem Python 3.12, 3.13
  e a versão exata 3.13.5 utilizada no ensino, com uma verificação separada de compatibilidade com pandas 3.
  A versão exata mais antiga não é uma recomendação para
  evitar as atualizações de segurança atuais.

### Alterado

- **Lições clássicas de Azure ML**: O fluxo de trabalho obsoleto do SDK v1 foi substituído por
  clientes do SDK v2, entradas de dados com versões, tarefas AutoML com limites e contratos de pontos finais autenticados.
  As permissões na cloud, as quotas, os limites de tempo de execução e a
  limpeza foram explicitados.
- **Orientações de aprendizagem**: As instruções de configuração, resolução de problemas e para professores foram atualizadas,
  incluindo a ausência de um Dev Container incluído no repositório,
  o comportamento atual do desenvolvimento de questionários e as necessidades de rede do Docsify.
- **Contexto das ferramentas e dos serviços**: Os recursos históricos e os serviços descontinuados foram distinguidos
  dos percursos de aprendizagem suportados. Os materiais relacionados com IA generativa
  são uma continuação opcional, não um substituto da aprendizagem clássica de ML.
- **Orientações para os responsáveis pela manutenção**: Atualizadas `AGENTS.md` para descrever os ambientes reais,
  os limites do conteúdo exclusivo em inglês, os inventários de origem e as responsabilidades de validação.
  Responsabilidades de validação.

### Corrigido

- **Análise e preparação**: Foram corrigidas as explicações estatísticas, os exemplos SQL,
  a agregação com pandas, o comportamento de imputação/e o tratamento de datas, bem como os
  percursos que dependiam do diretório de início do terminal. A imputação pela média
  explica agora corretamente as médias por coluna e as colunas totalmente vazias.
- **Interpretação dos dados**: Foram distinguidas as contagens de espécies da densidade populacional,
  a categoria Quase Ameaçada das categorias ameaçadas, a associação da
  causalidade e o sentimento expresso no texto das evidências sobre o estado mental de uma pessoa.
- **Visualização e questionários**: Foram corrigidas as ligações do grafo de referência,
  a interpretação dos gráficos e as chaves de resposta em inglês ambíguas ou incorretas,
  preservando os identificadores dos questionários e o estado inicial intencional.
- **Distribuição**: A configuração de encaminhamento obsoleta do Static Web Apps foi substituída,
  o resultado dos questionários acompanhado no repositório foi reconstruído e as verificações de ligações em PDFs foram/reforçadas.
- **Inventário de origem**: Os diretórios gerados foram excluídos `artifacts` para que os resultados de validação locais
  não sejam confundidos com o conteúdo de origem do currículo.
- **Contratos de disponibilização**: Foi adicionado um adaptador de pontuação compatível com a assinatura do modelo,
  respostas estruturadas a pedidos inválidos, metadados verificados dos artefactos do modelo
  e limites de espera para operações do Azure. As evidências em ambiente real continuam separadas
  das regressões offline de tratamento de erros.

### Consolidação e base de segurança

- **Pré-requisito de segurança**: Este trabalho inclui a atualização de segurança anterior
  em [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  incluindo a substituição `css-what` de override. Essa atualização é um pré-requisito, não uma nova
  correção de segurança introduzida por este registo de alterações.
- **Segurança das dependências de Markdown**: A dependência matemática do validador foi limitada à
  versão corrigida KaTeX 0.18.2 e foram adicionadas verificações de regressão para definições de confiança herdadas,
  sem alterar o perfil de compatibilidade existente do frontend.
- **Uma única PR de atualização**: Foram selecionadas melhorias complementares de
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  e incorporadas em #877. A duplicada foi encerrada, preservando o respetivo ramo e
  histórico.
- **Correções de contribuidores mantidas**: A intenção útil de
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  por @kmsudhir e
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  por @aman7052 está contemplada na atualização consolidada, incluindo a
  explicação da média por coluna. Estas PR foram encerradas como substituídas após
  análise e confirmação, com os respetivos ramos preservados.

### Limites da validação

- **As verificações locais e os serviços em ambiente real são diferentes**: Uma compilação bem-sucedida ou um teste
  offline do SDK não comprova as permissões do Azure, o registo do modelo,
  a inferência implementada nem a interface atual do Studio.
- **O comportamento das folhas de cálculo e do navegador tem de ser executado**: A estrutura do livro
  não comprova o recálculo, e uma página em branco apresentada com êxito no navegador não comprova
  que os percursos e as interações do curso funcionam.
- **As evidências dizem respeito a uma revisão**: Registe os comandos exatos, as versões do software,
  os resultados e as verificações por resolver para a confirmação testada. Utilize as
  evidências atuais da PR, em vez de considerar uma execução bem-sucedida anterior como prova
  de alterações posteriores.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->