# Planear e avaliar uma experiência de classificação low-code

## Instruções

Utilize o conjunto de dados da aula ou proponha um conjunto de dados tabular licenciado e não privado.
Descreva o alvo, o momento da previsão e a origem/e a licença, os tipos de coluna e os riscos de fuga de dados.
Prepare dados separados para treino e teste final e justifique uma métrica de avaliação
e uma linha de base simples.

Configure (ou, se não tiver acesso, documente) uma tarefa AutoML limitada no Azure ML Studio:
dados com controlo de versões, um nó de treino com mínimo/zero e máximo um, um ensaio simultâneo e
limites explícitos de tempo e de/ensaios. A execução em produção exige uma área de trabalho aprovada, funções,
quota e orçamento. Registe os IDs reais dos dados,/do modelo,/do ambiente,/e da tarefa, bem como as métricas,
apenas se a tiver executado; caso contrário, assinale essas etapas como **bloqueadas**.

A implementação gerida por HTTPS é opcional e tem um orçamento separado. Se a realizar,
verifique o formato do pedido autenticado e da/resposta, bem como o tratamento de entradas malformadas; avalie
o conjunto de teste final sem reajustar o modelo e verifique se a limpeza dos recursos tem o âmbito adequado. Explique por que motivo o
modelo não é uma ferramenta clínica. Não afirme que um algoritmo ou rótulo específico é
garantido.

## Grelha de avaliação

| Critério | Excelente | Adequado | A melhorar |
| --- | --- | --- | --- |
| Contrato de dados | Indica a licença/e a origem, verifica o esquema e as versões, explica o momento da previsão e a fuga de dados excluída. | Define o alvo e verifica a maioria das colunas. | Não indica a proveniência ou inclui fuga de informação do/alvo futuro. |
| Experiência | Definições limitadas e reproduzíveis; validação/conjunto de teste final e linha de base justificados; regista evidências da execução ou impedimentos explícitos. | Descreve as definições principais, mas não indica alguns limites ou evidências. | Utiliza predefinições não controladas ou inventa uma execução bem-sucedida. |
| Interpretação | Explica a métrica, o desequilíbrio, a incerteza e as explicações não causais. | Apresenta os resultados com uma limitação. | Trata o vencedor da tabela de classificação como prova de segurança no mundo real. |
| Operações | A disponibilização opcional está autorizada; a limpeza de âmbito limitado e os custos residuais são registados ou, com honestidade, planeados, mas não executados. | Inclui a limpeza, mas não tem em conta alguns recursos. | Deixa recursos em execução sem contabilizar os custos ou propõe uma eliminação demasiado abrangente. |

## Aprendizagem adicional opcional

Leia o recurso da Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
para comparar a geração de conteúdo com a previsão de um alvo de classificação tabular.
Este tema separado não é avaliado aqui e não exige qualquer implementação adicional;
mantenha esta tarefa centrada no Azure ML Studio clássico.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->