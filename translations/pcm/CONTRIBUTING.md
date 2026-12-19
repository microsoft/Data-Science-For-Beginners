# How to Contribute to Data Science for Beginners

Tank you say you wan contribute to di Data Science for Beginners curriculum! We dey happy to see community people wey wan help.

## Table of Contents

- [Code of Conduct](../..)
- [How I Fit Contribute?](../..)
- [How to Start](../..)
- [Contribution Guidelines](../..)
- [Pull Request Process](../..)
- [Style Guidelines](../..)
- [Contributor License Agreement](../..)

## Code of Conduct

Dis project dey follow di [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).  
If you wan sabi more, check di [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/)  
or send email to [opencode@microsoft.com](mailto:opencode@microsoft.com) if you get any question or comment.

## How I Fit Contribute?

### Report Bugs

If na course or setup question, ask for the
[dedicated Discord channel](https://aka.ms/foundry/discord).
If na lesson or sample bug wey person fit reproduce, check the existing
[issues](https://github.com/microsoft/Data-Science-For-Beginners/issues) make you no duplicate am.
If you no sure whether the problem na bug, ask for Discord and share wetin you don try.
When you create bug report, include as many details as you fit:

- **Use clear and correct title**
- **Explain di steps wey fit make di problem show**
- **Add example** (code snippets, screenshots)
- **Talk wetin you see and wetin you dey expect**
- **Add your environment details** (OS, Python version, browser)

No put login details or private information for reports or screenshots. Report any suspected
security vulnerabilities privately as dem describe am for [SECURITY.md](SECURITY.md).

### Suggest Improvements

We dey happy to see suggestions for improvement! If you wan suggest something:

- **Use clear and correct title**
- **Explain di improvement well well**
- **Talk why e go make sense**
- **Mention any similar feature for other projects, if e dey**

### Help with Documentation

We dey always appreciate better documentation:

- **Correct typo and grammar mistake**
- **Make explanation clear**
- **Add di documentation wey dey miss**
- **Update old information**
- **Add example or use case**

### Contribute Code

We dey welcome code contributions like:

- **New lessons or exercises**
- **Bug fixes**
- **Better notebooks**
- **New datasets or examples**
- **Improve quiz app**

## How to Start

### Wetin You Need

Before you start, make sure say you get:

1. One GitHub account
2. Git wey don install for your system
3. Python 3.12 or 3.13 and di root `requirements.txt` environment wey dem dey use for local Python lessons
4. Node.js and npm (for contributions to di quiz app)
5. Make you sabi how di curriculum dey arranged

Check [INSTALLATION.md](INSTALLATION.md) for setup instructions.

### Fork and Clone

1. **Fork di repo** for GitHub  
2. **Clone your fork** for your computer:  
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **Add upstream remote**:  
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### Create Branch

Create new branch for your work:  

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

Branch naming style:  

- `feature/` - For new features or lessons  
- `fix/` - For bug fixes  
- `docs/` - For documentation changes  
- `refactor/` - For code wey you wan rearrange  

## Contribution Guidelines

### For Lesson Content

If you wan add or change lesson:

1. **Follow di structure wey dey already**:  
   - README.md for di lesson content  
   - Jupyter notebook for exercises  
   - Assignment (if e dey)  
   - Link to pre and post quizzes  

2. **Add dis things**:  
   - Clear learning objectives  
   - Step-by-step explanation  
   - Code examples with comments  
   - Exercises to practice  
   - Links to more resources  

3. **Make am easy for everybody**:  
   - Use simple language  
   - Add alt text for images  
   - Put comments for code  
   - Think about different learning styles  

### For Jupyter Notebooks

1. **Clear all outputs** before you commit:  
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```
  
2. **Add markdown cells** to explain things  

3. **Use same format everywhere**:  
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```
  
4. **Test di notebook** well before you submit  

### For Python Code

Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide:  

```python
# Good practices
import pandas as pd

def calculate_mean(data):
    """Calculate the mean of a dataset.
    
    Args:
        data (list): List of numerical values
        
    Returns:
        float: Mean of the dataset
    """
    return sum(data) / len(data)
```

### For Quiz App Contributions

If you dey work on di quiz app:

1. **Test am for local**:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. **Run linter**:
   ```bash
   npm run lint
   ```

3. **Build am successfully**:
   ```bash
   npm run build
   ```

4. **Follow Vue.js style guide** and di patterns wey don dey

### For Translations

If you wan add or update translations:

1. Follow di structure for `translations/` folder  
2. Use di language code as folder name (e.g., `fr` for French)  
3. Keep di same file structure as English version  
4. Update quiz links to include language parameter: `?loc=fr`  
5. Test all links and formatting  

## Pull Request Process

### Before You Submit

1. **Update your branch** with di latest changes:  
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```
  
2. **Test wetin you change**:  
   - Run all di notebooks wey you change  
   - Test quiz app if you touch am  
   - Check all links  
   - Look for spelling and grammar mistake  

3. **Commit your changes**:  
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
  
   Write clear commit messages:  
   - Use present tense ("Add feature" no be "Added feature")  
   - Use imperative mood ("Move cursor to..." no be "Moves cursor to...")  
   - First line no pass 72 characters  
   - Mention issues and pull requests if e dey relevant  

4. **Push to your fork**:  
   ```bash
   git push origin feature/your-feature-name
   ```

### Create di Pull Request

1. Go to di [repo](https://github.com/microsoft/Data-Science-For-Beginners)  
2. Click "Pull requests" → "New pull request"  
3. Click "compare across forks"  
4. Select your fork and branch  
5. Click "Create pull request"  

### PR Title Style

Use clear, correct title like dis:  

```text
[Component] Brief description
```

Examples:  

- `[Lesson 7] Fix Python notebook import error`  
- `[Quiz App] Add German translation`  
- `[Docs] Update README with new prerequisites`  
- `[Fix] Correct data path in visualization lesson`  

### PR Description

For your PR description, talk about:  

- **Wetin**: Wetin you change?  
- **Why**: Why di change dey important?  
- **How**: How you take do am?  
- **Testing**: How you test am?  
- **Screenshots**: Add screenshots if e get visual change  
- **Related Issues**: Link di issues wey e relate to (e.g., "Fixes #123")  

### Review Process

1. **Automated checks** go run for your PR  
2. **Maintainers go review** wetin you submit  
3. **Fix any feedback** by adding more commits  
4. Once dem approve am, **maintainer go merge** your PR  

### After Dem Merge Your PR

1. Delete your branch:  
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```
  
2. Update your fork:  
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## Style Guidelines

### Markdown

- Use same heading levels  
- Put blank lines between sections  
- Use code blocks with language specifiers:  
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
  
- Add alt text for images: `![Alt text](../../translated_images/image.4ee84a82b5e4c9e6651b13fd27dcf615e427ec584929f2cef7167aa99151a77a.pcm.png)`  
- No make line too long (around 80-100 characters)  

### Python

- Follow PEP 8 style guide  
- Use good variable names  
- Add docstrings for functions  
- Add type hints if e make sense:  
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- Follow di Vue.js 3 component patterns wey dey already
- Use di ESLint configuration wey dem provide
- Write modular components wey fit use again
- Add comments for complex logic

### File Arrangement

- Keep related files together  
- Use good file names  
- Follow di directory structure wey dey already  
- No commit unnecessary files (.DS_Store, .pyc, node_modules, etc.)  

## Contributor License Agreement

We dey welcome contributions and suggestions. Most contributions go need you to agree to Contributor License Agreement (CLA) wey go show say you get di right to, and you dey give us di right to use wetin you contribute. For details, visit https://cla.microsoft.com.  

When you submit pull request, CLA-bot go check if you need to provide CLA and go mark di PR well (e.g., label, comment). Just follow di instructions wey di bot go give you. You go only do dis one time for all repos wey dey use our CLA.  

## Questions?

If you need help with course or setup, ask inside the
[Discord channel wey dem set aside](https://aka.ms/foundry/discord).
Check [SUPPORT.md](SUPPORT.md) for setup guide and
instructions on how to report bugs wey person fit reproduce or request new features.

## Tank You!

Na your contribution dey make dis curriculum better for everybody. Tank you say you take time to contribute!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->