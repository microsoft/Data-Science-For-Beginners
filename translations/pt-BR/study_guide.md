# Guia de estudos: ganhe confiança com dados

Boas-vindas! Você não precisa entender todo o campo da ciência de dados antes de
começar. Comece com uma pergunta que seja importante para você, trabalhe em um exemplo pequeno,
e use o que aprender para fazer uma pergunta melhor.

Este guia ajuda você a navegar pelo [currículo de 20 aulas](README.md#lessons).
Ele complementa as aulas, mas não substitui as explicações, os
conjuntos de dados, questionários ou exercícios. Faça suas próprias anotações ao longo do curso.

## Introdução

A ciência de dados usa observações para investigar perguntas. Por exemplo, uma lista
de temperaturas diárias pode ajudar você a descrever uma semana, mas não pode explicar todos os
motivos pelos quais o tempo mudou. Aprender a distinguir o que os dados mostram daquilo que
não podem comprovar é tão importante quanto aprender a escrever código.

Você vai partir de perguntas e do uso responsável de dados para chegar à preparação, aos gráficos
e à comunicação. Nas aulas posteriores, você conhecerá serviços de nuvem e aprendizado de
máquina, em que um programa aprende padrões a partir de exemplos. Comece pelas
atividades locais; você não precisa de uma conta do Azure para começar.

## Objetivos de aprendizagem

O objetivo é explicar suas escolhas, não apenas reproduzir um resultado. Um
resultado útil inclui a pergunta, os dados usados, as etapas realizadas e os limites
da sua conclusão.

Use os objetivos a seguir para acompanhar seu progresso. Se algum ainda parecer desconhecido,
volte à aula correspondente e experimente um exemplo menor antes de continuar.

- **Faça uma pergunta útil**: Identifique o que você quer aprender e se as
  observações disponíveis podem ajudar a responder.
- **Trabalhe com dados de forma responsável**: Verifique permissões, privacidade e possíveis vieses,
  ou seja, distorções sistemáticas nos dados ou na forma como você os interpreta.
- **Prepare e explore observações**: Encontre valores ausentes, compare grupos e
  escolha cálculos adequados à pergunta.
- **Explique um resultado com clareza**: Escolha um gráfico apropriado, descreva suas unidades
  e evite afirmar que uma relação comprova causa e efeito.
- **Torne seu trabalho reproduzível**: Registre informações suficientes para que outra pessoa
  possa repetir suas etapas com os mesmos dados e software.

## Conhecimentos essenciais

Comece pelo [guia de instalação](INSTALLATION.md), depois execute um dos
[exemplos introdutórios](examples/README.md). Esses pequenos programas permitem que você
verifique sua configuração antes de abrir um notebook mais extenso.

Um notebook combina explicações com células de código executáveis. Seu *kernel* é
o processo que executa o código e mantém os valores entre as células. Reiniciar
o kernel e executar as células em ordem ajuda a identificar etapas que, sem querer,
dependem de um experimento anterior.

- **Noções básicas de Python**: Pratique armazenar valores, usar uma lista de itens e chamar
  uma função, que é uma operação nomeada que pode receber entradas e retornar um
  resultado. A aula 07 desenvolve essas ideias, em vez de ensinar Python por completo.
- **Um ambiente separado**: Use o ambiente Python documentado pelo curso,
  uma coleção de pacotes mantida separada dos seus outros projetos. Siga as
  versões compatíveis e as orientações de segurança do guia de instalação, em vez de
  instalar quaisquer versões que estejam disponíveis.
- **Um espaço para seu trabalho**: Mantenha suas anotações e cópias dos exercícios separadas das
  soluções de referência. Não inclua credenciais, registros privados ou resultados gerados
  ao compartilhar um fork.

## Planeje seu percurso

O curso sugere dez semanas, com duas aulas por semana. Use isso como um
auxílio para o planejamento, não como prazo: estatística ou uma nova ferramenta de programação pode
merecer uma sessão de estudos extra.

A tabela apresenta um pequeno objetivo para cada etapa. Faça também as
atividades da própria aula; estes breves pontos de verificação não substituem o
exercício nem as orientações de avaliação.

| Semana | Aulas | Um ponto de verificação útil |
| --- | --- | --- |
| 1 | [01: Definindo ciência de dados](1-Introduction/01-defining-data-science/README.md) e [02: Ética](1-Introduction/02-ethics/README.md) | Escreva uma pergunta e identifique quem poderia ser afetado pelo uso dos dados. |
| 2 | [03: Definindo dados](1-Introduction/03-defining-data/README.md) e [04: Estatística e probabilidade](1-Introduction/04-stats-and-probability/README.md) | Descreva os tipos de valores de um conjunto de dados e explique uma medida-resumo sem fazer uma afirmação causal. |
| 3 | [05: Dados relacionais](2-Working-With-Data/05-relational-databases/README.md) e [06: Dados não relacionais](2-Working-With-Data/06-non-relational/README.md) | Explique quando tabelas relacionadas ou registros em formato de documento são adequados a uma pergunta. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) e [08: Preparação](2-Working-With-Data/08-data-preparation/README.md) | Carregue uma tabela, examine os valores ausentes e explique uma decisão de limpeza. |
| 5 | [09: Quantidades](3-Data-Visualization/09-visualization-quantities/README.md) e [10: Distribuições](3-Data-Visualization/10-visualization-distributions/README.md) | Compare grupos e mostre como as medidas estão distribuídas. |
| 6 | [11: Proporções](3-Data-Visualization/11-visualization-proportions/README.md) e [12: Relações](3-Data-Visualization/12-visualization-relationships/README.md) | Identifique uma comparação entre parte e todo e explique por que correlação não comprova causalidade. |
| 7 | [13: Visualizações significativas](3-Data-Visualization/13-meaningful-visualizations/README.md) e [14: Ciclo de vida da ciência de dados](4-Data-Science-Lifecycle/14-Introduction/README.md) | Escolha um gráfico para um público e registre a origem dos dados. |
| 8 | [15: Análise](4-Data-Science-Lifecycle/15-analyzing/README.md) e [16: Comunicação](4-Data-Science-Lifecycle/16-communication/README.md) | Apresente uma descoberta com as evidências que a sustentam e suas limitações. |
| 9 | [17: Conceitos de nuvem](5-Data-Science-In-Cloud/17-Introduction/README.md) e [18: Aprendizado de máquina com pouco código](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Explique quando os recursos de nuvem são úteis e identifique as permissões, os custos e as necessidades de limpeza. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) e [20: Exemplos do mundo real](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Diferencie o treinamento (do aprendizado de padrões) da inferência, (que usa um modelo treinado para fazer previsões), e avalie uma afirmação do mundo real. |

Para conhecer uma linguagem alternativa de criação de gráficos, a
[trilha de visualização em R](3-Data-Visualization/R/README.md) abrange as aulas 09 a 12.
Siga as instruções de configuração próprias dela; um ambiente Python funcional não instala R.

## Crie uma rotina de estudos

Agora você tem um percurso pelo curso. Uma rotina repetível facilita
identificar se uma dificuldade vem de uma ideia nova, dos dados ou da configuração.

Experimente a mesma sequência em cada aula. Os questionários são oportunidades para perceber
o que precisa de outra revisão, não um motivo para correr ou comparar seu ritmo com o de
outra pessoa.

1. **Faça o questionário pré-aula** e anote os termos desconhecidos.
2. **Leia a aula em seções pequenas,**, explicando cada ideia nova com suas próprias
   palavras antes de copiar o código.
3. **Execute o exemplo no ambiente e no diretório de trabalho documentados.**.
   O diretório de trabalho é a pasta usada para resolver caminhos relativos de arquivos.
4. **Altere uma entrada e preveja o resultado.**. Compare sua previsão com
   o que realmente acontece e, em seguida, tente fazer o exercício antes de abrir a solução.
5. **Faça o questionário pós-aula e escreva uma breve reflexão sobre**: o que funcionou,
   o que surpreendeu você e o que gostaria de revisar.

Às vezes, uma célula de exercício inacabada é intencional. Use as
instruções da aula e o [guia de validação](VALIDATION.md) para diferenciar um
TODO do aluno de um exemplo de referência que deve ser executado sem alterações.

## Pratique um cálculo pequeno

Antes de trabalhar com um conjunto de dados maior, tente um cálculo que possa verificar manualmente.
As três massas de aves abaixo são **valores fictícios de prática, em gramas,**, e não são
observações do conjunto de dados de aves do curso nem uma amostra de uma população real.

Execute cada exemplo em sua própria célula Python. Cada bloco inclui as entradas de que
precisa, então você também pode executá-lo de forma independente. Primeiro, vamos contar as observações,
depois calcular sua média e, por fim, tornar o cálculo reutilizável.

### Etapa 1: conte as observações

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Os colchetes criam uma *lista,*, uma coleção ordenada de valores.
`len` conta seus itens, e `print` exibe o resultado: `3`. Pense nisso como
verificar quantas medidas há em uma ficha de registro antes de fazer um resumo.

### Etapa 2: calcule a média

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

A *média* é a soma das medidas dividida pela quantidade delas.
Neste caso, `20 + 35 + 45` é `100`, e `100 / 3` é aproximadamente `33.3` gramas.
Você também pode imaginar a massa total sendo dividida igualmente entre três observações.

O programa exibe `Mean mass: 33.3 g`. O `f` antes das aspas
permite que um valor entre chaves apareça no texto; `:.1f` exibe uma casa
decimal. O arredondamento exibido não altera o cálculo armazenado.

### Etapa 3: reutilize o cálculo

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` define uma função, e `masses` nomeia a lista fornecida quando ela é
chamada. `return` retorna a média calculada para quem chamou a função. O resultado continua
sendo `Mean mass: 33.3 g`, mas agora você pode reutilizar a mesma operação com outra
lista de medidas numéricas em gramas.

`if not masses` verifica se a lista está vazia. Nesse caso,
`raise ValueError(...)` interrompe a execução com uma mensagem clara, em vez de dividir por zero.
Uma lista vazia não significa que a média seja zero; significa que não é possível calcular uma média
com as observações fornecidas.

## Juntando tudo

O pequeno exemplo segue o mesmo padrão de uma análise maior: fazer uma
pergunta, examinar as observações, realizar um cálculo adequado e explicar
o que o resultado significa. Um gráfico ou um modelo treinado acrescenta ferramentas a esse processo;
não elimina a necessidade de discernimento.

Use este ciclo para conectar as seções do curso. Permissões, privacidade e possíveis
vieses são importantes ao longo de todo o processo, e um resultado inesperado pode levar você de volta à
pergunta original.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

O diagrama usa Mermaid, um formato de diagrama baseado em texto compatível com o GitHub.
Se o leitor exibir o código-fonte em vez do desenho, leia as etapas como:
pergunta, dados, preparação, análise, comunicação e, então, outra pergunta.

## Prática guiada

Você contou observações e calculou uma média. Agora altere as entradas
para descobrir quais partes do resultado dependem dos dados e quais dependem da
ordem.

Faça uma previsão antes de cada alteração e, em seguida, execute novamente o terceiro exemplo.
Mantenha os valores originais em suas anotações para poder comparar os resultados, em vez de
tentar se lembrar deles.

1. Adicione `100` à lista de prática. Preveja se a média vai aumentar ou diminuir.
2. Restaure os valores originais e reordene-os como `[45, 20, 35]`. Preveja
   se a reordenação altera a média.
3. Experimente `mean_mass([])` depois de definir a função. Leia a mensagem de erro
   e explique por que retornar zero seria enganoso.
4. Escreva duas frases: uma descrevendo a média calculada e outra
   explicando por que essas observações fictícias não podem descrever todas as aves.

Para dar o próximo passo com dados reais do curso, experimente os
[exemplos de carregamento e análise](examples/README.md). Verifique a origem dos dados,
as descrições das colunas e as unidades antes de interpretar um valor.

## Resolução comentada

Depois de tentar fazer os exercícios, compare seu raciocínio com estas explicações.
Um resultado inesperado é uma evidência útil: verifique os valores de entrada e a
operação antes de presumir que você precisa de um método mais complexo.

A mesma função trata as duas primeiras alterações porque aceita uma lista como
entrada. A terceira alteração testa intencionalmente a verificação de entrada vazia; esse
erro é esperado e não significa que a instalação esteja com problemas.

- **Adicionando uma observação maior**: O total passa a ser `200` e a quantidade
  passa a ser `4`, então a média é `50.0 g`. Um valor maior pode deslocar bastante a média,
  o que é um dos motivos para também examinar a distribuição.
- **Alterando a ordem**: O total e a quantidade continuam sendo `100` e `3`, então a média exibida
  continua sendo `33.3 g`.
- **Removendo todas as observações**: A função gera `ValueError` com a mensagem
  `Provide at least one mass in grams.` Colete ou forneça observações válidas
  antes de calcular uma média.
- **Explicando a limitação**: Você poderia escrever: "A média destes três
  valores de prática é cerca de 33,3 g. Eles foram inventados para este exercício, então não
  determinam a massa média de nenhuma população de aves."

## Verificação de conhecimentos

Pare um momento e explique estas ideias sem consultar o código. Conseguir
explicá-las em linguagem simples é uma forma útil de verificar se o cálculo faz
sentido para você.

Se uma resposta não estiver clara, volte ao pequeno exemplo em vez de adicionar mais
ferramentas. Você pode comparar seu raciocínio com as respostas sugeridas abaixo.

1. Por que uma lista vazia não deve resultar em uma média igual a zero?
2. Se duas medidas tendem a aumentar juntas, isso comprova que uma causa a mudança da
   outra?

<details>
<summary>Compare seu raciocínio</summary>

Uma lista vazia não contém observações. Zero é um resultado de medição possível,
não substitui evidências ausentes.

Não. Uma relação pode refletir outras influências, a forma como as observações foram
selecionadas ou o acaso. Estabelecer causalidade exige evidências adicionais e
um desenho de estudo apropriado.

</details>

## Comemore seu progresso e escolha a próxima etapa

Você tem um roteiro de estudos, uma rotina de aula repetível e um pequeno cálculo
que consegue explicar e adaptar. Mantenha esses hábitos quando os conjuntos de dados ficarem maiores:
inspecione a entrada, verifique a operação e indique os limites do resultado.

Continue com a próxima aula do currículo antes de adicionar outra plataforma.
As atividades na nuvem exigem permissões e limpeza próprias, e uma verificação bem-sucedida
local ou automatizada não comprova que todos os serviços hospedados estejam
disponíveis para sua conta.

- **Aprofunde-se em aprendizado de máquina clássico**: Continue com
  [Aprendizado de Máquina para Iniciantes](https://github.com/microsoft/ML-For-Beginners)
  quando quiser praticar mais a escolha e a avaliação de modelos.
- **Explore conceitos mais amplos de IA**: Use
  [IA para Iniciantes](https://github.com/microsoft/AI-For-Beginners) para estudar
  abordagens além deste curso de ciência de dados.
- **Explore a IA generativa separadamente**: Use
  [IA Generativa para Iniciantes](https://github.com/microsoft/generative-ai-for-beginners)
  para conhecer sistemas que geram conteúdo. Esta extensão opcional não substitui
  a trilha clássica de Azure Machine Learning do curso.

Se uma etapa não funcionar, consulte [solução de problemas](TROUBLESHOOTING.md) e
[suporte](SUPPORT.md), ou pergunte no
[canal dedicado do Discord](https://aka.ms/foundry/discord).
Ao pedir ajuda, inclua a aula, o comando,
as versões do software e a mensagem de erro, mas remova credenciais e dados pessoais.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->