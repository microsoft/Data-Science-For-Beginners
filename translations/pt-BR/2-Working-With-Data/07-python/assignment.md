# Trabalho de processamento de dados em Python

Neste trabalho, pediremos que você desenvolva o código que começamos a criar nos desafios. O trabalho consiste em duas partes:

## Modelagem da propagação da COVID-19

 - [ ] Plote a razão de crescimento de casos notificados ao longo de quatro dias para 5 a 6 países, usando datas correspondentes; identifique-a como uma aproximação, não como uma estimativa validada de Rₜ
 - [ ] Veja como o número de mortes e de recuperações se correlaciona com o número de casos de infecção.
 - [ ] Compare as curvas deslocadas de casos/de óbitos e discuta atrasos e anomalias nos registros. Explique por que curvas agregadas não permitem determinar a duração da doença de uma pessoa.
 - [ ] Calcule uma razão descritiva de óbitos notificados/casos notificados/com tratamento explícito de zeros e valores ausentes. Explique por que ela não é uma taxa de letalidade por infecção e como a detecção incompleta de casos e o acompanhamento incompleto a afetam.

## Análise de artigos sobre a COVID-19

- [ ] Crie uma matriz de coocorrência de diferentes medicamentos e veja quais costumam aparecer juntos (isto é, mencionados em um mesmo resumo). Você pode modificar o código que cria a matriz de coocorrência de medicamentos e diagnósticos.
- [ ] Visualize essa matriz usando um mapa de calor.
- [ ] Como objetivo extra, visualize a coocorrência de medicamentos usando [um diagrama de cordas](https://en.wikipedia.org/wiki/Chord_diagram). [Esta biblioteca](https://pypi.org/project/chord/) pode ajudar você a desenhar um diagrama de cordas.
- [ ] Como outro objetivo extra, extraia as dosagens de diferentes medicamentos (como **400mg** em *tome 400mg de cloroquina diariamente*) usando expressões regulares e crie um dataframe que mostre diferentes dosagens para diferentes medicamentos. **Observação**: considere valores numéricos que estejam próximos ao nome do medicamento no texto.

## Critérios de avaliação

Excelente | Adequado | Precisa melhorar
--- | --- | -- |
Conclui as quatro tarefas de séries temporais e a coocorrência de medicamentos/mapa de calor, informa a proveniência dos dados de entrada e suas limitações, e verifica invariantes relevantes | Conclui pelo menos quatro tarefas principais com gráficos legíveis e algumas limitações | Menos de quatro tarefas principais ou conclusões médicas/causais não sustentadas por esses dados |

Os objetivos extras são opcionais e não são necessários para obter a nota máxima. Trabalhe com os resumos sintéticos padrão ou com uma versão real do CORD-19 identificada explicitamente; nunca apresente resultados sintéticos como descobertas biomédicas.

## Verificações de referência

Para medicamentos/coocorrência de medicamentos, forme uma matriz binária de presença `present = df[medications].gt(0).to_numpy(dtype=int)` e calcule `present.T @ present`. O resultado é 11 × 11, simétrico, não negativo, e sua diagonal equivale ao número de resumos que mencionam cada medicamento. Menções repetidas em um mesmo resumo contam apenas uma vez.

Para a COVID, cada agregado de país/data deve ser igual à soma das linhas de suas províncias. Mantenha como ausentes as janelas de razão de crescimento quando os denominadores forem zero ou as correções dos registros forem negativas. Informe as datas reais do instantâneo e diferencie as contagens históricas registradas das condições atuais. Uma boa explicação da incerteza é mais importante do que uma curva visualmente suave.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->