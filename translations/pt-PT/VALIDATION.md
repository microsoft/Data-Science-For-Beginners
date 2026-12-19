# Validar o curso em inglês

O curso inclui exemplos de referência executáveis, exercícios deliberadamente incompletos para os alunos
e atividades que requerem um browser, uma folha de cálculo, R ou uma conta Azure.
Estes requerem verificações diferentes. Uma importação Python ou compilação JavaScript bem-sucedida não
prova que todas as aulas funcionam.

Siga primeiro [INSTALLATION.md](INSTALLATION.md) . Utilize um ambiente Python isolado
e o perfil de dependências incluído no repositório. O perfil local é separado do perfil do SDK do
[Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
A vertente de cloud continua a ser aprendizagem automática clássica com dados tabulares no Azure ML Studio
e no SDK v2, não uma migração para outra plataforma de IA.

## Âmbito exclusivo do inglês

`scripts/english-manifest.json` identifica as aulas e os materiais de origem
em inglês. `scripts/python-assets.json` classifica os notebooks por função e requisitos de execução. Inclua o catálogo de questionários em inglês criado pelos autores, abaixo de
; exclua todos os catálogos noutras línguas,
`quiz-app/src/assets/translations/en`a árvore de traduções aninhada na raiz e todos os
diretórios/de traduções aninhados, bem como os `translated_images`.
diretórios gerados `artifacts` são excluídos para que os resultados da validação local não sejam
contabilizados como conteúdo curricular.

Não preencha os TODO dos alunos apenas para obter uma execução bem-sucedida. Não corrija o
formulário HTML deliberadamente imperfeito do trabalho de preparação como se fosse a
solução de referência. Não modifique secções de tradução geradas nos ficheiros da raiz.
Ao adicionar um recurso em inglês, atualize o respetivo inventário e as verificações de aceitação.

## Exemplos Python locais

A partir da raiz do repositório:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Os testes de exemplo iniciam os scripts a partir da raiz do repositório, do respetivo diretório
e de um diretório não relacionado; verificam resultados relevantes e seis ficheiros PNG
reais. Também abrangem a saída redirecionada no Windows e os modos
interativo/e não interativo. Os ficheiros gerados permanecem num diretório temporário.

O perfil fixado foi resolvido no Windows/com Python 3.13; as dependências exclusivas do Windows
são assinaladas como tal. A CI instala-o em ambientes Linux e Windows novos
para a versão de referência pedagógica exata CPython 3.13.5 e as versões de manutenção atuais 3.12/e 3.13.
A versão de referência mais antiga não é uma recomendação de atualização de segurança; consulte
[INSTALLATION.md](INSTALLATION.md). Registe a versão real do interpretador e o
resultado de cada tarefa, em vez de deduzir a compatibilidade com base numa execução local diferente.
`requirements.in` documenta os intervalos das dependências diretas; os responsáveis pela manutenção devem resolver
e testar as alterações deliberadamente, em vez de remover a fixação de todo o ambiente para corrigir
um pacote. Este perfil pedagógico fixa o pandas 2.3. Uma tarefa Linux separada de compatibilidade com/CPython 3.13.5
atualiza apenas o pandas para a versão 3.x atual e executa as mesmas verificações sem alterar o ficheiro de bloqueio pedagógico. Registe separadamente a
versão real do pandas e o resultado dessa tarefa.
versão real do pandas e o resultado dessa tarefa.

## Notebooks com kernel novo

Comece por validar a estrutura e indicar a função de cada recurso:

```console
python scripts/validate_notebooks.py
```

Execute os notebooks locais de referência Python revistos:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Utilize `--only <path-fragment>` para uma nova execução mais direcionada. O executor utiliza o kernel deste interpretador,
não um kernel Jupyter instalado arbitrariamente pelo utilizador. Copia os recursos auxiliares para um diretório temporário, executa a partir da localização declarada em cada notebook,
limita o tempo de execução das células e escreve os notebooks executados, além dos
fora da árvore de trabalho. Nunca escreve resultados de execução nas fontes das aulas. `notebook-results.json`
fora da árvore de trabalho. Nunca escreve resultados de execução nas fontes das aulas.

Erros inesperados fazem a execução falhar. A exceção pedagógica deliberada da aula de preparação de dados é identificada pela célula e pelo tipo de exceção; não é autorização
para permitir todos os erros. As células de shell de instalação são rejeitadas no percurso de execução local. Instale as dependências antes de executar a análise.
As células de shell de instalação são rejeitadas no percurso de execução local. Instale as dependências antes de executar a análise./de execução local. Instale as dependências antes de executar a análise.
Instale as dependências antes de executar a análise.

Registe **aprovado**, **reprovado**, **bloqueado**, **exercício intencional**, ou
**verificação estrutural aprovada** com exatidão. Uma verificação estrutural aprovada não é prova de execução.
As entradas de notebooks de cloud e R permanecem bloqueadas no executor Python até serem realizadas as respetivas verificações separadas.
As entradas de notebooks de cloud e R permanecem bloqueadas no executor Python até serem realizadas as respetivas verificações separadas. `--require-all` devolve uma falha se uma entrada de referência continuar bloqueada; o comando local habitual testa deliberadamente apenas o âmbito local declarado.
devolve uma falha se uma entrada de referência continuar bloqueada; o comando local habitual testa deliberadamente apenas o âmbito local declarado.
declarado.

## Gráficos, R, bases de dados e trabalhos

Depois de executar um notebook de gráficos, inspecione os gráficos, além do respetivo estado de saída:
as unidades, os rótulos, a agregação, as legendas, os avisos sobre grupos esparsos e as conclusões têm de
ser coerentes com os dados. Uma imagem não vazia, por si só, não permite concluir que um gráfico está correto.

Siga o [guia de R em inglês](3-Data-Visualization/R/README.md) num ambiente R
real. Os resultados Python e as imagens antigas não validam o código R. Execute
os exemplos que não requerem instalação com `Rscript --vanilla`e, em seguida, inspecione os gráficos gerados.

Valide os exemplos SQL com dados de teste locais novos e a base de dados de aeroportos fornecida,
incluindo as contagens de junções esperadas. Os exercícios de folha de cálculo requerem uma aplicação de folhas de cálculo
real ou um motor de cálculo compatível; a integridade do ZIP não comprova que as fórmulas ou os gráficos estejam corretos. Não ative macros de livros
para inspecionar uma aula de fórmulas. Siga a grelha de avaliação de cada trabalho para a análise aberta,
em vez de exigir conclusões idênticas dos alunos.
em vez de exigir conclusões idênticas dos alunos.

### Recalcular e apresentar folhas de cálculo

A verificação repetível de folhas de cálculo requer o LibreOffice Calc e as ferramentas
Poppler (`pdftotext` e `pdftoppm`). Utiliza cópias descartáveis do livro de cálculo financeiro da aula 6 e do livro de comunicação da aula 16:
do livro de cálculo financeiro da aula 6 e do livro de comunicação da aula 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

O executor remove os resultados de fórmulas em cache, pede ao Calc que volte a calcular e verifica
os cálculos do lucro bruto e das médias. Altera os valores de entrada em cópias separadas
para verificar se as fórmulas e as séries dos gráficos são atualizadas. Também converte os
gráficos de comunicação para PDF e PNG e verifica os rótulos esperados dos gráficos.
Os relatórios e os livros de cálculo descartáveis são guardados em
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; os hashes dos livros de cálculo de origem
têm de permanecer inalterados.

A ausência do motor devolve o código de saída 2 e é **bloqueada**, e não aprovada. Uma execução bem-sucedida do Calc sem interface gráfica comprova o cálculo e a apresentação compatíveis, não o comportamento da interface do Microsoft
Excel. Registe uma demonstração separada no Excel para introduzir fórmulas,
alterar dados de gráficos e observar os valores e rótulos resultantes.
alterar dados de gráficos e observar os valores e rótulos resultantes.

### Cosmos DB para NoSQL

O perfil opcional do Cosmos é separado do ambiente Python local:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Estes testes unitários verificam os dados de teste, as restrições dos endpoints, a responsabilidade pela limpeza e o tratamento de erros, sem ligação a um serviço. Não demonstram que um
Emulator ou uma conta Azure funciona.
Emulator ou uma conta Azure funciona.

Para um Emulator local existente, defina `COSMOS_KEY` em privado e confie no respetivo
certificado através de `COSMOS_CA_BUNDLE` quando necessário. Não desative a
verificação TLS. O endpoint predefinido é `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

Os testes em Azure ativo também requerem uma
`dsbeg-validate-*` conta explicitamente autorizada e dedicada, uma `dsbeg-validation-*` base de dados e `Persons` e
`Tweets` contentores com a chave de partição `/id`. Crie-os através das APIs de gestão,
utilize permissões mínimas e delimitadas para o plano de dados e defina `COSMOS_ENDPOINT`
em privado para o endpoint HTTPS dessa conta. Substitua os marcadores de posição abaixo
pela subscrição e base de dados de teste verificadas:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

O executor verifica seis pessoas, quatro pessoas com menos de 40 anos, dez tweets e seis
correspondências de Microsoft que diferenciam maiúsculas de minúsculas. Exige HTTP 409 para um item duplicado
e HTTP 400 para uma consulta malformada, e verifica que os ficheiros de dados de teste
não foram alterados. Os relatórios não incluem credenciais nem texto bruto de erros do fornecedor.

O auxiliar de cloud não aprovisiona nem elimina a conta/e a base de dados preparadas:
o proprietário autorizado do grupo de recursos tem de remover esses recursos de teste e verificar
a limpeza, mesmo em caso de falha. O percurso do Emulator local remove apenas a sua própria
base de dados temporária. A ausência de dependências ou de opções de ativação é **bloqueada**, e não
aprovada. A validação do SDK NoSQL ativo não constitui validação da interface do Emulator.

## Questionários em inglês, site e PDF

Instale as dependências da raiz e dos questionários a partir dos respetivos ficheiros de bloqueio:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Utilize os comandos de validação em inglês indicados na raiz para `package.json` o
catálogo, as ligações locais e as verificações no browser. Execute as verificações de lint/de compilação e de comportamento do grafo
nos diretórios de solução inicial da aula 13. É intencional que um projeto inicial não tenha ligações/antes de o exercício ser concluído; já não é intencional que uma solução de referência atribua
uma ligação ao caráter errado.
uma ligação ao caráter errado.

Para alterações a Markdown, execute:

```console
npm run test:markdown
npm run validate:markdown
```

A verificação de qualidade utiliza o inventário em inglês e inclui também a raiz
`AGENTS.md`. Verifica a estrutura dos títulos, blocos de código rotulados e fechados,
colunas de tabelas, espaçamento necessário para blocos legíveis, ligações vazias e destinos
locais,/âncoras. Os blocos de tradução gerados são excluídos sem alterar os números de linha indicados
para as fontes. Continua a ser necessária uma revisão humana do significado de uma explicação, de uma descrição acessível de um gráfico ou de uma afirmação
científica; um verificador estático não consegue determinar a exatidão dos factos.
científica; um verificador estático não consegue determinar a exatidão dos factos.

O conjunto de testes introdutórios de Python também executa os três exemplos revistos
em `study_guide.md` separadamente e verifica os respetivos cálculos e comportamento com entradas
vazias. Não executa comandos de shell arbitrários copiados de Markdown.

A aceitação no browser inclui os primeiros e últimos questionários em inglês, IDs inválidos,
pontuação,/conclusão, recarregamento direto e a base de implementação documentada. As verificações do site incluem a navegação e imagens locais representativas. Preserve o comportamento noutras línguas
sem editar o conteúdo gerado correspondente.
sem editar o conteúdo gerado correspondente.

A aceitação do PDF tem de verificar o conjunto completo de 20 capítulos, texto e
imagens representativos e destinos das ligações, não apenas uma `%PDF-` assinatura. As ligações num
PDF distribuído não podem expor o caminho local da árvore de trabalho de um programador. Os PDFs gerados e as compilações de teste isoladas
não são alterações às fontes; não os submeta. O ficheiro existente sob controlo de versões
`quiz-app/dist` é uma exceção deliberada: volte a gerá-lo a partir da fonte final
com `npm --prefix quiz-app run build`e nunca copie um pacote de outra ramificação.

## Verificação ativa do Azure Machine Learning

Execute os [testes offline da aula 19](5-Data-Science-In-Cloud/19-Azure/README.md)
antes de pedir uma tarefa de cloud. Criam entidades reais do SDK sem acesso à rede
e validam o esquema de origem, a divisão determinística e os dados de pontuação.
Não **comprovam** as permissões do Azure, o treino, o registo do modelo ou a inferência.

Para a aceitação em produção, escolha explicitamente a subscrição, o espaço de trabalho,/o grupo
de recursos e a região; em seguida, verifique as permissões, a quota, a disponibilidade do SKU e um orçamento.
Utilize uma execução de teste única e identificada; zero nós de treino como mínimo e um como máximo;
ensaios e tempo de execução do AutoML limitados; inferência HTTPS autenticada opcional e de curta duração.
Nunca reutilize o endpoint de outra pessoa nem enfraqueça as políticas da organização para fazer passar um
teste.

Registe os hashes de origem e derivados, as versões dos dados,/do modelo,/do ambiente e os IDs das tarefas/pai e filho,
métricas de avaliação finitas, o formato da resposta de pontuação e o comportamento esperado para
entradas malformadas. As previsões não são rótulos garantidos nem aconselhamento clínico. Teste
separadamente o fluxo atual do Studio e a orquestração do SDK.

O adaptador de pontuação da aula é executado num ambiente remoto revisto e versionado,
não no ambiente local do SDK. Verifique previsões válidas e um pedido malformado
face ao adaptador realmente implementado. A rejeição esperada é HTTP 400/422,
ou HTTP 424, com o cabeçalho de erro do modelo a identificar o erro 400/ou 422. Uma falha de autenticação,
uma exceção de análise sintática do SDK ou um HTTP 404 após a remoção não comprovam que
o contrato de entrada funciona. Capture a resposta antes da limpeza e registe o hash exato
do código-fonte de pontuação, para que uma correção local posterior não seja confundida com uma validação ativa bem-sucedida.

Cancele as tarefas por concluir, remova apenas os recursos de teste autorizados
e verifique a limpeza. O armazenamento, as imagens e os registos podem continuar a ser cobrados depois de
a computação parar. Elimine um grupo de recursos completo apenas se tiver sido explicitamente dedicado a esta
execução e se a eliminação tiver sido aprovada. Um objetivo de gastos não é um limite de faturação
imposto pelo Azure.

## Automatização dos pedidos de integração

O fluxo de trabalho do currículo em inglês é executado para alterações às aulas em inglês, dados
auxiliares, exemplos, código de distribuição e às próprias verificações. Os caminhos exclusivos de traduções são
excluídos, com inclusão explícita do catálogo de questionários em inglês criado pelos autores.

O fluxo de trabalho verifica Markdown e ligações locais, questionários, comportamento no browser, interações
com grafos, distribuição de PDFs, exemplos Python e notebooks com kernel novo. Tarefas separadas
testam R e os contratos offline do SDK do Azure. A tarefa do SDK instala e
verifica os perfis separados de ML e Cosmos e executa os testes dos dados de teste e de
isolamento do Cosmos sem autenticação. Uma tarefa Linux com bloqueio de dependências/Python 3.13
instala o motor de folhas de cálculo real e conserva as provas de recálculo e de apresentação,
incluindo relatórios de execuções falhadas.

Os testes de contrato do fluxo de trabalho e a verificação de actionlint com checksums fixados verificam a própria automatização.
As Actions utilizam revisões imutáveis, o checkout não persiste credenciais
e as permissões dos pedidos de integração são só de leitura. As execuções normais de pedidos de integração não recebem credenciais do Azure
nem criam recursos de cloud pagos. O Azure ativo e as demonstrações autenticadas no portal
continuam a ser verificações de aceitação autorizadas em separado.

## Provas de conclusão

Registe as versões do interpretador,/do Node,/do R,/do browser,/e do SDK, os comandos exatos, os resultados, as asserções relevantes
e os bloqueios restantes no pedido de integração ou no relatório de validação.
Não submeta credenciais, URLs de pacotes privados, configurações específicas de subscrições,
ruído de notebooks executados nem conjuntos de dados gerados/ou modelos.

Todas as 20 aulas têm de ter um resultado de prática revisto e um estado de validação explícito.
As verificações indisponíveis de R, folhas de cálculo, Studio ou cloud ativo continuam visíveis
como bloqueios para uma afirmação de que o curso está «totalmente funcional», mesmo quando a CI local passa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->