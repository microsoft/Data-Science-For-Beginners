# Plano e avaliação de um experimento de classificação low-code

## Instruções

Use o conjunto de dados da aula ou proponha um conjunto de dados tabular licenciado e não privado.
Descreva o alvo, o momento da previsão e a fonte da/licença, os tipos de coluna e os riscos de
vazamento. Prepare dados separados para treinamento e teste final e justifique uma métrica de avaliação
e uma linha de base simples.

Configure (ou, sem acesso, documente) um trabalho do AutoML do Azure ML Studio com escopo limitado:
dados versionados, mínimo de zero e máximo de/um nó de treinamento, um teste simultâneo e
limites explícitos de tempo e/de tentativas. A execução ao vivo exige um workspace aprovado, funções,
cota e orçamento. Registre os dados reais/do modelo,/do ambiente,/IDs do trabalho e métricas somente
se você o executou; caso contrário, marque essas etapas como **bloqueadas**.

A implantação gerenciada por HTTPS é opcional e tem orçamento separado. Se realizada,
verifique a solicitação autenticada quanto ao/formato da resposta e ao tratamento de entradas malformadas, avalie
o conjunto final de teste sem reajustar, e verifique a limpeza com escopo limitado. Explique por que o
modelo não é uma ferramenta clínica. Não afirme que um algoritmo ou rótulo específico é
garantido.

## Rubrica

| Critério | Exemplar | Adequado | Precisa melhorar |
| --- | --- | --- | --- |
| Contrato de dados | Cita a licença da/fonte, verifica o esquema e as versões, explica o momento da previsão e o vazamento excluído. | Define o alvo e verifica a maioria das colunas. | Não informa a procedência ou inclui vazamento do/alvo futuro. |
| Experimento | Configurações reproduzíveis e limitadas, validação justificada,/conjunto de teste isolado e linha de base; registra evidências ao vivo ou impedimentos explícitos. | Descreve as configurações principais, mas não inclui alguns limites ou evidências. | Usa configurações padrão sem controle ou inventa uma execução bem-sucedida. |
| Interpretação | Explica a métrica, o desequilíbrio, a incerteza e as explicações não causais. | Apresenta resultados com uma limitação. | Trata o vencedor de um placar como prova de segurança no mundo real. |
| Operações | A disponibilização opcional é autorizada; a limpeza com escopo limitado e os custos residuais são registrados ou planejados honestamente, mas não executados. | Inclui a limpeza, mas não considera alguns recursos. | Deixa recursos em execução sem contabilizá-los ou propõe exclusão ampla. |

## Aprendizado adicional opcional

Leia o material da Microsoft [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners)
para comparar a geração de conteúdo com a previsão de um alvo de classificação tabular.
Este tópico separado não é avaliado aqui e não exige nenhuma implantação adicional;
mantenha esta tarefa focada no Azure ML Studio clássico.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->