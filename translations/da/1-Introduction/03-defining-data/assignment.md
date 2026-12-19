# Klassifikation af datasæt

## Instruktioner

Følg anvisningerne i denne opgave for at identificere og klassificere dataene med én af hver af følgende datatyper:

**Strukturtyper**: Strukturerede, semistrukturerede eller ustrukturerede

**Værdityper**: Kvalitative eller kvantitative 

**Kildetyper**: Primære eller sekundære

Angiv, hvis perspektiv du anlægger, og hvilke felter du klassificerer. Giv en begrundelse på én sætning for hvert valg; felter med blandede datatyper og velbegrundede alternativer er velkomne. Filtypen bestemmer ikke i sig selv svaret.

1. En virksomhed er blevet opkøbt og har nu et moderselskab. Dataforskerne har modtaget et regneark med kundernes telefonnumre fra moderselskabet. 

Strukturtype:

Værditype: 

Kildetype: 

---

2. Et smartur har indsamlet pulsdata fra den person, der bærer det, og rådataene er i JSON-format.

Strukturtype:

Værditype: 

Kildetype: 

---

3. En arbejdspladsundersøgelse af medarbejdernes trivsel, som er gemt i en CSV-fil. 

Strukturtype:

Værditype: 

Kildetype: 

---

4. Astrofysikere tilgår en database over galakser, som er indsamlet af en rumsonde. Dataene indeholder antallet af planeter i hver galakse.

Strukturtype:

Værditype: 

Kildetype: 

---

5. En app til privatøkonomi bruger API'er til at oprette forbindelse til en brugers finansielle konti for at beregne brugerens nettoformue. Brugeren kan se alle sine transaktioner i rækker og kolonner, og formatet ligner et regneark.

Strukturtype:

Værditype: 

Kildetype: 

## Bedømmelseskriterier

Fremragende | Tilstrækkeligt | Kræver forbedring
--- | --- | -- |
Klassificerer alle fem scenarier, forklarer felttyper og undersøgerens perspektiv og begrunder tvetydigheder | Giver velbegrundede klassifikationer og begrundelser for mindst tre scenarier | Giver ubegrundede betegnelser eller behandler færre end tre scenarier |

## Eksempler på begrundelser

1. **Kundernes telefonnumre**: struktureret regneark; kvalitative identifikatorer; sekundære for de analytikere, der modtager dem. Aritmetik på telefonnumre giver ikke mening.
2. **Målinger fra ur**: semistruktureret JSON (eller struktureret, hvis et fast skema håndhæves); kvantitativ puls samt tidsstempler; primære for en person, der indsamler målinger til denne undersøgelse, sekundære for en forsker, der genbruger dem.
3. **Trivselsundersøgelse**: struktureret CSV; ordinale kategorier for vurderingsskalaer og kvalitativ fritekst. Resultater kræver en velbegrundet analyse frem for en antagelse om lige store afstande mellem kategorierne. Primære for det team, der gennemfører undersøgelsen; sekundære, når de genbruges.
4. **Galaksedatabase**: struktureret tabel; kvantitative tællinger samt kategoriske galakseidentifikatorer; primære for den indsam­lende missions undersøgelse, sekundære for andre analytikere. Om målingerne faktisk understøtter de angivne planetantal, er et separat spørgsmål om datakvalitet.
5. **App til privatøkonomi**: struktureret transaktionstabel med kvantitative beløb, kvalitative kontoidentifikatorer og tidsangivelser. De er som regel sekundære i appens analyse, fordi banken indsamlede transaktionerne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->