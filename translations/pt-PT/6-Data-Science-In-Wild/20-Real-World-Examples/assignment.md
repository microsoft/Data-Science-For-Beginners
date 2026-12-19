# Explore um conjunto de dados do Planetary Computer

## Instruções

Utilize o [Catálogo](https://planetarycomputer.microsoft.com/catalog) e o
[Explorer](https://planetarycomputer.microsoft.com/explore) para investigar um
pequeno exemplo de sustentabilidade reproduzível. Não é necessária uma subscrição ou conta Azure,
uma aplicação nem um Hub gerido para esta atividade principal.

1. Leia o [guia do Explorer](https://planetarycomputer.microsoft.com/docs/overview/explorer/)
   e a descrição de uma coleção, a licença, os fornecedores, as unidades e a resolução.
2. Selecione [Landsat Collection 2 Level-2](https://planetarycomputer.microsoft.com/catalog/landsat-c2-l2)
   ou outra coleção documentada. Para um exemplo delimitado, utilize a área de Seattle,
   a (longitude -122.4 a -122.2; latitude 47.5 a 47.7) e julho de 2023.
3. Apresente uma única cena antes de expandir a consulta. Registe o ID do item da coleção,/a
   caixa delimitadora, as datas, as bandas selecionadas,/a escala de cores e a data de acesso. Não
   transfira uma coleção inteira.
4. Inclua uma captura de ecrã e uma descrição textual das mesmas evidências visíveis.
   Distinga as suas observações das hipóteses que exigem mais dados.

### Alternativa com metadados públicos

O exemplo seguinte, em Python e utilizando apenas a biblioteca padrão, lê no máximo uma página com um
item. Requer acesso à Internet, mas não exige início de sessão nem computação paga. Não transfere
imagens de satélite em formato raster nem comprova que o Explorer as apresentou.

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

Esta consulta devolveu `LC08_L2SP_046027_20230731_02_T1` durante a revisão de 11 de dezembro de 2026
A ordenação ou o conteúdo do Catálogo podem mudar; registe o item que realmente
obtiver em vez de impor esse ID. A área de cobertura de uma cena pode estender-se para além da
caixa delimitadora solicitada. Os metadados descrevem uma observação, não uma
conclusão ambiental.

Abra a ligação HTTPS de pré-visualização devolvida para ver essa cena sem transferir
as bandas raster na resolução máxima. O PNG de 1,24 MB do exemplo foi obtido e
inspecionado visualmente durante a revisão: mostra água, áreas urbanizadas, vegetação,
montanhas e nuvens brilhantes dispersas/neve. Estas observações não comprovam
alterações no uso do solo nem uma tendência climática. Registe as bandas/verde/e azul selecionadas para o vermelho, bem como as
definições de cor na ligação devolvida; a validação da aceitação interativa no Explorer continua a ser uma
verificação separada.

### Alternativa offline

Se o serviço, o browser ou a rede não estiverem disponíveis, utilize esta ilustração histórica do
Explorer incluída. Identifique-a como **ilustração histórica, não como uma consulta recente**.
Descreva apenas o que é visível; assinale como desconhecidos a coleção, a/data/e os detalhes das bandas;
desconhecidos, e explique o que teria de verificar. Pode responder às mesmas cinco
perguntas, mas não pode afirmar que houve uma nova medição ambiental nem que a interface atual foi
validada.

![Interface histórica do Explorer do Planetary Computer utilizada para a análise crítica offline](../../../../translated_images/pt-PT/planetary-computer-explorer.c1e95a9b053167d6.webp)

## A sua tarefa

Responda às cinco perguntas:

1. Que características, unidades e cobertura espacial e/temporal tem o conjunto de dados?
2. Que observações são sustentadas pela visualização e o que continua a ser uma hipótese?
3. Como poderiam essas observações contribuir para uma questão de sustentabilidade?
4. Que limitações decorrem da resolução, das nuvens, da amostragem, do intervalo de datas ou da apresentação?
5. Que visualização alternativa seria útil e de que dados adicionais necessitaria?

## Extensão opcional

Utilize o notebook de exemplo documentado da coleção no **seu computador local** para
explorar um pequeno subconjunto e criar a visualização alternativa. Leia primeiro os requisitos
de dependências, dimensão das transferências e licenciamento. Os URLs de recursos assinados
podem expirar; utilize o fluxo de trabalho documentado de assinatura do Planetary Computer em vez de
publicar tokens. O processamento na nuvem não é necessário nem está autorizado por
este trabalho.

## Grelha de avaliação

| Excelente | Adequado | A melhorar |
| --- | --- | --- |
| Responde às cinco perguntas; regista a consulta reproduzível e as/opções de apresentação ou identifica claramente a alternativa offline; cita a licença e o/fornecedor; distingue observações, incerteza e hipóteses de sustentabilidade; apresenta uma alternativa textual. | Responde às cinco perguntas com uma fonte e algumas limitações, mas a reprodutibilidade ou a interpretação carece de pormenor. | Omite perguntas ou atribuição, apresenta a imagem histórica como evidência recente ou tira conclusões não sustentadas pela visualização. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->