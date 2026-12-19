# Classificação de conjuntos de dados

## Instruções

Siga as instruções desta tarefa para identificar e classificar os dados com um exemplo de cada um dos seguintes tipos de dados:

**Tipos de estrutura**: Estruturados, semiestruturados ou não estruturados

**Tipos de valores**: Qualitativos ou quantitativos 

**Tipos de fonte**: Primária ou secundária

Indique a perspetiva que está a adotar e os campos que classifica. Apresente uma justificação de uma frase para cada escolha; são bem-vindas classificações de campos mistos e alternativas defensáveis. A extensão de um ficheiro, por si só, não determina a resposta.

1. Uma empresa foi adquirida e passou a ter uma empresa-mãe. Os cientistas de dados receberam desta empresa-mãe uma folha de cálculo com números de telefone de clientes. 

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

---

2. Um relógio inteligente tem recolhido dados da frequência cardíaca de quem o usa, e os dados em bruto estão em formato JSON.

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

---

3. Um inquérito sobre o moral dos funcionários no local de trabalho, armazenado num ficheiro CSV. 

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

---

4. Astrofísicos estão a aceder a uma base de dados de galáxias recolhida por uma sonda espacial. Os dados incluem o número de planetas em cada galáxia.

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

---

5. Uma aplicação de finanças pessoais utiliza APIs para se ligar às contas financeiras de um utilizador e calcular o seu património líquido. É possível ver todas as transações num formato de linhas e colunas semelhante a uma folha de cálculo.

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

## Grelha de avaliação

Excelente | Adequado | A necessitar de melhorias
--- | --- | -- |
Classifica os cinco cenários, explica os tipos de campo e a perspetiva do investigador e justifica as ambiguidades | Apresenta classificações e justificações defensáveis para pelo menos três cenários | Apresenta classificações sem justificação ou aborda menos de três cenários |

## Justificação de referência

1. **Telefones dos clientes**: Folha de cálculo estruturada; identificadores qualitativos; secundária para os analistas que a recebem. Não faz sentido efetuar operações aritméticas com números de telefone.
2. **Leituras do relógio**: JSON semiestruturado (ou estruturado, se for aplicado um esquema fixo); frequência cardíaca quantitativa e marcas temporais; primária para quem usa o relógio e recolhe leituras para este estudo, secundária para um investigador que as reutilize.
3. **Inquérito sobre o moral**: CSV estruturado; categorias ordinais para escalas de classificação e texto livre qualitativo. As pontuações exigem uma análise justificada, em vez de se presumir que os intervalos entre categorias são iguais. Primária para a equipa que realiza o inquérito; secundária quando reutilizada.
4. **Base de dados de galáxias**: Tabela estruturada; contagens quantitativas e identificadores categóricos de galáxias; primária para o estudo da missão que recolheu os dados, secundária para outros analistas. A questão de saber se as medições permitem efetivamente determinar os números de planetas indicados é uma questão de qualidade dos dados distinta.
5. **Aplicação de finanças**: Tabela estruturada de transações que contém montantes quantitativos, identificadores qualitativos de contas e datas temporais. Normalmente, é secundária para a análise da aplicação, uma vez que o banco recolheu as transações.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->