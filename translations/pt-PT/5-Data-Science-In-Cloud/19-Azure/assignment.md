# Uma experiência reproduzível com o SDK v2 do Azure ML

## Instruções

Utilize os dados sobre insuficiência cardíaca da lição ou proponha outro conjunto de dados tabulares licenciado
para classificação, com um alvo explícito e um momento de previsão. Não utilize
registos privados de pacientes. Prepare um dicionário de dados, a fonte/licença/soma de verificação,
treino/conjunto de teste e uma justificação para excluir a fuga de informação.

Execute os testes locais do esquema/e construa uma tarefa AutoML do SDK v2 com
versões de dados explícitas, uma métrica de validação e definições de tempo de computação/limitadas.
Explique como faria a comparação com uma linha de base simples. Mantenha o conjunto de teste final
fora da seleção do modelo.

Apenas com uma área de trabalho, permissões, quota e orçamento aprovados, execute o treino e
registe o modelo selecionado. Registe o hash da fonte/e das divisões, a versão dos dados, o ID da tarefa principal
e das tarefas subordinadas, a versão do ambiente resolvida, a métrica e a versão do modelo.
A implementação HTTPS gerida opcional requer aprovação de orçamento separada, verificações válidas do pedido
e da resposta/e comprovativos de limpeza com âmbito limitado. Explique as limitações do modelo;
não afirme que se trata de um sistema de previsão clínica nem que os rótulos são garantidos.

Sem acesso, entregue as provas locais e assinale cada etapa em produção como **bloqueada**.
Uma entrega honesta realizada offline pode cumprir os critérios de aprendizagem; não constitui
uma aprovação na cloud. Compare o seu trabalho com [a solução de referência](solution/notebook.ipynb).

## Grelha de avaliação

| Critério | Excelente | Adequado | A melhorar |
| --- | --- | --- | --- |
| Dados/conceção da avaliação | Indica a licença e a soma de verificação; justifica as variáveis, o momento de previsão, a divisão, a métrica e a linha de base. | Define o alvo e a divisão, assinalando algumas limitações. | Inclui fuga do alvo/ou informação futura, ou não indica a proveniência. |
| Reprodutibilidade/do SDK | Utiliza o SDK v2, versões explícitas e verificações offline do esquema/e da API aprovadas; regista a linhagem em produção ou identifica claramente as etapas bloqueadas. | Constrói uma tarefa válida e regista a maioria das entradas. | Utiliza APIs obsoletas ou afirma que etapas não executadas foram concluídas com êxito. |
| Interpretação | Explica a incerteza, o desequilíbrio entre classes e a utilização do conjunto de teste isolado, sem garantir resultados. | Apresenta resultados com uma limitação. | Interpreta métricas de ordenação como validade clínica ou causalidade. |
| Custos/operações | Utiliza treino com custo zero, pesquisa limitada, disponibilização opcional e comprovativo de limpeza com âmbito limitado (ou um plano explícito de limpeza não executado). | Descreve a computação e a limpeza, mas não considera os custos residuais. | Deixa recursos pagos sem contabilização ou propõe uma eliminação abrangente. |

## Aprendizagem adicional opcional

A [IA Generativa para Principiantes](https://github.com/microsoft/generative-ai-for-beginners)
da Microsoft oferece um percurso separado para a criação de aplicações. Como exercício de leitura sem avaliação,
compare as perguntas de avaliação com as métricas desta tarefa de classificação e com o
conjunto de teste reservado. Não substitua o fluxo de trabalho do SDK v2 do Azure ML nem implemente
recursos adicionais para esta comparação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->