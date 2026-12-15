# Um experimento reproduzível com o Azure ML SDK v2

## Instruções

Use os dados de insuficiência cardíaca da lição ou proponha outro conjunto de dados tabulares licenciado de
classificação com um alvo explícito e um momento de previsão. Não use
registros privados de pacientes. Prepare um dicionário de dados, a origem, a/licença/e a soma de verificação,
a divisão entre/treino e teste e uma justificativa para excluir vazamento de dados.

Execute os testes locais de/esquema e de carga útil e crie um trabalho AutoML do SDK v2 com
versões de dados explícitas, métrica de validação e configurações limitadas de/tempo de computação.
Explique como você compararia com uma linha de base simples. Mantenha o conjunto de teste final
fora da seleção do modelo.

Somente com workspace, permissões, cota e orçamento aprovados, execute o treinamento e
registre o modelo selecionado. Registre os hashes da origem, da/divisão, a versão dos dados, os IDs dos trabalhos pai
e filho, a versão do ambiente resolvida, a métrica e a versão do modelo.
A implantação HTTPS gerenciada opcional exige aprovação orçamentária separada, verificações válidas de
solicitação/e resposta, além de evidências de limpeza com escopo limitado. Explique as limitações do modelo;
não alegue que se trata de um sistema de previsão clínica ou que os rótulos são garantidos.

Sem acesso, envie as evidências locais e marque cada etapa ao vivo como **bloqueada**.
Uma entrega offline honesta pode atender aos critérios de aprendizagem; ela não representa uma
aprovação na nuvem. Compare seu trabalho com [a referência](solution/notebook.ipynb).

## Rubrica

| Critério | Excelente | Adequado | Precisa melhorar |
| --- | --- | --- | --- |
| Dados/e desenho da avaliação | Cita a licença e a soma de verificação; justifica os recursos, o momento da previsão, a divisão, a métrica e a linha de base. | Define o alvo e a divisão, com algumas limitações. | Vazamento do alvo,/de informações futuras ou ausência de proveniência. |
| Reprodutibilidade/do SDK | Usa o SDK v2, versões explícitas e verificações offline de esquema/e da API aprovadas; registra a linhagem ao vivo ou identifica claramente as etapas bloqueadas. | Cria um trabalho válido e registra a maioria das entradas. | Usa APIs obsoletas ou afirma que etapas não executadas foram aprovadas. |
| Interpretação | Explica a incerteza, o desequilíbrio de classes e o uso do conjunto de retenção sem garantir resultados. | Apresenta os resultados com uma ressalva. | Trata métricas de classificação como validade clínica ou causalidade. |
| Custos/e operações | Usa treinamento sem custo, busca limitada, implantação opcional e comprovante de limpeza com escopo limitado (ou um plano explícito de limpeza não executado). | Descreve a computação e a limpeza, mas não considera os custos residuais. | Deixa recursos pagos sem contabilização ou propõe uma exclusão abrangente. |

## Aprendizado adicional opcional

O curso da Microsoft [IA generativa para iniciantes](https://github.com/microsoft/generative-ai-for-beginners)
oferece um caminho separado para criar aplicativos. Como exercício de leitura sem nota,
compare as perguntas de avaliação dele com as métricas desta tarefa de classificação e com o
conjunto de teste retido. Não substitua o fluxo de trabalho do Azure ML SDK v2 nem implante
recursos adicionais para esta comparação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->