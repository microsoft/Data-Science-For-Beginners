# Avaliar dados de um formulário

Um cliente tem estado a testar um [pequeno formulário](../../../../2-Working-With-Data/08-data-preparation/index.html) para recolher alguns dados básicos sobre a sua base de clientes. Trouxe-lhe os resultados para validar os dados recolhidos. Pode abrir a `index.html` página no navegador para ver o formulário.

Foi-lhe fornecido um [conjunto de registos CSV](../../../../data/form.csv) que contém entradas do formulário, bem como algumas visualizações básicas. O cliente indicou que algumas visualizações parecem incorretas, mas não sabe ao certo como as corrigir. Pode explorar o [bloco de notas do trabalho](assignment.ipynb).

## Instruções

Utilize as técnicas desta lição para fazer recomendações sobre o formulário, de modo a que este recolha informações precisas e consistentes. 

## Grelha de avaliação

Excelente | Adequado | A melhorar
--- | --- | -- |
Identifica estados inconsistentes/, meses e problemas de validação do formulário, propõe correções acessíveis, preserva os valores originais e explica os registos em falta ou/ambíguos | Identifica pelo menos dois problemas e sugere soluções plausíveis, mas sem evidências ou sem abordar a ambiguidade | Trata cada grafia diferente como uma nova categoria ou elimina silenciosamente/valores presumidos |

## Abordagem de referência

O HTML é um **exemplo deliberadamente defeituoso**, e não um formulário de produção a implementar. Execute o bloco de notas do trabalho neste diretório, usando o ambiente Python da raiz; este carrega 10 linhas e 3 colunas de `data/form.csv`.

Inspecione os valores de `state` e `birth_month` únicos antes da limpeza. Associe as abreviaturas verificadas e os nomes completos dos estados a um único valor canónico, normalize os espaços em branco/e a capitalização, e valide os meses com base numa lista conhecida. Preserve as colunas originais, assinale os valores por resolver e compare as contagens de antes/e depois; os totais das categorias, juntamente com os valores em falta, devem continuar a corresponder às dez linhas. Não invente o estado nem o mês de nascimento de uma pessoa.

Recomende rótulos explícitos para os campos, formatos claros, controlos de seleção adequados, acesso por teclado e mensagens de erro úteis. A validação no navegador melhora a resposta ao utilizador, mas, numa aplicação real, tem de ser repetida no servidor. Recolha apenas as informações necessárias para uma finalidade declarada. Entregue o seu mapeamento, os gráficos revistos e três recomendações justificadas para o formulário; não entregue dados reais de clientes.

## Referência do desafio do bloco de notas principal

Para o TODO final separado em `notebook.ipynb`, a linha 13 deve manter `customer_id=13` e `purchase_amount=150.00`, normalize o nome para `Diana Prince`, associe `U.S.A.` a `USA`e assinale a idade 250 como valor em falta, até ser esclarecida. Acrescente o registo com `pd.concat` e assinale para revisão ambas as correspondências de nomes normalizados; não elimine a nova compra nem parta do princípio de que os dois registos dizem respeito à mesma pessoa. Uma resposta completa explica cada transformação e mantém os 13 IDs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->