# Classificação de conjuntos de dados

## Instruções

Siga as instruções desta atividade para identificar e classificar os dados com um de cada um dos seguintes tipos de dados:

**Tipos de estrutura**: Estruturados, semiestruturados ou não estruturados

**Tipos de valor**: Qualitativos ou quantitativos 

**Tipos de fonte**: Primária ou secundária

Indique de qual perspectiva você está partindo e quais campos está classificando. Justifique cada escolha em uma frase; campos mistos e alternativas defensáveis são bem-vindos. A extensão de um arquivo, por si só, não determina a resposta.

1. Uma empresa foi adquirida e agora tem uma empresa controladora. Os cientistas de dados receberam da empresa controladora uma planilha com números de telefone de clientes. 

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

---

2. Um relógio inteligente vem coletando dados de frequência cardíaca de quem o usa, e os dados brutos estão no formato JSON.

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

---

3. Uma pesquisa sobre o moral dos funcionários no local de trabalho, armazenada em um arquivo CSV. 

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

---

4. Astrofísicos estão acessando um banco de dados de galáxias coletado por uma sonda espacial. Os dados contêm o número de planetas em cada galáxia.

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

---

5. Um aplicativo de finanças pessoais usa APIs para se conectar às contas financeiras de uma pessoa e calcular seu patrimônio líquido. O aplicativo permite visualizar todas as transações em linhas e colunas, em um formato semelhante a uma planilha.

Tipo de estrutura:

Tipo de valor: 

Tipo de fonte: 

## Rubrica

Excelente | Adequado | Precisa melhorar
--- | --- | -- |
Classifica os cinco cenários, explica os tipos de campo e a perspectiva do pesquisador e justifica as ambiguidades | Apresenta classificações defensáveis e justificativas para pelo menos três cenários | Apresenta classificações sem justificativa ou aborda menos de três cenários |

## Raciocínio de referência

1. **Telefones dos clientes**: planilha estruturada; identificadores qualitativos; secundária para os analistas que recebem os dados. Não faz sentido fazer operações aritméticas com números de telefone.
2. **Leituras do relógio**: JSON semiestruturado (ou estruturado, se houver um esquema fixo); frequência cardíaca quantitativa e registros de data e hora; primária para a pessoa que coleta as leituras para este estudo e secundária para um pesquisador que as reutiliza.
3. **Pesquisa sobre o moral**: CSV estruturado; categorias ordinais para escalas de avaliação e texto livre qualitativo. As pontuações exigem uma análise justificada, em vez de presumir que as distâncias entre as categorias são iguais. Primária para a equipe que realiza a pesquisa; secundária quando reutilizada.
4. **Banco de dados de galáxias**: tabela estruturada; contagens quantitativas e identificadores categóricos de galáxias; primária para o estudo da missão que coletou os dados e secundária para outros analistas. A questão de saber se as medições realmente sustentam as contagens de planetas declaradas é uma questão distinta de qualidade dos dados.
5. **Aplicativo financeiro**: tabela estruturada de transações com valores quantitativos, identificadores qualitativos de contas e datas temporais. Em geral, é secundária para a análise do aplicativo, pois o banco coletou as transações.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->