# Guia de estudo: ganhar confiança com dados

Bem-vindo! Não precisa de compreender todo o domínio da ciência de dados antes de
começar. Comece por uma pergunta que lhe interesse, explore um pequeno exemplo
e use o que aprender para formular uma pergunta melhor.

Este guia ajuda-o a percorrer o [currículo de 20 lições](README.md#lessons).
É um complemento às lições, não substitui as respetivas explicações,
conjuntos de dados, questionários ou trabalhos. Vá tomando notas.

## Introdução

A ciência de dados usa observações para investigar questões. Por exemplo, uma lista
das temperaturas diárias pode ajudar a descrever uma semana, mas não consegue explicar todas as
razões pelas quais o tempo mudou. Aprender a distinguir aquilo que os dados mostram daquilo que
não permitem concluir é tão importante como aprender a escrever código.

Irá passar de questões e utilização responsável dos dados à preparação, aos gráficos
e à comunicação. As lições posteriores introduzem serviços na nuvem e aprendizagem
automática, em que um programa aprende padrões a partir de exemplos. Comece pelas
atividades locais; não precisa de uma conta Azure para começar.

## Objetivos de aprendizagem

O objetivo é explicar as suas escolhas, não apenas reproduzir um resultado. Um resultado útil
inclui a pergunta, os dados utilizados, os passos que seguiu e os limites
da sua conclusão.

Use os seguintes objetivos para avaliar o seu progresso. Se algum ainda não lhe for familiar,
volte à respetiva lição e experimente um exemplo mais pequeno antes de continuar.

- **Formular uma pergunta útil**: Identificar o que pretende descobrir e se as
  observações disponíveis podem ajudar a responder.
- **Trabalhar com os dados de forma responsável**: Verificar as permissões, a privacidade e possíveis enviesamentos,
  ou seja, distorções sistemáticas nos dados ou na forma como os interpreta.
- **Preparar e explorar observações**: Encontrar valores em falta, comparar grupos e
  escolher cálculos adequados à pergunta.
- **Explicar um resultado com clareza**: Escolher um gráfico adequado, indicar as unidades
  e evitar afirmar que uma relação prova uma relação de causa e efeito.
- **Tornar o trabalho reproduzível**: Registar informação suficiente para que outra pessoa
  possa repetir os seus passos com os mesmos dados e software.

## Conhecimentos essenciais

Comece pelo [guia de instalação](INSTALLATION.md), e depois execute um dos
[exemplos introdutórios](examples/README.md). Estes pequenos programas permitem-lhe
verificar a configuração antes de abrir um bloco de notas mais extenso.

Um bloco de notas combina explicações com células de código executáveis. O seu *kernel* é
o processo que executa o código e guarda os valores entre células. Reiniciar
o kernel e executar as células por ordem ajuda a identificar passos que, sem querer,
dependem de uma experiência anterior.

- **Noções básicas de Python**: Pratique o armazenamento de valores, a utilização de uma lista de elementos e a chamada de
  uma função, que é uma operação com nome que pode aceitar dados de entrada e devolver um
  resultado. A Lição 07 desenvolve estas ideias, em vez de ensinar Python na íntegra.
- **Um ambiente separado**: Utilize o ambiente Python documentado no curso,
  um conjunto de pacotes separado dos seus outros projetos. Siga as
  versões suportadas e a nota de segurança do guia de instalação, em vez de
  instalar quaisquer versões que estejam disponíveis.
- **Um local para o seu trabalho**: Mantenha as suas notas e cópias dos exercícios separadas das
  soluções de referência. Não inclua credenciais, registos privados ou resultados gerados
  quando partilhar uma bifurcação do repositório.

## Planeie o seu percurso

O curso sugere dez semanas, com duas lições por semana. Considere esta sugestão uma
ajuda para planear, não um prazo: as estatísticas ou uma nova ferramenta de programação podem
justificar uma sessão de estudo adicional.

A tabela apresenta um pequeno objetivo para cada etapa. Conclua também as
atividades da própria lição; estes breves pontos de verificação não substituem o
trabalho nem as orientações de avaliação.

| Semana | Lições | Um ponto de verificação útil |
| --- | --- | --- |
| 1 | [01: Definir a ciência de dados](1-Introduction/01-defining-data-science/README.md) e [02: Ética](1-Introduction/02-ethics/README.md) | Formule uma pergunta e identifique quem poderá ser afetado pela utilização dos dados. |
| 2 | [03: Definir dados](1-Introduction/03-defining-data/README.md) e [04: Estatística e probabilidade](1-Introduction/04-stats-and-probability/README.md) | Descreva os tipos de valores num conjunto de dados e explique uma medida sumária sem afirmar uma relação causal. |
| 3 | [05: Dados relacionais](2-Working-With-Data/05-relational-databases/README.md) e [06: Dados não relacionais](2-Working-With-Data/06-non-relational/README.md) | Explique quando é que tabelas relacionadas ou registos estruturados como documentos são adequados a uma pergunta. |
| 4 | [07: Python](2-Working-With-Data/07-python/README.md) e [08: Preparação](2-Working-With-Data/08-data-preparation/README.md) | Carregue uma tabela, inspecione os valores em falta e explique uma decisão de limpeza. |
| 5 | [09: Quantidades](3-Data-Visualization/09-visualization-quantities/README.md) e [10: Distribuições](3-Data-Visualization/10-visualization-distributions/README.md) | Compare grupos e mostre a dispersão das medições. |
| 6 | [11: Proporções](3-Data-Visualization/11-visualization-proportions/README.md) e [12: Relações](3-Data-Visualization/12-visualization-relationships/README.md) | Identifique uma comparação entre partes e o todo e explique por que motivo a correlação não prova causalidade. |
| 7 | [13: Visualizações significativas](3-Data-Visualization/13-meaningful-visualizations/README.md) e [14: Ciclo de vida da ciência de dados](4-Data-Science-Lifecycle/14-Introduction/README.md) | Escolha um gráfico adequado ao público e registe a origem dos dados. |
| 8 | [15: Análise](4-Data-Science-Lifecycle/15-analyzing/README.md) e [16: Comunicação](4-Data-Science-Lifecycle/16-communication/README.md) | Apresente uma conclusão com as respetivas provas e limitações. |
| 9 | [17: Conceitos de nuvem](5-Data-Science-In-Cloud/17-Introduction/README.md) e [18: Aprendizagem automática com pouco código](5-Data-Science-In-Cloud/18-Low-Code/README.md) | Explique quando os recursos na nuvem são úteis e identifique as permissões, os custos e as necessidades de limpeza. |
| 10 | [19: Azure Machine Learning](5-Data-Science-In-Cloud/19-Azure/README.md) e [20: Exemplos do mundo real](6-Data-Science-In-Wild/20-Real-World-Examples/README.md) | Distinguir o treino ((aprendizagem de padrões)) da inferência ((utilização de um modelo treinado para fazer previsões)), e avaliar uma afirmação do mundo real. |

Para utilizar uma linguagem alternativa para gráficos, a
[vertente de visualização em R](3-Data-Visualization/R/README.md) abrange as lições 09–12.
Siga as respetivas instruções de configuração; um ambiente Python funcional não instala R.

## Crie uma rotina para as lições

Já tem um percurso para seguir no curso. Uma rotina repetível facilita
perceber se uma dificuldade se deve a uma ideia nova, aos dados ou à configuração.

Experimente a mesma sequência em cada lição. Os questionários são uma oportunidade para identificar
o que precisa de ser revisto, não uma razão para se apressar ou comparar o seu ritmo com o de
outra pessoa.

1. **Experimente o questionário antes da lição** e anote os termos que não conhece.
2. **Leia a lição em pequenas secções,**, explicando cada ideia nova pelas suas próprias
   palavras antes de copiar o código.
3. **Execute o exemplo no ambiente e no diretório de trabalho documentados**.
   O diretório de trabalho é a pasta utilizada para resolver caminhos de ficheiros relativos.
4. **Altere um valor de entrada e preveja o resultado**. Compare a sua previsão com
   o que acontece realmente e, em seguida, experimente o trabalho antes de consultar a solução.
5. **Faça o questionário após a lição e registe uma breve reflexão sobre**: o que correu bem,
   o que o surpreendeu e o que pretende rever.

Por vezes, deixar uma célula de exercício por concluir é intencional. Consulte as
instruções da lição e o [guia de validação](VALIDATION.md) para distinguir um
TODO destinado ao aluno de um exemplo de referência que deve ser executado sem alterações.

## Pratique um cálculo simples

Antes de trabalhar com um conjunto de dados maior, experimente um cálculo que possa verificar manualmente.
As três massas de aves abaixo são **valores inventados para praticar, em gramas,**, e não são
observações do conjunto de dados de aves do curso nem uma amostra de uma população real.

Execute cada exemplo na sua própria célula Python. Cada bloco inclui os dados de entrada de que
precisa, pelo que também pode executá-lo de forma independente. Primeiro vamos contar as observações,
depois calcular a respetiva média e, por fim, tornar o cálculo reutilizável.

### Passo 1: contar as observações

```python
bird_masses = [20, 35, 45]
bird_count = len(bird_masses)
print(bird_count)
```

Os parênteses retos criam uma *lista*, uma coleção ordenada de valores.
`len` conta os seus elementos e `print` apresenta o resultado: `3`. Pense nisto como
verificar quantas medições constam de uma folha de registo antes de as resumir.

### Passo 2: calcular a média

```python
bird_masses = [20, 35, 45]
total_mass = sum(bird_masses)
bird_count = len(bird_masses)
average_mass = total_mass / bird_count
print(f"Mean mass: {average_mass:.1f} g")
```

A *média* é a soma das medições dividida pelo respetivo número.
Neste caso, `20 + 35 + 45` é `100`, e `100 / 3` é aproximadamente `33.3` gramas.
Também pode imaginar que a massa total é distribuída equitativamente pelas três observações.

O programa apresenta `Mean mass: 33.3 g`. A `f` antes das aspas
permite que um valor entre chavetas apareça no texto; `:.1f` apresenta uma casa
decimal. O arredondamento apresentado não altera o cálculo guardado.

### Passo 3: reutilizar o cálculo

```python
def mean_mass(masses):
    if not masses:
        raise ValueError("Provide at least one mass in grams.")
    return sum(masses) / len(masses)

bird_masses = [20, 35, 45]
average_mass = mean_mass(bird_masses)
print(f"Mean mass: {average_mass:.1f} g")
```

`def` define uma função e `masses` dá nome à lista fornecida quando é
chamada. `return` devolve a média calculada ao chamador. O resultado continua a ser
um `Mean mass: 33.3 g`, mas agora pode reutilizar a mesma operação com outra
lista de medições numéricas em gramas.

`if not masses` verifica se a lista está vazia. Nesse caso,
`raise ValueError(...)` interrompe a execução com uma mensagem clara, em vez de dividir por zero.
Uma lista vazia não significa que a média seja zero; significa que não é possível calcular uma média
com as observações fornecidas.

## Juntar tudo

O pequeno exemplo segue o mesmo padrão de uma análise de maior dimensão: formular uma
pergunta, examinar as observações, efetuar um cálculo adequado e explicar
o significado do resultado. Um gráfico ou um modelo treinado acrescenta ferramentas a este processo;
não elimina a necessidade de discernimento.

Use este ciclo para relacionar as secções do curso. As permissões, a privacidade e os possíveis
enviesamentos são importantes em todas as etapas, e um resultado inesperado pode levá-lo de volta à
pergunta inicial.

```mermaid
flowchart LR
    Q["Ask a question"] --> D["Find appropriate data"]
    D --> P["Prepare and check"]
    P --> A["Analyze and visualize"]
    A --> C["Communicate evidence and limits"]
    C --> Q
```

O diagrama utiliza Mermaid, um formato de diagramas baseado em texto, suportado pelo GitHub.
Se o leitor mostrar o código-fonte em vez do diagrama, leia os passos pela seguinte ordem:
pergunta, dados, preparação, análise, comunicação e, depois, outra pergunta.

## Prática guiada

Já contou as observações e calculou uma média. Agora altere os dados de entrada
para ver que partes do resultado dependem dos dados e quais dependem da sua
ordem.

Faça uma previsão antes de cada alteração e, em seguida, volte a executar o terceiro exemplo.
Mantenha os valores originais nas suas notas para poder comparar os resultados, em vez de
tentar lembrar-se deles.

1. Adicione `100` à lista de prática. Preveja se a média vai aumentar ou diminuir.
2. Repõe os valores originais e reorganize-os como `[45, 20, 35]`. Preveja
   se a alteração da ordem modifica a média.
3. Experimente `mean_mass([])` depois de definir a função. Leia a mensagem de erro
   e explique por que motivo devolver zero seria enganador.
4. Escreva duas frases: uma que descreva a média calculada e outra que
   explique por que motivo estas observações inventadas não podem descrever todas as aves.

Para dar o próximo passo com dados reais do curso, experimente os
[exemplos de carregamento e análise](examples/README.md). Verifique a respetiva origem dos dados,
as descrições das colunas e as unidades antes de interpretar um valor.

## Explicação da solução

Depois de experimentar a prática, compare o seu raciocínio com estas explicações.
Um resultado inesperado é uma informação útil: verifique os valores de entrada e a
operação antes de presumir que precisa de um método mais complexo.

A mesma função processa as duas primeiras alterações porque aceita uma lista como
entrada. A terceira alteração testa deliberadamente a verificação de lista vazia; esse
erro é esperado e não significa que a instalação esteja avariada.

- **Adicionar uma observação maior**: O total passa a ser `200` e o número de elementos
  passa a ser `4`, pelo que a média é `50.0 g`. Um valor maior pode alterar consideravelmente a média,
  o que é uma das razões para também inspecionar a distribuição.
- **Alterar a ordem**: O total e o número de elementos continuam a ser `100` e `3`, pelo que a
  média apresentada continua a ser `33.3 g`.
- **Remover todas as observações**: A função gera uma exceção `ValueError` com a mensagem
  `Provide at least one mass in grams.` Recolha ou forneça observações válidas
  antes de calcular uma média.
- **Explicar a limitação**: Poderia escrever: «A média destes três
  valores de prática é aproximadamente 33,3 g. Foram inventados para este exercício, pelo que não
  permitem determinar a massa média de nenhuma população de aves.»

## Verificação de conhecimentos

Faça uma pausa e explique estas ideias sem consultar o código. Conseguir dar
uma explicação em linguagem simples é uma forma útil de verificar se o cálculo
faz sentido para si.

Se uma resposta não estiver clara, volte ao pequeno exemplo em vez de acrescentar mais
ferramentas. Pode comparar o seu raciocínio com as respostas sugeridas abaixo.

1. Por que motivo uma lista vazia não deve produzir uma média igual a zero?
2. Se duas medições tendem a aumentar em conjunto, isso prova que uma provoca a alteração da
   outra?

<details>
<summary>Compare o seu raciocínio</summary>

Uma lista vazia não contém observações. Zero é um resultado possível de uma medição,
não substitui a evidência em falta.

Não. Uma relação pode refletir outras influências, a forma como as observações foram
selecionadas ou o acaso. Estabelecer causalidade exige evidência adicional e
um desenho de estudo adequado.

</details>

## Celebre o seu progresso e escolha o próximo passo

Tem um percurso de aprendizagem, uma rotina de aulas repetível e um pequeno cálculo
que consegue explicar e adaptar. Mantenha esses hábitos quando os conjuntos de dados forem maiores:
analise os dados de entrada, verifique a operação e indique os limites do resultado.

Continue com a próxima lição do currículo antes de adicionar outra plataforma.
As atividades na nuvem exigem permissões e procedimentos de limpeza próprios, e uma verificação local ou automatizada bem-sucedida
não garante que todos os serviços alojados estejam
disponíveis para a sua conta.

- **Aprofunde a aprendizagem automática clássica**: Continue com
  [Aprendizagem automática para principiantes](https://github.com/microsoft/ML-For-Beginners)
  quando quiser praticar mais a escolha e avaliação de modelos.
- **Explore conceitos mais abrangentes de IA**: Utilize
  [IA para principiantes](https://github.com/microsoft/AI-For-Beginners) para estudar
  abordagens para além deste curso de ciência de dados.
- **Explore a IA generativa em separado**: Utilize
  [IA generativa para principiantes](https://github.com/microsoft/generative-ai-for-beginners)
  para sistemas que geram conteúdo. Esta extensão opcional não substitui
  o percurso de aprendizagem automática clássica do Azure do curso.

Se algum passo não funcionar, consulte [a resolução de problemas](TROUBLESHOOTING.md) e
[o suporte](SUPPORT.md), ou pergunte no
[canal dedicado do Discord](https://aka.ms/foundry/discord).
Ao pedir ajuda, inclua a lição, o comando,
as versões do software e a mensagem de erro, mas remova as credenciais e os dados pessoais.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->