# Datová věda v cloudu

![obrázek mraku](../../../translated_images/cs/cloud-picture.f5526de3c6c6387b.webp)

> Foto od [Jelleke Vanooteghem](https://unsplash.com/@ilumire) z [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

Když objem dat nebo trénovacích úloh přesáhne možnosti notebooku, mohou pomoci cloudové zdroje.
Tyto tři lekce představují cloud a poté se věnují klasické tabulkové
klasifikaci pomocí Azure Machine Learning Studio a podporované sady Python SDK
v2 (`azure-ai-ml`). Historický soubor dat o srdečním selhání zaznamenává **úmrtí během
sledování u pacientů se srdečním selháním**, nikoli srdeční infarkty ani vznik
srdečního selhání. Jde o výukový příklad, nikoli o nástroj pro klinické rozhodování.

Obě cesty sdílejí datové/schéma a volitelné spravované nasazení přes HTTPS.
Příprava v místním prostředí a kontroly objektů SDK nevyžadují účet Azure. Živé trénování
a nasazení vyžadují výslovné schválení pracovního prostoru, oprávnění, kvóty a rozpočtu;
nebyly **ověřeny** offline kontrolami.

![schéma projektu](../../../translated_images/cs/project-schema.420e56d495624541.webp)

## Témata

1. [Proč využívat cloud pro datovou vědu?](17-Introduction/README.md)
2. [Datová věda v cloudu: přístup „s minimem kódu/nebo bez kódu“ ](18-Low-Code/README.md)
3. [Datová věda v cloudu: přístup „Azure ML SDK“ ](19-Azure/README.md)

## Volitelné další vzdělávání

Od Microsoftu [Generativní AI pro začátečníky](https://github.com/microsoft/generative-ai-for-beginners)
se dozvíte, jak vytvářet aplikace generativní AI. Jde o samostatnou, volitelnou vzdělávací
cestu, která není předpokladem ani náhradou klasického tabulkového strojového učení v tomto modulu
pomocí Azure Machine Learning Studio a SDK v2.

## Poděkování

Tyto lekce napsaly s ☁️ a 💕 [Maud Levy](https://twitter.com/maudstweets) a [Tiffany Souterre](https://twitter.com/TiffanySouterre)

Cloudové příklady využívají soubor dat [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
s licencí [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
Lekce 19 uvádí přesný zdrojový soubor a kontrolní součet použité v obou cloudových
lekcích. Soubor dat má také [zrcadlo na Kaggle, které sdílí Larxel](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
tiše nenahrazujte bajty ověřeného zdroje bajty ze zrcadla.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->