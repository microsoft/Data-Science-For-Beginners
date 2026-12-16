# ദൃശ്യവത്കരണങ്ങൾ

![a bee on a lavender flower](../../../translated_images/ml/bee.0aa1d91132b12e3a.webp)
> ഫോട്ടോ <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">ജെന്ന ലി</a> യുടെ <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">അൺസ്പ്ലാഷിൽ</a> നിന്നാണ്


ഡാറ്റാ സയന്റിസ്റ്റിന്റെ ഏറ്റവും പ്രധാനപ്പെട്ട ജോലികളിലൊന്നാണ് ഡാറ്റ ദൃശ്യവത്കരിക്കൽ. ചിത്രങ്ങൾ 1000 വാക്കുകൾക്ക് തുല്യമാണ്, ഒരു ദൃശ്യവത്കരണം നിങ്ങളുടെ ഡാറ്റയിലെ സ്പൈക്കുകൾ, ഔട്ട്‌ലൈയേഴ്സ്, ഗ്രൂപ്പിംഗുകൾ, പ്രവണതകൾ തുടങ്ങിയ വിവിധ രസകരമായ ഭാഗങ്ങൾ തിരിച്ചറിയാൻ സഹായിക്കും, ഇത് നിങ്ങളുടെ ഡാറ്റ പറയാൻ ശ്രമിക്കുന്ന കഥ മനസ്സിലാക്കാൻ സഹായിക്കും.

ഈ അഞ്ചു പാഠങ്ങളിൽ, നിങ്ങൾ പ്രകൃതിയിൽ നിന്നുള്ള ഡാറ്റ പരിശോധിച്ച് വിവിധ സാങ്കേതിക വിദ്യകൾ ഉപയോഗിച്ച് രസകരവും മനോഹരവുമായ ദൃശ്യവത്കരണങ്ങൾ സൃഷ്ടിക്കും.

തയ്യാറാക്കുക [പങ്കിട്ട Python പരിസ്ഥിതി](../INSTALLATION.md) നോട്ട്ബുക്കുകൾ തുറക്കുന്നതിന് മുമ്പ് (pandas, NumPy, Matplotlib, Seaborn, PyWaffle). ഓരോ നോട്ട്ബുക്കും അതിന്റെ സ്വന്തം ഡയറക്ടറിയെ പ്രവർത്തന ഡയറക്ടറിയായി ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കുക: പാഠത്തിലെ README ഉദാഹരണങ്ങൾ ഉപയോഗിക്കുന്നത് `../../data`, അതേസമയം റഫറൻസ് നോട്ട്ബുക്കുകൾ `solution` ഉപയോഗിക്കുന്നത് `../../../data`. തലക്കെട്ടുകൾ മാത്രമുള്ള സ്റ്റാർട്ടർ നോട്ട്ബുക്കുകൾ വിശകലനം ചെയ്യാനുള്ള ജോലി മനഃപൂർവം നിങ്ങൾക്കായി മാറ്റിവെക്കുന്നു. R പാക്കേജുകൾ, പ്രവർത്തന ഡയറക്ടറികൾ, നിർവഹണ പരിശോധനകൾ എന്നിവയ്ക്ക്, [R സജ്ജീകരണ ഗൈഡ്](R/README.md).

റിപ്പോസിറ്ററി റൂട്ടിൽ നിന്ന് ലക്ഷ്യമിട്ട Python പരിശോധനകൾ പ്രവർത്തിപ്പിക്കാൻ ഉപയോഗിക്കുക: `python -m unittest discover -s 3-Data-Visualization/tests -v`. അവ നാല് reference നോട്ട്ബുക്കുകളും correlation നോട്ട്ബുക്കും ഇംഗ്ലീഷ് Python പാഠത്തിലെ കോഡ് ഫെൻസുകളും പ്രവർത്തിപ്പിക്കുകയും, റെൻഡർ ചെയ്ത പ്ലോട്ടുകൾ അവഗണിക്കപ്പെടുന്ന `artifacts`, കൂടാതെ സംഖ്യാത്മക ഫലങ്ങൾ പരിശോധിക്കുകയും ചെയ്യുന്നു. പരമ്പരാഗത പ്രവചനത്തിൽ കൂടുതൽ പരിശീലനത്തിനായി, Microsoft-ന്റെ [തുടക്കക്കാർക്കായുള്ള മെഷീൻ ലേണിംഗ്](https://github.com/microsoft/ML-For-Beginners) ഈ ഡാറ്റാ പര്യവേക്ഷണ കഴിവുകളെ അടിസ്ഥാനമാക്കി മുന്നേറുന്നു.

| വിഷയ നമ്പർ | വിഷയം | ബന്ധപ്പെട്ട പാഠം | രചയിതാവ് |
| :-----------: | :--: | :-----------: | :----: |
| 1. | അളവുകൾ ദൃശ്യവൽക്കരിക്കൽ | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | വിതരണം ദൃശ്യവൽക്കരിക്കൽ | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | അനുപാതങ്ങൾ ദൃശ്യവൽക്കരിക്കൽ | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | ബന്ധങ്ങൾ ദൃശ്യവൽക്കരിക്കൽ | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | അർത്ഥവത്തായ ദൃശ്യവൽക്കരണങ്ങൾ സൃഷ്ടിക്കൽ | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## കടപ്പാടുകൾ

ഈ ദൃശ്യവത്കരണ പാഠങ്ങൾ 🌸 [ജെൻ ലൂപ്പർ](https://twitter.com/jenlooper), [ജസ്‌ലീൻ സോന്ധി](https://github.com/jasleen101010) , [വിദുഷി ഗുപ്ത](https://github.com/Vidushi-Gupta) എന്നിവരാൽ എഴുതപ്പെട്ടതാണ്.

🍯 US ഹണി പ്രൊഡക്ഷൻ ഡാറ്റ ജെസിക്ക ലിയുടെ [Kaggle](https://www.kaggle.com/jessicali9530/honey-production) പ്രോജക്ടിൽ നിന്നാണ് ലഭിച്ചത്. [ഡാറ്റ](https://usda.library.cornell.edu/concern/publications/rn301137d) യുണൈറ്റഡ് സ്റ്റേറ്റ്സ് ഡിപ്പാർട്ട്മെന്റ് ഓഫ് അഗ്രിക്കൾച്ചർ [United States Department of Agriculture](https://www.nass.usda.gov/About_NASS/index.php) യിൽ നിന്നാണ് ലഭിച്ചത്.

🍄 Agaricus/Lepiota കൂൺ ഡാറ്റ ലഭിച്ചത് [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset)ൽ നിന്നാണ്, Hatteras Dunton പരിഷ്കരിച്ചത്. ഇത് 23 ഇനം ഗിൽസ് ഉള്ള കൂണുകളുമായി പൊരുത്തപ്പെടുന്ന സാങ്കൽപ്പിക സാമ്പിളുകളെ വിവരിക്കുന്നു; ഇതിന് ആധാരമായത് *വടക്കേ അമേരിക്കൻ കൂണുകൾക്കായുള്ള ഓഡുബൺ സൊസൈറ്റിയുടെ ഫീൽഡ് ഗൈഡ്* (1981)ആണ്. യഥാർത്ഥ ഡാറ്റാസെറ്റ് 1987-ൽ UCI Machine Learning Repository-ക്ക് സംഭാവനയായി നൽകി. ഇത് ഒരു വിശകലന അഭ്യാസമാണ്; ഭക്ഷ്യയോഗ്യമായ കൂണുകളെ തിരിച്ചറിയാനുള്ള മാർഗ്ഗനിർദ്ദേശമല്ല.

🦆 മിന്നസോട്ട ബേർഡ്‌സ് ഡാറ്റ [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) യിൽ നിന്നാണ്, ഹന്നാ കോളിൻസ് [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) യിൽ നിന്നുള്ള ഡാറ്റ സ്ക്രാപ്പ് ചെയ്തതാണ്.

ഈ എല്ലാ ഡാറ്റാസെറ്റുകളും [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/) ലൈസൻസിൽ ലഭ്യമാണ്.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->