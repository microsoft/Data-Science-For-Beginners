# Mga Halimbawa ng Data Science para sa mga Baguhan

Maligayang pagdating sa direktoryo ng mga halimbawa! Dinisenyo ang koleksiyong ito ng simple at maraming komentong halimbawa para tulungan kang magsimula sa data science, kahit lubos kang baguhan.

## 📚 Ano ang Makikita Mo Dito

Sariling kumpleto ang bawat halimbawa at kasama rito ang:

- **Malinaw na mga komento** na nagpapaliwanag sa bawat hakbang
- **Simple at madaling basahing code** na nagpapakita ng isang konsepto sa bawat pagkakataon
- **Konteksto sa totoong mundo** para tulungan kang maunawaan kung kailan at bakit gagamitin ang mga paraang ito
- **Inaasahang output** para malaman mo kung ano ang dapat tingnan

## 🚀 Pagsisimula

### Mga Kinakailangan

Bago patakbuhin ang mga halimbawang ito, tiyaking mayroon ka ng:

- Ang environment mula sa [Gabay sa Pag-install](../INSTALLATION.md): Ang CPython 3.13.5 ang reproducible na baseline para sa pagtuturo; sinusuportahan din ang Python 3.12 at mga pinananatiling patch ng 3.13. Basahin ang babala sa seguridad sa gabay bago piliin ang mas lumang eksaktong patch.
- Pangunahing kaalaman sa pagpapatakbo ng mga Python script

### Pag-install ng mga Kinakailangang Library

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Patakbuhin ang mga halimbawa

Hinahanap ng mga script ang mga kasamang dataset kaugnay ng sarili nilang mga file, kaya gagana ang mga ito mula sa ugat ng repositoryo gayundin mula sa `examples`. Halimbawa:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Humihinto muna ang Halimbawa 05 matapos ipakilala ang mga tanong nito. Gamitin ang `--no-pause` para sa pagpapatakbong hindi nangangailangan ng pagsubaybay. Gumagawa ang Mga Halimbawa 04 at 05 ng apat na tsart ng pulot-pukyutan at dalawang tsart ng ibon, ayon sa pagkakasunod-sunod; kapag walang `--output-dir`, mapupunta ang mga larawan sa kasalukuyan mong direktoryo. Huwag i-commit ang mga nabuong tsart. Sa makinang walang headless display, itakda ang `MPLBACKEND=Agg` sa shell mo bago magpatakbo.

Mga inaasahang checkpoint: nag-uulat ang halimbawa 01 ng average na **87.60** at pinakamataas na marka ni Diana na **95**; naglo-load ang halimbawa 02 ng **443 row at 13 column**; tinutukoy ng halimbawa 03 ang **ND** na may **33,120,000 libra** noong 2012. Tinutukoy ng Halimbawa 05 ang mute swan bilang pinakamabigat na ibon at ang bald eagle bilang may pinakamalawak na pakpak sa kasamang datos. Mga makasaysayang resulta ito mula sa dataset, hindi mga kasalukuyang pagtataya ng populasyon o produksyon.

Patakbuhin ang `python -m unittest discover -s scripts -p "test_examples.py"` mula sa ugat ng repositoryo para tingnan ang mga script, gumaganang direktoryo, ni-redirect na output, at nabuong PNG file.

## 📖 Pangkalahatang-ideya ng mga Halimbawa

### 1. Hello World - Estilo ng Data Science

**File:** `01_hello_world_data_science.py`

Ang una mong data science program! Alamin kung paano:

- Mag-load ng simpleng dataset
- Ipakita ang pangunahing impormasyon tungkol sa datos mo
- I-print ang una mong data science output

Perpekto ito para sa mga baguhang-baguhan na gustong makita kung paano gumagana ang una nilang data science program.

---

### 2. Pag-load at Pagsusuri sa Datos

**File:** `02_loading_data.py`

Alamin ang mga batayan ng paggamit ng datos:

- Magbasa ng datos mula sa mga CSV file
- Tingnan ang unang ilang row ng dataset mo
- Kumuha ng mga pangunahing estadistika tungkol sa datos mo
- Unawain ang mga uri ng datos

Madalas itong unang hakbang sa anumang data science project!

---

### 3. Simpleng Pagsusuri ng Datos

**File:** `03_simple_analysis.py`

Isagawa ang una mong pagsusuri ng datos:

- Kalkulahin ang mga pangunahing estadistika (mean, median, mode)
- Hanapin ang pinakamalaki at pinakamaliit na value
- Bilangin kung ilang beses lumilitaw ang mga value
- I-filter ang datos batay sa mga kundisyon

Tingnan kung paano sagutin ang mga simpleng tanong tungkol sa datos mo.

---

### 4. Mga Batayan ng Pagpapakita ng Datos

**File:** `04_basic_visualization.py`

Gumawa ng mga una mong visualization:

- Gumawa ng simpleng bar chart
- Gumawa ng line plot
- Bumuo ng pie chart
- I-save bilang mga larawan ang mga visualization mo

Matutong iparating sa pamamagitan ng mga larawan ang mga natuklasan mo!

---

### 5. Paggamit ng Totoong Datos

**File:** `05_real_world_example.py`

Pagsamahin ang lahat sa isang kumpletong halimbawa:

- Mag-load ng totoong datos mula sa repositoryo
- Suriin ang nawawalang datos at ipaliwanag ang mga angkop na pagpili sa paglilinis nito
- Magsagawa ng pagsusuri
- Gumawa ng mga makabuluhang visualization
- Bumuo ng mga konklusyon

Ipinapakita sa halimbawang ito ang kumpletong proseso mula simula hanggang wakas.

---

## 🎯 Paano Gamitin ang mga Halimbawang Ito

1. **Magsimula sa umpisa**: Nakaayos ang mga halimbawa ayon sa antas ng kahirapan. Magsimula sa `01_hello_world_data_science.py` at isa-isang magpatuloy.

2. **Basahin ang mga komento**: May detalyadong komento ang bawat file na nagpapaliwanag kung ano ang ginagawa ng code at kung bakit. Basahin itong mabuti!

3. **Mag-eksperimento**: Subukang baguhin ang code. Ano ang mangyayari kapag binago mo ang isang value? Sirain ang mga bagay at ayusin ang mga ito—ganoon ka matututo!

4. **Patakbuhin ang code**: Isagawa ang bawat halimbawa at obserbahan ang output. Ihambing ito sa inaasahan mo.

5. **Dagdagan pa ito**: Kapag naunawaan mo na ang isang halimbawa, subukang palawakin ito gamit ang sarili mong mga ideya.

## 💡 Mga Tip para sa mga Baguhan

- **Huwag magmadali**: Maglaan ng oras para unawain ang bawat halimbawa bago magpatuloy sa susunod
- **Ikaw mismo ang mag-type ng code**: Huwag basta kumopya at mag-paste. Nakakatulong ang pagta-type para matuto at makaalala
- **Saliksikin ang mga konseptong hindi pamilyar**: Kung may makita kang hindi mo nauunawaan, hanapin ito online o sa mga pangunahing aralin
- **Magtanong**: Sumali sa [nakalaang Discord channel](https://aka.ms/foundry/discord) kung kailangan mo ng tulong
- **Regular na magsanay**: Subukang mag-code nang kaunti araw-araw sa halip na magtagal nang minsan lang sa isang linggo

## 🔗 Mga Susunod na Hakbang

Pagkatapos mong tapusin ang mga halimbawang ito, handa ka nang:

- Pag-aralan ang mga pangunahing aralin sa kurikulum
- Subukan ang mga takdang-aralin sa bawat folder ng aralin
- Tuklasin ang mga Jupyter notebook para sa mas malalim na pag-aaral
- Gumawa ng sarili mong mga data science project

## 📚 Mga Karagdagang Mapagkukunan

- [Pangunahing Kurikulum](../README.md) - Ang kumpletong kursong may 20 aralin
- [Para sa mga Guro](../for-teachers.md) - Paggamit ng kurikulum na ito sa silid-aralan
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Mga libreng mapagkukunan para sa online na pag-aaral
- [Dokumentasyon ng Python](https://docs.python.org/3/) - Opisyal na sanggunian ng Python

## 🤝 Pag-aambag

May nakita ka bang bug o may ideya ka ba para sa bagong halimbawa? Tinatanggap namin ang mga kontribusyon! Pakitingnan ang aming [Gabay sa Pag-aambag](../CONTRIBUTING.md).

---

**Maligayang Pag-aaral! 🎉**

Tandaan: Naging baguhan din ang bawat eksperto. Isa-isang hakbang lang, at huwag matakot magkamali—bahagi ang mga ito ng proseso ng pagkatuto!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->