# Dobit od gaziranih pića

## Upute

U [proračunskoj tablici Coca Cola Co](../../../../2-Working-With-Data/06-non-relational/CocaColaCo.xlsx) nedostaju neki izračuni. Najprije otvorite zasebnu kopiju u Excelu ili LibreOffice Calcu. Osnovno oduzimanje i `AVERAGE` podržani su u oba programa, iako se oblikovanje može razlikovati. Makronaredbe ostavite onemogućenima; za ovu vježbu nisu potrebne.

Vaš je zadatak:

1. Izračunajte bruto dobit za FY '15, '16, '17 i '18
    - Bruto dobit = neto poslovni prihodi − trošak prodane robe
1. Izračunajte prosjek svih bruto dobiti. Pokušajte to učiniti pomoću funkcije.
    - Prosjek = zbroj bruto dobiti podijeljen brojem fiskalnih godina (10)
    - Dokumentacija za funkciju [AVERAGE](https://support.microsoft.com/en-us/office/average-function-047bac88-d466-426c-a32b-8f33eb960cf6)

[Zahvala Yiyi Wang za izvor podataka](https://www.kaggle.com/yiyiwang0826/cocacola-excel)

## Kriteriji ocjenjivanja

Izvrsno | Zadovoljavajuće | Potrebno poboljšanje
--- | --- | -- |
Sve četiri nedostajuće dobiti izračunate su formulama, desetogodišnji prosjek obuhvaća deset brojčanih vrijednosti dobiti, a jedan je rezultat neovisno provjeren | Dobiti i prosjek točni su, ali nedostaju formule ili neovisna provjera | Nedostaju godine, oduzimanje je netočno ili prosjek obuhvaća pogrešan raspon |

## Referentna metoda

U stupac svake fiskalne godine unesite `=<revenue cell>-<cost cell>` u njezin redak bruto dobiti, a zatim ispunite ćelije za četiri nedostajuće godine. Za sažetak upotrijebite `=AVERAGE(<ten gross-profit cells>)` i provjerite sadrži li raspon deset brojčanih vrijednosti, a ne oznake ili prazne ćelije. Odaberite popunjenu ćeliju i provjerite upućuju li reference na **istu godinu**. `SUM` Zbroj tih deset dobiti podijeljen s 10 trebao bi odgovarati `AVERAGE`.

U priloženoj radnoj knjizi unesite `=I4-I5` u `I6` pa ispunite do `L6`. Očekivane dobiti (milijuna USD) su **26,812**, **25,398**, **22,155**, odnosno **20,086**. U `C8`, `=AVERAGE(C6:L6)` daje **25.061,2 milijuna USD**. Provjerite `=SUM(C6:L6)/10` neovisno. Te se vrijednosti odnose na FY 2009–2018, a ne na trenutačno financijsko stanje tvrtke.

Spremite zasebnu dovršenu radnu knjigu i predajte četiri dobiti, desetogodišnji prosjek, reference formula te snimku zaslona ili pristupačan izvoz teksta. Uspješno otvaranje ZIP arhive ne potvrđuje da su formule ponovno izračunate.

Za ponovljive provjere održavatelja pokrenite `python 2-Working-With-Data/tests/validate_spreadsheets.py` iz korijenske mape repozitorija uz LibreOffice Calc i Poppler (`pdftotext` i `pdftoppm`) instalirane. Postupak dovršava i ponovno izračunava privremene kopije, mijenja jedan ulazni prihod kako bi provjerio ažuriraju li se ovisni rezultati te zasebno provjerava primjer grafikona iz lekcije 16. Izvješća i izrađeni artefakti spremaju se u `2-Working-With-Data/tests/artifacts/spreadsheets-*`. Ova headless provjera u Calcu ne jamči kompatibilnost s korisničkim sučeljem programa Excel niti popunjava izvornu radnu knjigu polaznika.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->