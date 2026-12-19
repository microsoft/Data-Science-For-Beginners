# Check Data Wey Dem Collect From Form

One client dey test one [small form](../../../../2-Working-With-Data/08-data-preparation/index.html) to collect some basic info about dia client dem. Dem don carry wetin dem find come meet you make you check di data wey dem don collect. You fit open di `index.html` page for browser to see di form.

Dem don give you [dataset of csv records](../../../../data/form.csv) wey get di entries from di form plus some basic visualizations. Di client talk say some of di visualizations no dey correct but dem no sabi how dem go fix am. You fit check am for di [assignment notebook](assignment.ipynb).

## Wetin You Go Do

Use di techniques wey dey this lesson to give advice about di form so e go dey collect correct and consistent info.

## How Dem Go Mark Am

Top-notch | E dey okay | E need improvement
--- | --- | -- |
Dey identify states wey no match/months and form validation wahala, dey suggest fixes wey accessible, keep raw values, and explain missing/entries wey no clear | Dey find at least two issues and suggest fixes wey make sense, but no get evidence or no handle ambiguity | Dey treat every different spelling as a new category or dey quietly delete/values wey e guess |

## Approach wey dem take as reference

Di HTML na wan **specimen wey dem flaw on purpose**, e no be production form wey you go deploy. Run assignment notebook from dis directory wit di root Python environment; e load 10 rows and 3 columns from `data/form.csv`.

Check unique `state` and `birth_month` values before you clean am. Map confirmed abbreviations and full state names to one standard value, normalize spaces/case, and check months against one known list. Keep the raw columns, mark values we never resolve, and compare before/after counts; category totals plus missing entries still suppose to account for all ten rows. No make up anybody state or birth month.

Recommend make field labels clear, use clear formats, suitable select controls, keyboard access, and useful error messages. Browser validation dey improve feedback, but for real application, una must repeat am for server. Collect only information wey una need for a stated purpose. Submit una mapping, revised charts, and three recommendations for forms wey una justify; no submit real customer data.

## Reference wey concern main-notebook challenge

For di separate final TODO wey dey inside `notebook.ipynb`, row 13 suppose keep `customer_id=13` and `purchase_amount=150.00`, make di name follow standard form as `Diana Prince`, map `U.S.A.` go `USA`, and mark age 250 as missing until dem clarify am. Add am with `pd.concat` and flag both normalized-name matches make dem review am; no throway di new purchase or assume say di two records na one person. Complete answer go explain each transformation and keep all 13 IDs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->