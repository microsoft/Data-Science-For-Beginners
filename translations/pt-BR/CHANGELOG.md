# Registro de alterações

Este registro documenta as mudanças voltadas aos alunos no currículo de inglês e
nas verificações usadas para mantê-lo. Comece pela entrada mais recente se estiver
retornando ao curso.

Para um percurso pelas aulas, use o [guia de estudos](study_guide.md).
Para comandos reproduzíveis e os limites de cada verificação, use
[VALIDATION.md](VALIDATION.md). Uma entrada ainda não lançada não significa que as
mudanças já tenham sido mescladas ou implantadas.

## Ainda não lançado

As dúvidas sobre o curso e a configuração agora devem ser direcionadas ao
[canal dedicado do Discord](https://aka.ms/foundry/discord).
Bugs reproduzíveis e solicitações de recursos continuam no GitHub Issues, e os relatos de segurança
continuam privados, conforme descrito em `SECURITY.md`.

Estas correções posteriores no Studio e notas de validação não foram incluídas na
atualização mesclada abaixo.

### Acompanhamento do Studio

- **Layout do PDF**: Foram adicionadas margens laterais e os títulos foram mantidos junto ao conteúdo
  seguinte para melhorar a legibilidade no curso exportado.
- **Orientações de acesso ao Studio**: Foram adicionadas orientações e verificações para entrar usando o navegador em tela cheia
  e garantir que o Studio use a conta aprovada, sem presumir que ela compartilhe a identidade da CLI.
  identidade.
- **Evidências de validação da disponibilização**: Um acompanhamento corrigido em ambiente ativo confirmou solicitações válidas
  e malformadas tanto pelo SDK quanto por HTTPS autenticado, com a limpeza de escopo verificada. As evidências da interface do Studio continuam separadas dessas
  verificações de disponibilização em ambiente ativo e das regressões offline de tratamento de erros.
  verificações de disponibilização em ambiente ativo e das regressões offline de tratamento de erros.
- **Upload de dados no Studio**: As instruções, que eram apenas para CSV, foram corrigidas para o assistente atual de
  Tabela (mltable) . Faça upload somente da pasta de treinamento preparada, que contém
  o CSV e suas `MLTable` instruções de leitura; mantenha os dados de holdout localmente.
- **Esquema do alvo de classificação**: Agora, o auxiliar de preparação converte explicitamente
  para `DEATH_EVENT` um inteiro nas instruções da MLTable. O Studio
  rejeitou rótulos decimais inferidos, embora seus valores fossem 0 e 1.
  A correção preserva os bytes do CSV e a divisão de holdout; os recursos existentes
  precisam de uma nova versão, em vez de arquivos de suporte sobrescritos. O Studio confirmou
  o alvo Integer corrigido. O passo a passo também seleciona novamente os recursos atualizados
  e verifica de novo as divisões de validação após alterar a seleção de dados.
- **Limites de trabalhos no Studio**: Foram documentados o tempo limite mínimo de avaliação de 15 minutos da interface
  e seu controle separado de stacking. As avaliações de cinco minutos do SDK e a
  desativação explícita de ambos os métodos de ensemble correspondem a um perfil diferente;
  nem os tempos limite de busca nem um cluster com mínimo zero garantem um limite de gastos.
- **Inspeção dos resultados no Studio**: As evidências limitadas à navegação foram substituídas por um
  experimento concluído e enviado pelo navegador, interpretação da matriz de confusão,
  inspeção do runtime do MLflow e registro do modelo. As instruções avançadas de implantação
  agora diferenciam o suporte a pontuação personalizada do Entra/da disponibilidade
  de uma versão exata do ambiente selecionado; uma versão não listada exige o
  fallback explícito do SDK, não um runtime mais novo que não tenha sido revisado.
- **Evidências de disponibilização no Studio**: O modelo treinado no Studio foi verificado pelo SDK
  e por HTTPS autenticado com solicitações válidas e malformadas. O painel
  Test do navegador exibiu um erro de rede; o passo a passo registra esse
  caminho não resolvido da interface, sem afirmar que as verificações do serviço comprovam a
  inferência no navegador ou sugerir uma autenticação mais fraca.

## 2026-12-11

A atualização em inglês foi mesclada em
[#877](https://github.com/microsoft/Data-Science-For-Beginners/pull/877).
Ela mantém a estrutura existente de 20 aulas e a trilha clássica do Azure Machine Learning,
atualizando exemplos, explicações e validação.

As traduções e as seções de tradução geradas não fazem parte desta atualização.
Os exercícios existentes para alunos continuam sendo exercícios: TODOs intencionais não são preenchidos
apenas para fazer as verificações automatizadas passarem.

### Adicionado

- **Guia de estudos para iniciantes**: Um percurso de dez semanas, pontos de verificação por aula, exemplos progressivos de
  Python, explicações dos exercícios e cursos opcionais de continuidade para iniciantes da
  Microsoft.
- **Cobertura explícita de validação**: Os inventários diferenciam referências executáveis,
  configurações de exercícios, modelos iniciais vazios e caminhos separados de/R e nuvem.
  A execução de notebooks usa kernels novos e grava os resultados fora do
  checkout.
- **Verificações de regressão**: Os testes abrangem scripts introdutórios, fixtures locais de SQL,
  estatística, preparação com pandas, cálculos em R, gráficos, questionários, rotas do navegador,
  comportamento de grafos, entrega de PDF e contratos offline do Azure SDK.
- **Verificações de qualidade de Markdown e workflows**: As verificações que abrangem somente inglês cobrem a estrutura dos documentos
  e referências locais. As verificações de PR também validam os contratos e a sintaxe dos workflows,
  além da limpeza do navegador em caso de falha.
- **Verificações com mecanismos reais de planilhas**: Cópias descartáveis de pastas de trabalho são
  recalculadas e seus gráficos são renderizados em um perfil de CI do Linux; casos com entradas
  alteradas detectam resultados de fórmulas desatualizados e séries de gráficos.
- **Validação opcional de NoSQL**: Um perfil e executor separados do Cosmos SDK verificam
  as importações, consultas e casos de rejeição da aula. Os PRs executam apenas as verificações de isolamento do
  fixture/offline; os testes ativos exigem um destino dedicado e autorizado
  e uma responsabilidade explícita pela limpeza.
- **Perfis reproduzíveis**: As verificações no Linux e no Windows abrangem Python 3.12, 3.13
  e a base didática exata 3.13.5, além de uma verificação separada de compatibilidade com pandas 3.
  A base exata mais antiga não é uma recomendação para
  evitar as atualizações de segurança atuais.

### Alterado

- **Aulas clássicas de Azure ML**: O fluxo de trabalho obsoleto do SDK v1 foi substituído por
  clientes do SDK v2, entradas de dados com versão, trabalhos de AutoML com limites e contratos de endpoint autenticados. As permissões na nuvem, os limites de cota, os limites de runtime e a
  limpeza foram mantidos explícitos.
  limpeza foi mantida explícita.
- **Orientações de aprendizagem**: Instruções de configuração, solução de problemas e para professores foram atualizadas,
  incluindo a ausência de um Dev Container versionado no repositório,
  o comportamento atual do desenvolvimento de questionários e as necessidades de rede do Docsify.
- **Contexto de ferramentas e serviços**: Recursos históricos e serviços descontinuados foram diferenciados
  dos caminhos de aprendizagem com suporte. O material relacionado à IA generativa
  é uma continuação opcional, não um substituto para o ML clássico.
- **Orientações para mantenedores**: Atualizadas `AGENTS.md` para descrever os
  ambientes reais, os limites de conteúdo somente em inglês, os inventários de origem e as responsabilidades de validação.
  e as responsabilidades de validação.

### Corrigido

- **Análise e preparação**: Foram corrigidas explicações estatísticas, exemplos de SQL,
  agregação com pandas,/comportamento de imputação, tratamento de datas e
  caminhos que dependiam do diretório inicial do terminal. A imputação pela média
  agora explica corretamente as médias por coluna e as colunas totalmente ausentes.
- **Interpretação dos dados**: Foram diferenciadas as contagens de espécies da densidade populacional,
  as categorias Quase Ameaçada das categorias ameaçadas, associação de
  causalidade e sentimento em textos de evidências sobre o estado mental de uma pessoa.
- **Visualizações e questionários**: Foram corrigidas as conexões do grafo de referências,
  a interpretação de gráficos e gabaritos de respostas em inglês ambíguos ou incorretos, preservando
  os identificadores dos questionários e o estado inicial intencional.
- **Entrega**: A configuração de roteamento obsoleta do Static Web Apps foi substituída,
  a saída versionada dos questionários foi recriada e as verificações de links do PDF/foram reforçadas.
- **Inventário de fontes**: Diretórios gerados foram excluídos `artifacts` para que a saída de validação local
  não seja confundida com o conteúdo-fonte do currículo.
- **Contratos de disponibilização**: Foram adicionados um adaptador de pontuação que reconhece a assinatura do modelo,
  respostas estruturadas para solicitações inválidas, metadados verificados dos artefatos do modelo
  e limites de espera para operações do Azure. As evidências em ambiente ativo continuam separadas
  das regressões offline de tratamento de erros.

### Base de segurança e consolidação

- **Pré-requisito de segurança**: Este trabalho inclui a atualização de segurança anterior
  em [#876](https://github.com/microsoft/Data-Science-For-Beginners/pull/876),
  incluindo a `css-what` substituição. Essa atualização é um pré-requisito, não uma nova
  correção de segurança introduzida por este registro de alterações.
- **Segurança das dependências de Markdown**: A dependência matemática do validador foi limitada a
  KaTeX 0.18.2 com correções, e foram adicionadas verificações de regressão para configurações de confiança herdadas,
  sem alterar o perfil de compatibilidade existente do frontend.
- **Um único PR de atualização**: Melhorias complementares selecionadas de
  [#878](https://github.com/microsoft/Data-Science-For-Beginners/pull/878)
  foram incorporadas ao #877. A duplicata foi fechada, mantendo seu branch e
  histórico preservados.
- **Correções de contribuidores mantidas**: A intenção útil de
  [#840](https://github.com/microsoft/Data-Science-For-Beginners/pull/840)
  de @kmsudhir e
  [#842](https://github.com/microsoft/Data-Science-For-Beginners/pull/842) /
  [#843](https://github.com/microsoft/Data-Science-For-Beginners/pull/843)
  de @aman7052 está contemplada na atualização consolidada, incluindo a
  explicação da média por coluna. Esses PRs foram fechados como substituídos após
  análise e confirmação, com seus branches preservados.

### Limites da validação

- **As verificações locais e os serviços ativos são diferentes**: Uma compilação aprovada ou um teste
  offline do SDK não comprova permissões do Azure, registro de modelos,
  inferência implantada nem a interface atual do Studio.
- **O comportamento de planilhas e navegadores exige execução**: A estrutura da pasta de trabalho
  não comprova o recálculo, e uma página em branco carregada com sucesso no navegador não comprova
  que as rotas e interações do curso funcionem.
- **As evidências correspondem a uma revisão**: Registre os comandos exatos, as versões do software,
  os resultados e as verificações não resolvidas para o commit testado. Use as
  evidências atuais do PR, em vez de considerar uma execução verde antiga como prova
  para edições posteriores.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->