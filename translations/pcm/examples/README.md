# Data Science Examples Wey Easy for Beginner

Welcome come di examples directory! Dis collection of simple examples wey get clear comments dey help you start data science, even if you be complete beginner.

## 📚 Wetin You Go Find Here

Each example dey complete by itself and e get:

- **Clear comments** wey dey explain every step
- **Simple code wey easy to read** wey dey show one idea at a time
- **Real-life context** wey go help you understand when and why to use these methods
- **Expected output** so you go know wetin to expect

## 🚀 How to Start

### Wetin You Need First

Before you run these examples, make sure say you get:

- Di environment wey dey inside di [Installation Guide](../INSTALLATION.md): CPython 3.13.5 na di teaching baseline wey you fit reproduce, and e still support Python 3.12 plus maintained 3.13 patches. Read di security warning for di guide before you choose di older exact patch.
- Basic understanding of how to run Python scripts

### How to Install di Libraries Wey You Need

```bash
# From the repository root, with the virtual environment active:
python -m pip install -r requirements.txt
```

### Run di examples

Di scripts dey find bundled datasets based on where dem own files dey, so dem go work from di repository root and from `examples`. For example:

```bash
python examples/01_hello_world_data_science.py
python examples/02_loading_data.py
python examples/03_simple_analysis.py
python examples/04_basic_visualization.py --output-dir example-output
python examples/05_real_world_example.py --output-dir example-output
```

Example 05 go pause after e introduce di questions. Use `--no-pause` for run wey no need person watch am. Examples 04 and 05 dey write four honey charts and two bird charts, in dat order; if you no use `--output-dir`, di images go enter your current directory. No commit charts wey di scripts generate. If na headless machine you dey use, set `MPLBACKEND=Agg` inside your shell before you run am.

Expected checkpoints: example 01 dey report average of **87.60** and Diana highest score of **95**; example 02 dey load **443 rows and 13 columns**; example 03 dey identify **ND** wey get **33,120,000 pounds** for 2012. Example 05 dey identify Mute swan as di heaviest bird and Bald eagle as di bird wey get di widest wingspan for di bundled data. These na results from old dataset, no be current population or production estimates.

Run `python -m unittest discover -s scripts -p "test_examples.py"` from di repository root to check di scripts, working directories, output wey dem redirect, and PNG files wey dem generate.

## 📖 Examples Wey You Go See

### 1. Hello World - Data Science Style

**File:** `01_hello_world_data_science.py`

Your first data science program! Learn how to:

- Load one simple dataset
- Show basic information about your data
- Print your first data science output

E perfect for complete beginners wey wan see their first data science program as e dey work.

---

### 2. How to Load and Explore Data

**File:** `02_loading_data.py`

Learn di basics of how to work with data:

- Read data from CSV files
- See di first few rows of your dataset
- Get basic statistics about your data
- Understand data types

Na often so every data science project dey start!

---

### 3. Simple Data Analysis

**File:** `03_simple_analysis.py`

Do your first data analysis:

- Calculate basic statistics (mean, median, mode)
- Find di highest and lowest values
- Count how many times values show
- Filter data based on conditions

See how to answer simple questions about your data.

---

### 4. Basic Data Visualization

**File:** `04_basic_visualization.py`

Create your first visualizations:

- Make one simple bar chart
- Create one line plot
- Generate one pie chart
- Save your visualizations as images

Learn how to show wetin you discover with visuals!

---

### 5. How to Work with Real Data

**File:** `05_real_world_example.py`

Put everything together with one complete example:

- Load real data from di repository
- Check missing data and explain di right ways to clean am
- Do analysis
- Create visualizations wey get meaning
- Draw conclusions

Dis example dey show you complete workflow from start reach finish.

---

## 🎯 How to Use These Examples

1. **Start from di beginning**: Di examples get numbers based on how difficult dem be. Start with `01_hello_world_data_science.py` and continue from there.

2. **Read di comments**: Each file get detailed comments wey dey explain wetin di code dey do and why. Read dem well!

3. **Try things out**: Try to change di code. Wetin go happen if you change one value? Make things spoil and fix dem - na so you go learn!

4. **Run di code**: Run each example and watch di output. Compare am with wetin you expect.

5. **Add to am**: Once you understand one example, try to add your own ideas to am.

## 💡 Tips for Beginners

- **No rush**: Take your time to understand each example before you move to di next one
- **Type di code by yourself**: No just copy-paste. Typing dey help you learn and remember
- **Find out about ideas wey you no know**: If you see something wey you no understand, search for am online or inside di main lessons
- **Ask questions**: Join di [Discord channel wey dem set aside](https://aka.ms/foundry/discord) if you need help
- **Practice often**: Try to code small every day instead of doing long sessions once a week

## 🔗 Wetin to Do Next

After you finish these examples, you don ready to:

- Go through di main curriculum lessons
- Try di assignments inside each lesson folder
- Explore di Jupyter notebooks to learn more deeply
- Create your own data science projects

## 📚 More Resources

- [Main Curriculum](../README.md) - Di complete course wey get 20 lessons
- [For Teachers](../for-teachers.md) - How to use this curriculum for your classroom
- [Microsoft Learn](https://docs.microsoft.com/learn/) - Free online learning resources
- [Python Documentation](https://docs.python.org/3/) - Official Python reference

## 🤝 How to Contribute

You find bug or get idea for new example? We welcome contributions! Abeg see our [Contributing Guide](../CONTRIBUTING.md).

---

**Enjoy di Learning! 🎉**

Remember: Every expert na beginner before. Take am one step at a time, and no fear to make mistakes - dem na part of di learning process!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->