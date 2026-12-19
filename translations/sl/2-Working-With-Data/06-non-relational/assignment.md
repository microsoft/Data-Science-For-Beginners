# Dobički družbe Soda

## Navodila

V [preglednici Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) manjkajo nekateri izračuni. Najprej odprite ločeno kopijo v Excelu ali LibreOffice Calc. Osnovno odštevanje in `AVERAGE` sta podprta v obeh, čeprav se lahko oblikovanje razlikuje. Makre pustite onemogočene; ta vaja jih ne potrebuje.

Vaša naloga je:

1. Izračunajte bruto dobiček za poslovna leta '15, '16, '17 in '18
    - Bruto dobiček = neto poslovni prihodki − stroški prodanega blaga
1. Izračunajte povprečje vseh bruto dobičkov. Poskusite to narediti s funkcijo.
    - Povprečje = vsota bruto dobičkov, deljena s številom poslovnih let (10)
    - Dokumentacija o [funkciji AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Zasluge za vir podatkov: Yiyi Wang](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Merila ocenjevanja

Odlično | Zadostno | Potrebne so izboljšave
--- | --- | -- |
Vsi štirje manjkajoči dobički so izračunani s formulami, desetletno povprečje se sklicuje na deset številskih vrednosti dobička, eden od rezultatov pa je neodvisno preverjen | Dobički in povprečje so pravilni, vendar manjkajo formule ali neodvisno preverjanje | Manjkajo leta, odštevanje je napačno ali pa je povprečje izračunano za napačen obseg |

## Postopek za preverjanje

Za vsak stolpec poslovnega leta vnesite `=<revenue cell>-<cost cell>` v njegovo vrstico za bruto dobiček, nato pa formulo povlecite čez štiri manjkajoča leta. Za povzetek uporabite `=AVERAGE(<ten gross-profit cells>)` in preverite, ali obseg vsebuje deset številskih vrednosti, ne pa oznak ali praznih celic. Izberite celico z vneseno formulo in preverite, ali se sklici nanašajo na **isto leto**. `SUM` Povprečje `AVERAGE`.

V priloženem delovnem zvezku vnesite `=I4-I5` v `I6` in povlecite do `L6`. Pričakovani dobički (milijonov USD) so **26,812**, **25,398**, **22,155**, in **20,086**. V `C8`, `=AVERAGE(C6:L6)` znaša **25.061,2 milijona USD**. Preverite `=SUM(C6:L6)/10` neodvisno. Te vrednosti opisujejo poslovna leta 2009–2018 in ne prikazujejo trenutnega finančnega stanja podjetja.

Shranite ločen izpolnjen delovni zvezek in oddajte štiri dobičke, desetletno povprečje, sklice v formulah ter posnetek zaslona ali dostopen besedilni izvoz. Uspešno odpiranje vsebnika ZIP ne potrjuje, da so bile formule znova izračunane.

Za ponovljive preglede vzdrževalcev zaženite `python 2-Working-With-Data/tests/validate_spreadsheets.py` iz korenske mape repozitorija z nameščenima programoma LibreOffice Calc in Poppler (`pdftotext` ter `pdftoppm`) nameščenima. Postopek ustvari in ponovno izračuna začasne kopije, spremeni en vhodni podatek o prihodkih, da preveri posodobitev odvisnih rezultatov, ter ločeno preveri primer grafikona iz lekcije 16. Poročila in izrisani artefakti bodo shranjeni v `2-Working-With-Data/tests/artifacts/spreadsheets-*`. To preverjanje s programom Calc v brezglavnem načinu ne zagotavlja združljivosti z uporabniškim vmesnikom Excela in ne izpolni izvirnega delovnega zvezka učenca.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->