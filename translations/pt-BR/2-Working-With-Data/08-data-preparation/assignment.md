# Avaliando dados de um formulário

Um cliente estava testando um [pequeno formulário](../../../../2-Working-With-Data/08-data-preparation/index.html) para coletar alguns dados básicos sobre sua base de clientes. Ele trouxe as descobertas para que você valide os dados coletados. Você pode abrir a `index.html` página no navegador para dar uma olhada no formulário.

Você recebeu um [conjunto de registros CSV](../../../../data/form.csv) com entradas do formulário e algumas visualizações básicas. O cliente apontou que algumas visualizações parecem incorretas, mas não sabe ao certo como corrigi-las. Você pode explorá-las no [notebook da atividade](assignment.ipynb).

## Instruções

Use as técnicas desta lição para fazer recomendações sobre o formulário, de modo que ele capture informações precisas e consistentes. 

## Rubrica

Excelente | Adequado | Precisa melhorar
--- | --- | -- |
Identifica estados inconsistentes,/meses e problemas de validação do formulário, propõe correções acessíveis, preserva os valores brutos e explica dados ausentes/e entradas ambíguas | Encontra pelo menos dois problemas e sugere correções plausíveis, mas não apresenta evidências ou não lida com ambiguidades | Trata cada grafia distinta como uma nova categoria ou exclui silenciosamente/valores presumidos |

## Abordagem de referência

O HTML é um **exemplo intencionalmente defeituoso**, não é um formulário de produção a ser implantado. Execute o notebook da atividade neste diretório usando o ambiente Python raiz; ele carrega 10 linhas e 3 colunas de `data/form.csv`.

Inspecione os valores únicos de `state` e `birth_month` valores antes da limpeza. Mapeie abreviações verificadas e nomes de estados por extenso para um único valor canônico, normalize os espaços em branco/maiúsculas e minúsculas, e valide os meses em relação a uma lista conhecida. Preserve as colunas brutas, sinalize valores não resolvidos e compare as contagens de antes/depois; os totais das categorias mais as entradas ausentes ainda devem corresponder às dez linhas. Não invente o estado ou o mês de nascimento de uma pessoa.

Recomende rótulos explícitos para os campos, formatos claros, controles de seleção adequados, acesso pelo teclado e mensagens de erro úteis. A validação no navegador melhora o feedback, mas, em um aplicativo real, também deve ser feita no servidor. Colete apenas as informações necessárias para uma finalidade declarada. Envie seu mapeamento, os gráficos revisados e três recomendações justificadas para o formulário; não envie dados reais de clientes.

## Referência do desafio do notebook principal

Para o TODO final separado em `notebook.ipynb`, a linha 13 deve manter `customer_id=13` e `purchase_amount=150.00`, normalize o nome para `Diana Prince`, mapeie `U.S.A.` para `USA`e marque a idade 250 como ausente até que haja esclarecimentos. Acrescente o registro com `pd.concat` e sinalize para revisão ambas as correspondências com o nome normalizado; não descarte a nova compra nem presuma que os dois registros identificam a mesma pessoa. Uma resposta completa explica cada transformação e mantém todos os 13 IDs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->