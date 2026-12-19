# Trabalho de Processamento de Dados em Python

Neste trabalho, vamos pedir-lhe que desenvolva o código que começámos a criar nos nossos desafios. O trabalho consiste em duas partes:

## Modelação da Propagação da COVID-19

 - [ ] Represente graficamente o rácio de crescimento de casos notificados em quatro dias, ao longo de datas correspondentes, para 5 a 6 países; identifique-o como um indicador indireto, não como uma estimativa validada de Rₜ
 - [ ] Veja como o número de mortes e de recuperações se correlaciona com o número de casos de infeção.
 - [ ] Compare as curvas de casos/e de mortes desfasadas e discuta os atrasos e as anomalias nos dados notificados. Explique por que motivo as curvas agregadas não permitem determinar a duração da doença de um indivíduo.
 - [ ] Calcule uma razão descritiva entre mortes notificadas/casos notificados/com tratamento explícito de zeros e valores em falta. Explique por que motivo não se trata de uma taxa de letalidade por infeção e de que forma a deteção incompleta de casos e o acompanhamento afetam essa razão.

## Análise de Artigos sobre a COVID-19

- [ ] Crie uma matriz de coocorrência de diferentes medicamentos e veja quais ocorrem frequentemente em conjunto (ou seja, mencionados no mesmo resumo). Pode modificar o código para criar uma matriz de coocorrência de medicamentos e diagnósticos.
- [ ] Visualize esta matriz com um mapa de calor.
- [ ] Como objetivo adicional, visualize a coocorrência de medicamentos utilizando [um diagrama de cordas](https://en.wikipedia.org/wiki/Chord_diagram). [Esta biblioteca](https://pypi.org/project/chord/) pode ajudar a desenhar um diagrama de cordas.
- [ ] Como outro objetivo adicional, extraia as dosagens de diferentes medicamentos (como **400mg** em *tome 400mg de cloroquina diariamente*) utilizando expressões regulares, e crie um dataframe que apresente diferentes dosagens para diferentes medicamentos. **Nota**: tenha em conta os valores numéricos que estejam próximos do nome do medicamento no texto.

## Grelha de avaliação

Excelente | Satisfatório | A melhorar
--- | --- | -- |
Conclui as quatro tarefas de séries temporais e a coocorrência de medicamentos/em mapa de calor, indica a proveniência dos dados de entrada e as limitações, e verifica invariantes relevantes | Conclui pelo menos quatro tarefas principais, com gráficos legíveis e algumas limitações | Menos de quatro tarefas principais ou conclusões médicas/causais não sustentadas por estes dados |

Os objetivos adicionais são opcionais e não são necessários para obter a classificação máxima. Utilize os resumos sintéticos predefinidos ou uma versão real do CORD-19 claramente identificada; nunca apresente resultados sintéticos como conclusões biomédicas.

## Verificações de referência

Para medicamentos/coocorrência de medicamentos, crie uma matriz binária de presença `present = df[medications].gt(0).to_numpy(dtype=int)` e calcule `present.T @ present`. O resultado é uma matriz de 11 × 11, simétrica e não negativa, cuja diagonal é igual ao número de resumos que mencionam cada medicamento. As menções repetidas num mesmo resumo contam apenas uma vez.

Para a COVID-19, cada país/tem de ter um agregado por data igual à soma das linhas das respetivas províncias. Mantenha como valores em falta as janelas de crescimento quando os denominadores são zero ou as correções dos dados notificados são negativas. Indique as datas reais dos instantâneos dos dados e distinga as contagens históricas notificadas das condições atuais. Uma boa explicação da incerteza é mais importante do que uma curva visualmente suave.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->