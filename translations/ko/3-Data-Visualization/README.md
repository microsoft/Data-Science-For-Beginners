# 시각화

![라벤더 꽃 위의 벌](../../../translated_images/ko/bee.0aa1d91132b12e3a.webp)
> 사진 제공: <a href="https://unsplash.com/@jenna2980?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Jenna Lee</a> 의 <a href="https://unsplash.com/s/photos/bees-in-a-meadow?utm_source=unsplash&utm_medium=referral&utm_content=creditCopyText">Unsplash</a>


데이터 시각화는 데이터 과학자의 가장 중요한 작업 중 하나입니다. 그림은 천 마디 말보다 많은 것을 전달하며, 시각화를 통해 급증, 이상치, 그룹화, 경향 등 데이터의 여러 흥미로운 특징을 찾아낼 수 있습니다. 이러한 특징은 데이터가 전하려는 이야기를 이해하는 데 도움이 됩니다.

이 다섯 개의 강의에서는 자연에서 얻은 데이터를 살펴보고 다양한 기법을 사용해 흥미롭고 아름다운 시각화를 만들어 봅니다.

노트북을 열기 전에 [공유 Python 환경](../INSTALLATION.md) 을 준비하세요 (pandas, NumPy, Matplotlib, Seaborn, PyWaffle)을 사용합니다. 각 노트북은 해당 노트북의 디렉터리를 작업 디렉터리로 설정해 실행하세요. 강의 README 예제에서는 `../../data`을 사용하고, `solution` 의 참조 노트북에서는 `../../../data`을 사용합니다. 제목만 있는 시작용 노트북은 분석을 직접 수행하도록 의도적으로 비워 두었습니다. R 패키지, 작업 디렉터리, 실행 확인에 관한 내용은 [R 설정 가이드](R/README.md).

저장소 루트에서 다음 명령으로 필요한 Python 검사를 실행하세요 `python -m unittest discover -s 3-Data-Visualization/tests -v`. 이 검사는 참조 노트북 4개, 상관관계 노트북, 영어 Python 강의의 코드 블록을 실행하고 렌더링된 그래프를 무시되도록 설정된 `artifacts`에 저장한 뒤 수치 결과를 확인합니다. 고전적인 예측 기법을 더 연습하고 싶다면 Microsoft의 [초보자를 위한 머신러닝](https://github.com/microsoft/ML-For-Beginners) 에서 이러한 데이터 탐색 기술을 더 발전시킬 수 있습니다.

| 주제 번호 | 주제 | 강의 링크 | 작성자 |
| :-----------: | :--: | :-----------: | :----: |
| 1. | 수량 시각화 | <ul> <li> [Python](09-visualization-quantities/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/09-visualization-quantities) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 2. | 분포 시각화 | <ul> <li> [Python](10-visualization-distributions/README.md)</li>  <li>[R](../../../3-Data-Visualization/R/10-visualization-distributions) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 3. | 비율 시각화 | <ul> <li> [Python](11-visualization-proportions/README.md)</li>  <li>[R](R/11-visualization-proportions/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 4. | 관계 시각화 | <ul> <li> [Python](12-visualization-relationships/README.md)</li>  <li>[R](R/12-visualization-relationships/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |
| 5. | 의미 있는 시각화 만들기 | <ul> <li> [Python](13-meaningful-visualizations/README.md)</li>  <li>[R](R/13-meaningful-vizualizations/README.md) </li> </ul>|<ul> <li> [Jen Looper](https://twitter.com/jenlooper)</li><li> [Vidushi Gupta](https://github.com/Vidushi-Gupta)</li> <li>[Jasleen Sondhi](https://github.com/jasleen101010)</li></ul> |

## 크레딧

이 시각화 강의는 🌸와 함께 다음 작성자들이 만들었습니다: [Jen Looper](https://twitter.com/jenlooper), [Jasleen Sondhi](https://github.com/jasleen101010) 및 [Vidushi Gupta](https://github.com/Vidushi-Gupta).

🍯 미국 꿀 생산량 데이터는 Jessica Li의 다음 프로젝트에서 가져왔습니다: [Kaggle](https://www.kaggle.com/jessicali9530/honey-production). 이 [데이터](https://usda.library.cornell.edu/concern/publications/rn301137d) 는 다음 기관에서 제공한 자료를 바탕으로 합니다: [미국 농무부](https://www.nass.usda.gov/About_NASS/index.php).

🍄 Agaricus/Lepiota 버섯 데이터는 다음에서 가져왔습니다: [Kaggle](https://www.kaggle.com/hatterasdunton/mushroom-classification-updated-dataset), Hatteras Dunton이 수정했습니다. 이 데이터는 아가미가 있는 버섯 23종에 해당하는 가상의 표본을 설명하며, 그 표본은 다음 자료를 바탕으로 합니다: *The Audubon Society Field Guide to North American Mushrooms* (1981). 원본 데이터셋은 1987년에 UCI 머신러닝 저장소에 기증되었습니다. 이 자료는 분석 연습용이지, 식용 버섯을 식별하기 위한 안내서가 아닙니다.

🦆 미네소타 새 데이터는 다음에서 가져왔습니다: [Kaggle](https://www.kaggle.com/hannahcollins/minnesota-birds) 에서 [Wikipedia](https://en.wikipedia.org/wiki/List_of_birds_of_Minnesota) 의 정보를 수집한 Hannah Collins가 만들었습니다.

이 모든 데이터셋은 다음 라이선스로 제공됩니다: [CC0: Creative Commons](https://creativecommons.org/publicdomain/zero/1.0/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->