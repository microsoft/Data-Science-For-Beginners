# Validando o curso em inglês

O curso inclui exemplos de referência executáveis, exercícios para estudantes deliberadamente incompletos
e atividades que exigem um navegador, uma planilha, R ou uma conta do Azure.
Esses elementos exigem verificações diferentes. Uma importação bem-sucedida de Python ou uma compilação de JavaScript não
comprova que todas as aulas funcionam.

Siga [INSTALLATION.md](INSTALLATION.md) primeiro. Use um ambiente Python isolado
e o perfil de dependências incluído no repositório. O perfil local é separado do perfil do SDK do
[Azure Machine Learning](../../5-Data-Science-In-Cloud/19-Azure/requirements.txt).
A trilha de nuvem continua sendo aprendizado de máquina clássico com dados tabulares no Azure ML Studio
e no SDK v2, não uma migração para outra plataforma de IA.

## Escopo exclusivo em inglês

`scripts/english-manifest.json` identifica a aula em inglês e os arquivos-fonte de
entrega. `scripts/python-assets.json` classifica os notebooks por função e requisitos de execução. Inclua o catálogo de questionários em inglês criado pelos autores abaixo de
; exclua todos os catálogos em outros idiomas,
`quiz-app/src/assets/translations/en`árvore de tradução
na raiz/e aninhada, e `translated_images`.
os diretórios `artifacts` gerados são excluídos para que os resultados da validação local
não sejam contabilizados como conteúdo-fonte do currículo.

Não preencha os TODOs dos estudantes apenas para obter uma execução bem-sucedida. Não corrija o
formulário HTML deliberadamente defeituoso da tarefa preparatória como se fosse a
solução de referência. Não modifique as seções de tradução geradas nos arquivos da raiz.
Ao adicionar um recurso em inglês, atualize o inventário e os critérios de aceitação.

## Exemplos locais de Python

Na raiz do repositório:

```console
python -m pip install -r requirements.txt
python -m pip check
python -m unittest discover -s scripts -p "test_*.py" -v
```

Os testes de exemplo iniciam scripts a partir da raiz do repositório, do próprio diretório deles
e de um diretório não relacionado; verificam resultados relevantes e seis arquivos PNG
reais. Também abrangem a saída redirecionada do Windows e os modos
interativo/e não interativo do fluxo de trabalho sobre pássaros. Os arquivos gerados permanecem em um diretório temporário.

O perfil fixado foi resolvido no Windows/com Python 3.13; as dependências exclusivas do Windows
são marcadas de acordo. A CI instala o perfil em ambientes Linux e Windows recém-criados
para a linha de base exata de ensino do CPython 3.13.5 e as versões de manutenção atuais do/3.12 e
3.13. A linha de base mais antiga não é uma recomendação de atualização de segurança; consulte
[INSTALLATION.md](INSTALLATION.md). Registre a versão real do interpretador e o
resultado de cada tarefa, em vez de inferir a compatibilidade a partir de outra execução local.
`requirements.in` documenta os intervalos de dependências diretas; os mantenedores devem resolver
e testar as alterações deliberadamente, em vez de remover as restrições de todo o ambiente para corrigir
um pacote. Este perfil de ensino fixa o pandas 2.3. Uma tarefa separada de compatibilidade com Linux/e CPython 3.13.5
atualiza somente o pandas para a versão 3.x atual e executa as mesmas verificações sem alterar o
arquivo de dependências bloqueadas do curso. Informe separadamente a versão real do pandas e o
resultado dessa tarefa.

## Notebooks em kernel novo

Primeiro, valide a estrutura e informe a função de cada recurso:

```console
python scripts/validate_notebooks.py
```

Execute os notebooks de referência locais de Python revisados:

```console
python scripts/validate_notebooks.py --execute --output-dir <absolute-directory-outside-the-repository>
```

Use `--only <path-fragment>` para uma nova execução direcionada. O executor usa o kernel deste interpretador,
não um kernel Jupyter arbitrário instalado pelo usuário. Ele copia os recursos de apoio para um diretório temporário, executa
a partir do local declarado por cada notebook, limita o tempo de execução das células e grava os notebooks executados, além de
em um local externo ao repositório. Ele nunca grava resultados de execução nos arquivos-fonte das aulas. `notebook-results.json`
fora do checkout.

Erros inesperados fazem a execução falhar. A exceção didática deliberada da aula de preparação de dados
é identificada pela célula e pelo tipo de exceção; isso não é permissão
para permitir todos os erros. Células de/shell de instalação são rejeitadas no fluxo de
execução local. Instale as dependências antes de executar a análise.

Informe com precisão **aprovado**, **reprovado**, **bloqueado**, **exercício intencional**, ou
**aprovado estruturalmente** . Uma aprovação estrutural não comprova a execução.
As entradas dos notebooks de nuvem e R permanecem bloqueadas no executor de Python até que seus
critérios separados sejam cumpridos. `--require-all` retorna falha se uma entrada de referência ainda estiver bloqueada; o comando local habitual testa deliberadamente apenas o escopo local declarado.
escopo local declarado.
local declarado.

## Gráficos, R, bancos de dados e tarefas

Após executar um notebook de gráficos, inspecione os gráficos além do status de saída:
unidades, rótulos, agregação, legendas, avisos sobre grupos esparsos e conclusões devem
corresponder aos dados. Uma imagem não vazia, por si só, não comprova que um gráfico está correto.

Siga o [guia de R em inglês](3-Data-Visualization/R/README.md) em um ambiente real de R
. Os resultados do Python e as imagens históricas não validam o código R. Execute
os exemplos que não exigem instalação com `Rscript --vanilla`e, em seguida, inspecione os gráficos gerados.

Valide os exemplos SQL usando novos dados de teste locais e o banco de dados de aeroportos fornecido,
incluindo as quantidades esperadas de junções. Os exercícios de planilha exigem um aplicativo
de planilhas real ou um mecanismo de cálculo compatível; a integridade do ZIP não
comprova que as fórmulas ou os gráficos estão corretos. Não habilite macros da pasta de trabalho apenas
para inspecionar uma aula sobre fórmulas. Siga a rubrica de cada tarefa para analisar
respostas abertas, em vez de exigir conclusões idênticas dos estudantes.

### Recálculo e renderização de planilhas

O critério de verificação reproduzível para planilhas exige a instalação do LibreOffice Calc e das
ferramentas Poppler (`pdftotext` e `pdftoppm`). Ele usa cópias descartáveis da pasta de trabalho financeira da aula 6 e da pasta de trabalho de comunicação da aula 16:
da aula 6 e da aula 16:

```console
python -m unittest discover -s 2-Working-With-Data/tests -p "test_spreadsheets.py" -v
python 2-Working-With-Data/tests/validate_spreadsheets.py
```

O executor remove as respostas de fórmulas armazenadas em cache, solicita que o Calc recalcule e verifica
os cálculos de lucro bruto e média. Ele altera os valores de entrada em cópias separadas
para verificar se as fórmulas e as séries dos gráficos são atualizadas. Também renderiza os
gráficos de comunicação em PDF e PNG e verifica os rótulos esperados.
Os relatórios e as pastas de trabalho descartáveis ficam em
`2-Working-With-Data/tests/artifacts/spreadsheets-<run-id>`; os hashes das pastas de trabalho-fonte
devem permanecer inalterados.

A ausência de um mecanismo retorna o código de saída 2 e é considerada **bloqueada**, , não aprovada. Uma aprovação do Calc sem interface gráfica
comprova o cálculo e a renderização compatíveis, não o comportamento da interface do Microsoft
Excel. Registre uma demonstração separada no Excel para inserir fórmulas,
alterar os dados dos gráficos e observar os valores e rótulos resultantes.

### Cosmos DB for NoSQL

O perfil opcional do Cosmos é separado do ambiente Python local:

```console
python -m pip install -r 2-Working-With-Data/tests/requirements-cosmos.txt
python -m unittest discover -s 2-Working-With-Data/tests -p "test_cosmos.py" -v
```

Esses testes unitários verificam dados de teste, restrições de endpoint, controle da limpeza e
tratamento de erros sem se conectar a um serviço. Eles não comprovam que um
Emulator ou uma conta do Azure funciona.

Para um Emulator local existente, defina `COSMOS_KEY` em particular e confie no certificado por meio de
quando necessário. Não desative a verificação `COSMOS_CA_BUNDLE` de TLS. O endpoint padrão é
O teste com Azure ativo também exige uma conta dedicada explicitamente autorizada, um `https://localhost:8081/`:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --report <artifact-directory>/cosmos.json
```

banco de dados e
`dsbeg-validate-*` e `dsbeg-validation-*` contêineres com a chave de partição `Persons` e
`Tweets` contêineres com a chave de partição `/id`. Provisione-os por meio das APIs de gerenciamento, use permissões de plano de dados com escopo mínimo e defina
em particular como o endpoint HTTPS dessa conta. Substitua os espaços reservados abaixo `COSMOS_ENDPOINT`
pelo banco de dados e pela assinatura de teste verificados:
pelo banco de dados e pela assinatura de teste verificados:

```console
python 2-Working-With-Data/tests/validate_cosmos.py --run --allow-cloud --entra --subscription <subscription-id> --database <database-id> --report <artifact-directory>/cosmos.json
```

O executor verifica seis pessoas, quatro pessoas com menos de 40 anos, dez tweets e seis
correspondências de Microsoft que diferenciam maiúsculas de minúsculas. Exige HTTP 409 para um item duplicado
e HTTP 400 para uma consulta malformada, e verifica se os arquivos de dados de teste
não foram alterados. Os relatórios excluem credenciais e texto bruto de erros do provedor.

O auxiliar de nuvem não provisiona nem exclui a conta preparada/nem o banco de dados:
o responsável autorizado pelo grupo de recursos deve remover esses recursos de teste e verificar
a limpeza, mesmo após uma falha. O caminho do Emulator local remove apenas seu próprio
banco de dados temporário. Dependências ausentes ou sinalizadores de adesão são **bloqueados**, , não
aprovados. Evidências do SDK NoSQL ativo não são evidências da interface do Emulator.

## Questionários em inglês, site e PDF

Instale as dependências da raiz e dos questionários usando seus respectivos arquivos de dependências bloqueadas:

```console
npm ci
npm --prefix quiz-app ci
npm --prefix quiz-app test
npm --prefix quiz-app run build
npm run test:pdf
npm run convert
```

Use os comandos de validação em inglês listados na raiz `package.json` para
verificações do catálogo, dos links locais e do navegador. Execute a análise estática da aula 13, a/compilação e as verificações do comportamento do grafo
nos diretórios da solução inicial/dela. É intencional que uma solução inicial não tenha arestas
antes de o exercício ser concluído; não é intencional que uma solução de referência atribua
uma aresta ao personagem errado.

Para alterações no Markdown, execute:

```console
npm run test:markdown
npm run validate:markdown
```

A verificação de qualidade usa o inventário em inglês e também inclui a raiz
`AGENTS.md`. Ela verifica a estrutura dos títulos, blocos de código rotulados e fechados,
colunas de tabelas, espaçamento necessário para blocos legíveis, links vazios e destinos
locais,/âncoras. Os blocos de tradução gerados são excluídos sem deslocar
os números de linha informados para o código-fonte. Ainda é necessária uma revisão humana do
significado de uma explicação, da descrição acessível de um gráfico ou de uma afirmação
científica; um verificador estático não comprova a exatidão dos fatos.

O conjunto de testes introdutórios de Python também executa os três exemplos revisados
em `study_guide.md` separadamente e verifica seus cálculos e o comportamento com entradas
vazias. Ele não executa comandos arbitrários de shell copiados do Markdown.

Os critérios de aceitação do navegador abrangem os questionários em inglês inicial e final, IDs inválidos,
pontuação,/conclusão, recarga direta e a base de implantação documentada. As verificações do site
incluem a navegação e imagens locais representativas. Preserve o comportamento em outros idiomas
sem editar o conteúdo gerado.

A aceitação do PDF deve verificar o conjunto completo de 20 capítulos, textos e
imagens representativos, e destinos de links, não apenas uma `%PDF-` assinatura. Os links em um PDF distribuído
não devem expor o caminho do checkout local de um desenvolvedor. PDFs gerados e compilações isoladas
de teste não são alterações de código-fonte; não os envie ao repositório. O
`quiz-app/dist` existente e acompanhado pelo controle de versão é uma exceção deliberada: gere-o novamente a partir do código-fonte final
com `npm --prefix quiz-app run build`, nunca copie um pacote de outra ramificação.

## Critério de verificação ativo do Azure Machine Learning

Execute os [testes offline da aula 19](5-Data-Science-In-Cloud/19-Azure/README.md)
antes de solicitar uma tarefa na nuvem. Eles criam entidades reais do SDK sem acesso à rede
e validam o esquema do código-fonte, a divisão determinística e os dados de pontuação.
Eles **não** comprovam permissões do Azure, treinamento, registro de modelos ou inferência.

Para a aceitação ativa, escolha explicitamente a assinatura, o workspace, o/grupo de
recursos e a região; em seguida, verifique permissões, cota, disponibilidade de SKU e orçamento.
Use uma execução de teste exclusiva e identificada com tags; mínimo de zero nós de treinamento, máximo de um;
limite as tentativas e o tempo de execução do AutoML; use inferência HTTPS autenticada de curta duração, se necessário.
Nunca reutilize o endpoint de outra pessoa nem enfraqueça as políticas da organização para fazer um
teste passar.

Registre os hashes do código-fonte e dos derivados, os dados, as versões do/modelo e do/ambiente, os IDs das tarefas pai,/filhas,
as métricas finitas de avaliação, o formato da resposta de pontuação e o comportamento esperado para entradas malformadas.
As previsões não são rótulos garantidos nem aconselhamento clínico. Teste
o fluxo atual do Studio separadamente da orquestração do SDK.

O adaptador de pontuação da aula é executado em um ambiente remoto revisado e com versão definida,
não no ambiente local do SDK. Verifique tanto previsões válidas quanto uma solicitação malformada
no adaptador implantado real. A rejeição esperada é HTTP 400/422,
ou HTTP 424, com o cabeçalho de erro do modelo indicando 400/ou 422. Uma falha de
autenticação, uma exceção de análise do SDK ou um HTTP 404 após a remoção não comprova que
o contrato de entrada funciona. Capture a resposta antes da limpeza e registre o
hash exato do código-fonte de pontuação para que uma correção local posterior não seja confundida com uma aprovação em produção.

Cancele as tarefas inacabadas, remova apenas os recursos de teste autorizados
e verifique a limpeza. O armazenamento, as imagens e os logs podem continuar gerando cobranças depois que a computação
parar. Exclua um grupo de recursos inteiro somente se ele tiver sido explicitamente dedicado a esta
execução e a exclusão tiver sido aprovada. Uma meta de gastos não é um limite de cobrança imposto pelo Azure.
da cobrança do Azure.

## Automação de pull requests

O fluxo de trabalho do currículo em inglês é executado quando há alterações nas aulas em inglês, nos dados de apoio,
nos exemplos, no código de entrega e nas próprias verificações. Caminhos exclusivos de tradução são
excluídos, com o catálogo de questionários em inglês criado pelos autores explicitamente incluído.

O fluxo de trabalho verifica o Markdown e os links locais, os questionários, o comportamento do navegador, as interações
com grafos, a entrega de PDF, os exemplos de Python e os notebooks em kernel novo. Tarefas separadas
testam R e os contratos offline do SDK do Azure. A tarefa do SDK instala e
verifica os perfis separados de ML e Cosmos e executa os testes de dados de teste e de
isolamento do Cosmos sem autenticação. Uma tarefa Linux com Python 3.13 e dependências/bloqueadas
instala o mecanismo de planilhas real e mantém as evidências de recálculo e
renderização, incluindo relatórios de execuções com falha.

Os testes de contrato do fluxo de trabalho e o actionlint com checksum fixado verificam a própria automação.
As Actions usam revisões imutáveis, o checkout não persiste credenciais
e as permissões de PR são somente leitura. Execuções normais de PR não recebem credenciais do Azure
nem criam recursos de nuvem pagos. O Azure ativo e as demonstrações autenticadas no
portal continuam sendo critérios de aceitação autorizados separadamente.

## Evidências de conclusão

Registre as versões do interpretador,/Node,/R,/navegador e do/SDK, os comandos exatos, os resultados, as verificações relevantes
e os bloqueadores restantes no pull request ou no relatório de validação.
Não envie credenciais, URLs privadas de pacotes, configurações específicas de assinaturas,
ruído de notebooks executados ou conjuntos de dados/e modelos gerados.

As 20 aulas devem ter um resultado prático revisado e um status de validação explícito.
Verificações indisponíveis de R, planilhas, Studio ou nuvem ativa continuam sendo bloqueadores
visíveis para qualquer afirmação de que o curso está “totalmente funcional”, mesmo quando a CI local é aprovada.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->