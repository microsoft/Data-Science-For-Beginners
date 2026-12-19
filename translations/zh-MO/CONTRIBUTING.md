# 為初學者提供的數據科學課程作出貢獻

感謝你有興趣為「為初學者提供的數據科學」課程作出貢獻! 我們歡迎社群作出貢獻。

## 目錄

- [行為守則](#code-of-conduct)
- [如何作出貢獻？](#how-can-i-contribute)
- [開始使用](#getting-started)
- [貢獻指引](#contribution-guidelines)
- [拉取要求流程](#pull-request-process)
- [風格指引](#style-guidelines)
- [貢獻者授權協議](#contributor-license-agreement)

## 行為守則

本專案採用了 [Microsoft 開源行為守則](https://opensource.microsoft.com/codeofconduct/).
如需更多資訊，請參閱 [行為守則常見問題](https://opensource.microsoft.com/codeofconduct/faq/)
或聯絡 [opencode@microsoft.com](mailto:opencode@microsoft.com) 提出其他問題或意見。

## 如何作出貢獻？

### 回報錯誤

如有課程或設定方面的問題，請在
[專屬 Discord 頻道](https://aka.ms/foundry/discord).
如遇到可重現的課程或範例錯誤，請先查看現有的
[問題](https://github.com/microsoft/Data-Science-For-Beginners/issues) 以避免重複回報。
如果不確定問題是否屬於錯誤，請在 Discord 詢問，並分享你嘗試過的方法。
建立錯誤報告時，請盡可能提供詳細資料：

- <strong>使用清晰且具描述性的標題</strong>
- <strong>描述重現問題的確切步驟</strong>
- <strong>提供具體範例</strong> (程式碼片段、螢幕截圖)
- <strong>描述你觀察到的行為及預期行為</strong>
- <strong>提供你的環境詳細資料</strong> (作業系統、Python 版本、瀏覽器)

請勿在報告或螢幕截圖中包含認證資料或私人資料。如要回報疑似的
安全漏洞，請按照 [SECURITY.md](SECURITY.md).

### 提出改進建議

歡迎提出改進建議! 提出改進建議時：

- <strong>使用清晰且具描述性的標題</strong>
- <strong>詳細描述建議的改進內容</strong>
- <strong>解釋此改進有何用處</strong>
- **如適用，列出其他專案中類似的功能**

### 參與文件編寫

我們一直歡迎你改進文件：

- <strong>修正錯字和文法錯誤</strong>
- <strong>令說明更清晰</strong>
- <strong>補充缺少的文件</strong>
- <strong>更新過時的資訊</strong>
- <strong>加入範例或使用案例</strong>

### 參與程式碼開發

我們歡迎各類程式碼貢獻，包括：

- <strong>新課程或練習</strong>
- <strong>錯誤修正</strong>
- <strong>改進現有筆記本</strong>
- <strong>新資料集或範例</strong>
- <strong>測驗應用程式的改進</strong>

## 開始使用

### 先決條件

作出貢獻前，請確保你已具備：

1. GitHub 帳戶
2. 已在系統上安裝 Git
3. Python 3.12 或 3.13，以及根目錄中的 `requirements.txt` 本機 Python 課程環境
4. Node.js 和 npm (如要為測驗應用程式作出貢獻)
5. 熟悉課程的結構

請參閱 [INSTALLATION.md](INSTALLATION.md) 了解詳細的設定指引。

### 建立分支並複製儲存庫

1. **Fork 儲存庫** 到 GitHub
2. <strong>在本機</strong> 複製你的 fork：
   ```bash
   git clone https://github.com/YOUR-USERNAME/Data-Science-For-Beginners.git
   cd Data-Science-For-Beginners
   ```
3. **新增 upstream 遠端儲存庫**:
   ```bash
   git remote add upstream https://github.com/microsoft/Data-Science-For-Beginners.git
   ```

### 建立分支

為你的工作建立新分支：

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

分支命名慣例：

- `feature/` 新功能或課程
- `fix/` 錯誤修正
- `docs/` 文件變更
- `refactor/` 程式碼重構

## 貢獻指引

### 課程內容

貢獻課程或修改現有課程時：

1. <strong>遵循現有結構</strong>:
   - 包含課程內容的 README.md
   - 包含練習的 Jupyter 筆記本
   - 作業 (如適用)
   - 連結至課前及課後測驗

2. <strong>包含以下元素</strong>:
   - 清晰的學習目標
   - 逐步說明
   - 附有註解的程式碼範例
   - 練習題
   - 其他資源的連結

3. <strong>確保內容易於使用</strong>:
   - 使用清晰、簡單的語言
   - 為圖片提供替代文字
   - 加入程式碼註解
   - 考慮不同的學習風格

### Jupyter 筆記本

1. <strong>清除所有輸出</strong> 再提交：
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

4. <strong>測試你的筆記本</strong> 提交前徹底測試

### Python 程式碼

遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/) 風格指引：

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

### 為測驗應用程式作出貢獻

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

3. <strong>確保成功建置</strong>:
   ```bash
   npm run build
   ```

4. **遵循 Vue.js 風格指南** 及現有慣例

### 翻譯

新增或更新翻譯時：

1. 遵循 `translations/` 資料夾中的結構
2. 以語言代碼作為資料夾名稱 (例如 `fr` 法文)
3. 維持與英文版本相同的檔案結構
4. 更新測驗連結，加入語言參數： `?loc=fr`
5. 測試所有連結及格式

## 拉取要求流程

### 提交前

1. <strong>更新你的分支</strong> 以同步最新變更：
   ```bash
   git fetch upstream
   git rebase upstream/main
   ```

2. <strong>測試你的變更</strong>:
   - 執行所有已修改的筆記本
   - 如有修改，請測試測驗應用程式
   - 確認所有連結都能正常運作
   - 檢查拼字和文法錯誤

3. <strong>提交你的變更</strong>:
   ```bash
   git add .
   git commit -m "Brief description of changes"
   ```
   
   撰寫清晰的提交訊息：
   - 使用現在式 (「新增功能」，而非「已新增功能」)
   - 使用祈使語氣 (「將游標移至……」，而非「游標移至……」)
   - 首行限制在 72 個字元內
   - 如相關，請引用問題和拉取要求

4. **推送至你的 fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

### 建立拉取要求

1. 前往 [儲存庫](https://github.com/microsoft/Data-Science-For-Beginners)
2. 按一下「Pull requests」→「New pull request」
3. 按一下「compare across forks」
4. 選取你的 fork 和分支
5. 按一下「Create pull request」

### 拉取要求標題格式

使用清晰且具描述性的標題，並遵循以下格式：

```text
[Component] Brief description
```

範例：

- `[Lesson 7] Fix Python notebook import error`
- `[Quiz App] Add German translation`
- `[Docs] Update README with new prerequisites`
- `[Fix] Correct data path in visualization lesson`

### 拉取要求說明

在拉取要求說明中包含：

- <strong>內容</strong>: 你作出了哪些變更？
- <strong>原因</strong>: 為何需要這些變更？
- <strong>方法</strong>: 你如何實作這些變更？
- <strong>測試</strong>: 你如何測試這些變更？
- <strong>螢幕截圖</strong>: 如有視覺變更，請附上螢幕截圖
- <strong>相關問題</strong>: 連結至相關問題 (例如「修正 #123")

### 審查流程

1. <strong>自動檢查</strong> 將在你的拉取要求上執行
2. <strong>維護人員會審查</strong> 你的貢獻
3. <strong>根據意見作出調整</strong> 並提交額外的變更
4. 獲批後， <strong>維護人員會合併</strong> 你的拉取要求

### 拉取要求合併後

1. 刪除你的分支：
   ```bash
   git branch -d feature/your-feature-name
   git push origin --delete feature/your-feature-name
   ```

2. 更新你的 fork：
   ```bash
   git checkout main
   git pull upstream main
   git push origin main
   ```

## 風格指引

### Markdown

- 使用一致的標題層級
- 在各個章節之間留空行
- 使用附有語言識別碼的程式碼區塊：
  ````markdown
  ```python
  import pandas as pd
  ```
  ````
為圖片加入替代文字： `![Alt text](image.png)`
- 保持合理的行長度 (約 80 至 100 個字元)

### Python

- 遵循 PEP 8 風格指南
- 使用有意義的變數名稱
- 為函數加入文件字串
- 適當時加入型別提示：
  ```python
  def process_data(df: pd.DataFrame) -> pd.DataFrame:
      """Process the input dataframe."""
      return df
  ```

### JavaScript/Vue.js

- 遵循現有的 Vue.js 3 元件模式
- 使用提供的 ESLint 設定
- 編寫模組化且可重用的元件
- 為複雜邏輯加入註解

### 檔案整理

- 將相關檔案放在一起
- 使用具描述性的檔案名稱
- 遵循現有目錄結構
- 不要提交不必要的檔案 (.DS_Store、.pyc、 node_modules、等等)

## 貢獻者授權協議

本專案歡迎各界作出貢獻和提出建議。大部分貢獻都需要你
同意貢獻者授權協議 (CLA) 聲明你有權利
並且確實授予我們使用你所作貢獻的權利。詳情請瀏覽
https://cla.microsoft.com.

提交拉取要求時，CLA-bot 會自動判斷你是否需要
提供 CLA，並為拉取要求加上相應標記 (例如標籤、留言)。只需按照
機械人提供的指示操作即可。使用我們 CLA 的所有儲存庫中，你只需完成一次此程序。

## 有疑問？

如有課程或設定方面的問題，請在
[專屬 Discord 頻道](https://aka.ms/foundry/discord).
請參閱 [SUPPORT.md](SUPPORT.md) 了解設定指引，以及
如何回報可重現的錯誤或提出功能要求。

## 感謝你!

你的貢獻讓這個課程對所有人都更加完善。感謝你抽出時間作出貢獻!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->