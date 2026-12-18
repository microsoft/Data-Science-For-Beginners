# 為初學者資料科學課程做出貢獻

感謝您有興趣為「初學者資料科學」課程綱要做出貢獻! 我們歡迎社群貢獻。

## 目錄

- [行為準則](#code-of-conduct)
- [如何貢獻？](#how-can-i-contribute)
- [開始使用](#getting-started)
- [貢獻指南](#contribution-guidelines)
- [Pull Request 流程](#pull-request-process)
- [風格指南](#style-guidelines)
- [貢獻者授權協議](#contributor-license-agreement)

## 行為準則

本專案採用 [Microsoft 開放原始碼行為準則](https://opensource.microsoft.com/codeofconduct/).
如需詳細資訊，請參閱 [行為準則常見問題](https://opensource.microsoft.com/codeofconduct/faq/)
或透過以下方式聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 如何貢獻？

### 回報錯誤

如有課程或設定方面的問題，請在
[專屬 Discord 頻道](https://aka.ms/foundry/discord).
如遇到可重現的課程或範例錯誤，請先查看現有的
[問題](https://github.com/microsoft/Data-Science-For-Beginners/issues) 以避免重複回報。
若不確定這是否為錯誤，請在 Discord 詢問並分享您嘗試過的方法。
建立錯誤回報時，請盡可能提供詳細資訊：

- <strong>使用清楚且具體的標題</strong>
- <strong>描述重現問題的確切步驟</strong>
- <strong>提供具體範例</strong> (程式碼片段、螢幕擷圖)
- **描述您觀察到的行為，以及預期的結果**
- <strong>提供您的環境詳細資訊</strong> (作業系統、Python 版本、瀏覽器)

請勿在回報或螢幕擷圖中包含認證資訊或私人資料。若懷疑有
安全性漏洞，請依照 [SECURITY.md](SECURITY.md).

### 提出改進建議

歡迎提出改進建議! 提出改進建議時：

- <strong>使用清楚且具體的標題</strong>
- <strong>詳細說明建議的改進內容</strong>
- <strong>說明這項改進有何用處</strong>
- **如適用，列出其他專案中的類似功能**

### 協助改進文件

我們隨時歡迎您協助改善文件：

- <strong>修正錯字和文法錯誤</strong>
- <strong>讓說明更清楚易懂</strong>
- <strong>補上缺少的文件</strong>
- <strong>更新過時的資訊</strong>
- <strong>新增範例或使用案例</strong>

### 貢獻程式碼

我們歡迎各種程式碼貢獻，包括：

- <strong>新課程或練習</strong>
- <strong>錯誤修正</strong>
- <strong>改進現有的筆記本</strong>
- <strong>新資料集或範例</strong>
- <strong>測驗應用程式的改進</strong>

## 開始使用

### 先決條件

開始貢獻之前，請確保您具備：

1. GitHub 帳戶
2. 已安裝在系統上的 Git
3. Python 3.12 或 3.13，以及根目錄中的 `requirements.txt` 本機 Python 課程環境
4. Node.js 和 npm (若要貢獻測驗應用程式)
5. 熟悉課程綱要的結構

請參閱 [INSTALLATION.md](INSTALLATION.md) 以取得詳細的設定說明。

### 建立分支並複製儲存庫

1. **Fork 儲存庫** 到 GitHub 上
2. <strong>在本機</strong> 複製您的 fork：
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. <strong>新增上游遠端儲存庫</strong>:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### 建立分支

為您的工作建立新分支：

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

分支命名慣例：

- `feature/` - 新功能或課程
- `fix/` - 錯誤修正
- `docs/` - 文件變更
- `refactor/` - 程式碼重構

## 貢獻指南

### 課程內容

新增課程或修改現有課程時：

1. <strong>遵循現有結構</strong>:
   - 包含課程內容的 README.md
   - 包含練習的 Jupyter 筆記本
   - 作業 (如適用)
   - 連結到課前和課後測驗

2. <strong>包含以下元素</strong>:
   - 清楚的學習目標
   - 逐步說明
   - 附有註解的程式碼範例
   - 供練習的題目
   - 其他資源的連結

3. <strong>確保內容易於存取</strong>:
   - 使用清楚、簡單的語言
   - 為圖片提供替代文字
   - 加入程式碼註解
   - 考量不同的學習風格

### Jupyter 筆記本

1. <strong>清除所有輸出</strong> 再提交變更：
   ```bash
   jupyter nbconvert --clear-output --inplace notebook.ipynb
   ```

2. **加入 Markdown 儲存格** 並附上說明

3. <strong>使用一致的格式</strong>:
   ```python
   # Import libraries at the top
   import pandas as pd
   import numpy as np
   import matplotlib.pyplot as plt
   
   # Use meaningful variable names
   # Add comments for complex operations
   # Follow PEP 8 style guidelines
   ```

4. <strong>完整測試您的筆記本</strong> 再提交

### Python 程式碼

遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/) 風格指南：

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

### 貢獻測驗應用程式

修改測驗應用程式時：

1. <strong>在本機測試</strong>:
   ```bash
   cd quiz-app
   npm ci
   npm run serve
   ```

2. <strong>執行程式碼檢查工具</strong>:
   ```bash
   npm run lint
   ```

3. <strong>確保建置成功</strong>:
   ```bash
   npm run build
   ```

4. **遵循 Vue.js 風格指南** 以及現有的慣例

### 翻譯

新增或更新翻譯時：

1. 遵循以下資料夾中的結構 `translations/` 資料夾
2. 使用語言代碼作為資料夾名稱 (例如， `fr` 法文)
3. 維持與英文版本相同的檔案結構
4. 更新測驗連結，加入語言參數： `?loc=fr`
5. 測試所有連結和格式

## Pull Request 流程

### 提交之前

1. <strong>更新您的分支</strong> 以納入最新變更：
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. <strong>測試您的變更</strong>:
   - 執行所有已修改的筆記本
   - 若有修改測驗應用程式，請進行測試
   - 確認所有連結都能正常運作
   - 檢查錯字和文法錯誤

3. <strong>提交您的變更</strong>:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   撰寫清楚的提交訊息：
   - 使用現在式 (「Add feature」，而非「Added feature」)
   - 使用祈使語氣 (「Move cursor to...」，而非「Moves cursor to...」)
   - 第一行限制在 72 個字元內
   - 適時參照相關問題和 Pull Request

4. **推送到您的 fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### 建立 Pull Request

1. 前往 [儲存庫](https://github.com/microsoft/Data-Science-For-Beginners)
2. 按一下「Pull requests」→「New pull request」
3. 按一下「compare across forks」
4. 選取您的 fork 和分支
5. 按一下「Create pull request」

### PR 標題格式

使用清楚且具體的標題，並遵循以下格式：

```text
[Component] Brief description
```

範例：

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### PR 說明

在 PR 說明中包含：

- <strong>內容</strong>: 您做了哪些變更？
- <strong>原因</strong>: 為什麼需要這些變更？
- <strong>作法</strong>: 您如何實作這些變更？
- <strong>測試</strong>: 您如何測試這些變更？
- <strong>螢幕擷圖</strong>: 若有視覺上的變更，請附上螢幕擷圖
- <strong>相關問題</strong>: 連結至相關問題 (例如：「修正 #123")

### 審查流程

1. <strong>自動化檢查</strong> 將會對您的 PR 執行
2. <strong>維護人員會審查</strong> 您的貢獻
3. <strong>依據意見回饋進行調整</strong> 並提交其他變更
4. 核准後， <strong>維護人員會合併</strong> 您的 PR

### PR 合併後

1. 刪除您的分支：
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. 更新您的 fork：
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## 風格指南

### Markdown

- 一致地使用標題層級
- 在各區段之間保留空白行
- 使用含有語言指定子的程式碼區塊：
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
- 為圖片加入替代文字： `![Alt text](image.png)`
- 維持合理的行長度 (約 80–100 個字元)

### Python

- 遵循 PEP 8 風格指南
- 使用有意義的變數名稱
- 為函式加入文件字串
- 適當時加入型別提示：
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- 遵循現有的 Vue.js 3 元件模式
- 使用提供的 ESLint 設定
- 撰寫模組化且可重複使用的元件
- 為複雜的邏輯加入註解

### 檔案組織

- 將相關檔案放在一起
- 使用描述性檔名
- 遵循現有的目錄結構
- 不要提交不必要的檔案 (.DS_Store、.pyc、 node_modules等。)

## 貢獻者授權協議

本專案歡迎各種貢獻與建議。大多數貢獻都需要您
同意貢獻者授權協議 (CLA) 聲明您有權利
並確實授予我們使用您貢獻內容的權利。如需詳細資訊，請造訪
https://cla.microsoft.com.

提交 Pull Request 時，CLA-bot 會自動判斷您是否需要
提供 CLA，並在 PR 上加註適當資訊 (例如標籤、留言)。只要遵循
機器人提供的指示即可。使用我們 CLA 的所有儲存庫中，您只需要完成一次。

## 有問題嗎？

如有課程或設定方面的問題，請在
[專屬 Discord 頻道](https://aka.ms/foundry/discord).
請參閱 [SUPPORT.md](SUPPORT.md) 以取得設定指南，以及
回報可重現錯誤或提出功能需求的說明。

## 感謝您!

您的貢獻讓這份課程綱要對每個人都更有幫助。感謝您撥冗參與貢獻!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->