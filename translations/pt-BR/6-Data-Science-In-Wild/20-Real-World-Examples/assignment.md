# Explore um conjunto de dados do Planetary Computer

## Instruções

Use o [Catálogo](https://planetarycomputer.microsoft.com/catalog) e o
[Explorer](https://planetarycomputer.microsoft.com/explore) para investigar um
pequeno exemplo reproduzível de sustentabilidade. Não é necessária uma assinatura do Azure, uma conta
de aplicativo nem um Hub gerenciado para esta atividade básica.

1. Leia o [guia do Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   e a descrição, a licença, os provedores, as unidades e a resolução de uma coleção.
2. Selecione [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   ou outra coleção documentada. Para um exemplo delimitado, use a área de
   Seattle (longitude de -122,4 a -122,2; latitude de 47,5 a 47,7) e julho de 2023.
3. Renderize uma única cena antes de ampliar a consulta. Registre a coleção/ID do item,
   caixa delimitadora, datas e bandas selecionadas/escala de cores e data de acesso. Não
   baixe uma coleção inteira.
4. Inclua uma captura de tela e uma descrição em texto das mesmas evidências visíveis.
   Diferencie suas observações das hipóteses que exigem mais dados.

### Alternativa com metadados públicos

O exemplo a seguir, em Python com a biblioteca padrão, lê no máximo uma página com um
item. Ele exige internet, mas não requer login nem computação paga. Ele não baixa
rasters de satélite nem comprova que o Explorer os renderizou.

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

parameters = urlencode({
    "collections": "landsat-c2-l2",
    "bbox": "-122.4,47.5,-122.2,47.7",
    "datetime": "2023-07-01T00:00:00Z/2023-07-31T23:59:59Z",
    "limit": 1,
})
url = "https://planetarycomputer.microsoft.com/api/stac/v1/search?" + parameters
with urlopen(url, timeout=30) as response:
    items = json.load(response)["features"]
for item in items:
    print(item["id"], item["properties"]["datetime"], item["bbox"])
    preview = item["assets"].get("rendered_preview")
    if preview:
        print(preview["href"])
```

Esta consulta retornou `LC08_L2SP_046027_20230731_02_T1` durante a revisão de 11 de dezembro de 2026.
A ordenação ou o conteúdo do Catálogo podem mudar; registre o item que você
receber, em vez de forçar aquele ID. A área de cobertura de uma cena pode se estender além da
caixa delimitadora solicitada. Os metadados descrevem uma observação, não uma
conclusão ambiental.

Abra o link de visualização HTTPS retornado para ver essa única cena sem baixar
suas bandas raster em resolução total. O PNG de 1,24 MB do exemplo foi obtido e
inspecionado visualmente durante a revisão: ele mostra água, áreas urbanizadas, vegetação,
montanhas e nuvens brilhantes dispersas/neve. Essas observações não comprovam
as bandas vermelhas,/verdes,/azuis e as
configurações de cores no link retornado; a verificação de aceitação interativa do Explorer é uma etapa
separada.

### Alternativa offline

Se o serviço, o navegador ou a rede estiver indisponível, use esta ilustração histórica do
Explorer. Identifique-a como **ilustração histórica, não uma consulta recente**.
Descreva apenas o que está visível; indique como desconhecidos a coleção, a/data e os/detalhes das bandas, e explique o que você precisaria verificar. Você pode responder às mesmas cinco
perguntas, mas não deve afirmar que houve uma nova medição ambiental nem uma
validação atual da interface
.

![Interface histórica do Planetary Computer Explorer usada para a análise crítica offline](../../../../translated_images/pt-BR/planetary-computer-explorer.c1e95a9b053167d6.webp)

## Sua tarefa

Responda às cinco perguntas:

1. Quais características, unidades e cobertura espacial e/temporal o conjunto de dados tem?
2. Quais observações a visualização permite fazer e o que continua sendo uma hipótese?
3. Como essas observações poderiam contribuir para uma questão de sustentabilidade?
4. Quais limitações decorrem da resolução, das nuvens, da amostragem, do intervalo de datas ou da renderização?
5. Que visualização alternativa ajudaria e de quais dados adicionais ela precisaria?

## Atividade complementar opcional

Use o notebook de exemplo documentado da coleção em **sua máquina local** para
explorar um pequeno subconjunto e criar a visualização alternativa. Leia antes os requisitos de
dependências, tamanho do download e licenciamento. URLs de ativos assinadas
podem expirar; use o fluxo de trabalho documentado de assinatura do Planetary Computer em vez de
publicar tokens. O processamento na nuvem não é necessário nem autorizado por
esta atividade.

## Rubrica

| Excelente | Adequado | Precisa melhorar |
| --- | --- | --- |
| Responde às cinco perguntas; registra a consulta reproduzível/e as opções de renderização ou identifica claramente a alternativa offline; cita a licença/e o provedor; diferencia observações, incerteza e hipóteses de sustentabilidade; fornece uma alternativa em texto. | Responde às cinco perguntas com uma fonte e algumas limitações, mas faltam detalhes sobre a reprodutibilidade ou a interpretação. | Omite perguntas ou atribuição, apresenta a imagem histórica como evidência recente ou tira conclusões não sustentadas pela visualização. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->