# Razvrščanje naborov podatkov

## Navodila

Sledite navodilom v tej nalogi, da prepoznate in razvrstite podatke z uporabo po enega od naslednjih tipov podatkov:

**Vrste strukture**: strukturirani, polstrukturirani ali nestrukturirani

**Vrednostni tipi**: kvalitativni ali kvantitativni 

**Vrste virov**: primarni ali sekundarni

Navedite, s katere perspektive izhajate in katera polja razvrščate. Za vsako izbiro navedite enostavčen razlog; upoštevate lahko tudi mešana polja in utemeljene alternative. Odgovora ne določa zgolj datotečna pripona.

1. Podjetje je bilo prevzeto in ima zdaj matično družbo. Podatkovni znanstveniki so od matične družbe prejeli preglednico s telefonskimi številkami strank. 

Vrsta strukture:

Vrednostni tip: 

Vrsta vira: 

---

2. Pametna ura zbira podatke o srčnem utripu svojega uporabnika, surovi podatki pa so v obliki JSON.

Vrsta strukture:

Vrednostni tip: 

Vrsta vira: 

---

3. Anketa o zadovoljstvu zaposlenih na delovnem mestu, shranjena v datoteki CSV. 

Vrsta strukture:

Vrednostni tip: 

Vrsta vira: 

---

4. Astrofiziki dostopajo do zbirke podatkov o galaksijah, ki jo je zbrala vesoljska sonda. Podatki vsebujejo število planetov v vsaki galaksiji.

Vrsta strukture:

Vrednostni tip: 

Vrsta vira: 

---

5. Aplikacija za osebne finance uporablja API-je za povezavo s finančnimi računi uporabnika, da izračuna njegovo neto premoženje. Uporabnik lahko vidi vse svoje transakcije v obliki vrstic in stolpcev, ki je podobna preglednici.

Vrsta strukture:

Vrednostni tip: 

Vrsta vira: 

## Ocenjevalna lestvica

Odlično | Ustrezno | Potrebna je izboljšava
--- | --- | -- |
Razvrsti vseh pet scenarijev, pojasni tipe polj in perspektivo raziskovalca ter utemelji nejasnosti | Navede utemeljene razvrstitve in razloge za vsaj tri scenarije | Navede neutemeljene oznake ali obravnava manj kot tri scenarije |

## Utemeljitve za primerjavo

1. **Telefonske številke strank**: strukturirana preglednica; kvalitativni identifikatorji; sekundarni podatki za analitike, ki jih prejmejo. Aritmetične operacije s telefonskimi številkami nimajo smisla.
2. **Odčitki ure**: polstrukturirani JSON (ali strukturirani, če se uveljavlja fiksna shema); kvantitativni podatki o srčnem utripu ter časovni žigi; primarni podatki za uporabnika, ki zbira odčitke za to študijo, sekundarni pa za raziskovalca, ki jih ponovno uporabi.
3. **Anketa o zadovoljstvu**: strukturirani CSV; ordinalne kategorije za ocenjevalne lestvice in kvalitativno prosto besedilo. Rezultati zahtevajo utemeljeno analizo, ne pa predpostavke, da so razmiki med kategorijami enaki. Primarni podatki za ekipo, ki izvaja anketo; sekundarni ob ponovni uporabi.
4. **Zbirka podatkov o galaksijah**: strukturirana tabela; kvantitativna štetja ter kategorični identifikatorji galaksij; primarni podatki za študijo misije, ki jih zbira, sekundarni pa za druge analitike. Vprašanje, ali meritve dejansko podpirajo navedeno število planetov, je ločeno vprašanje kakovosti podatkov.
5. **Finančna aplikacija**: strukturirana tabela transakcij s kvantitativnimi zneski, kvalitativnimi identifikatorji računov in časovnimi datumi. Za analizo aplikacije gre običajno za sekundarne podatke, saj je transakcije zbrala banka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->