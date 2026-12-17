# 의미 있는 시각화 만들기

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../../translated_images/ko/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 의미 있는 시각화 - _스케치노트: [@nitya](https://twitter.com/nitya)_ |

> “데이터를 충분히 오래 고문하면 무엇이든 자백하게 할 수 있다” — [로널드 코스](https://en.wikiquote.org/wiki/Ronald_Coase)

데이터 과학자의 기본 역량 중 하나는 여러분이 가질 수 있는 질문에 답하는 데 도움이 되는 의미 있는 데이터 시각화를 만드는 능력입니다. 데이터를 시각화하기 전에 이전 수업에서 했던 것처럼 데이터를 정리하고 준비해야 합니다. 그런 다음 데이터를 가장 잘 표현할 방법을 정할 수 있습니다.

이번 수업에서는 다음 내용을 살펴봅니다.

1. 적절한 차트 유형을 선택하는 방법
2. 오해를 부르는 차트를 피하는 방법
3. 색상을 사용하는 방법
4. 가독성을 고려해 차트 스타일을 지정하는 방법
5. 애니메이션이나 3D가 도움이 되는 경우와 데이터를 가리는 경우
6. 창의적인 시각화를 만드는 방법

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 적절한 차트 유형 선택하기

이전 수업에서는 ggplot2와 기본 R을 사용해 차트를 만들었습니다. 다음 표를 참고해 질문에 [적절한 차트 유형](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) 을 선택하세요.

| 해야 할 일:               | 사용할 차트:                 |
| -------------------------- | ------------------------------- |
| 시간에 따른 데이터 추세 표시 | 선형 차트                            |
| 범주 비교         | 0을 기준선으로 하는 막대 차트        |
| 전체와 부분 비교   | 막대 차트, 누적 막대 차트                |
| 관계 표시         | 산점도; 그룹을 비교하려면 패싯 사용 |
| 분포 표시         | 히스토그램, 상자 그림, 바이올린 그림          |
| 비율 표시           | 막대 차트; 하나의 전체를 이루는 부분이 몇 개뿐이라면 원형, 도넛형 또는 와플 차트 |

> ✅ 그래프로 나타내기 전에 숫자로 된 텍스트를 숫자형으로 변환하고, 단위와 결측값을 확인하세요. 시간 순서처럼 관측값을 연결하는 데 의미가 있을 때만 선을 사용하세요. 범주 이름이 자동으로 연속형 척도가 되는 것은 아닙니다.

## 오해를 피하세요

데이터 과학자가 데이터에 적합한 차트를 신중하게 선택하더라도, 데이터를 표현해 특정 주장을 뒷받침하는 방법은 많습니다. 때로는 데이터 자체의 신뢰성을 훼손하면서 말이죠. 오해를 부르는 차트와 인포그래픽의 사례는 많습니다.!

[![Alberto Cairo의 《차트는 어떻게 거짓말을 하는가》](../../../../../translated_images/ko/tornado.2880ffc7f135f82b.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 오해를 부르는 차트에 관한 컨퍼런스 발표를 보려면 위 이미지를 클릭하세요

이 차트는 날짜를 기준으로 X축을 뒤집어 진실의 반대를 보여 줍니다.

![잘못된 차트 1](../../../../../translated_images/ko/bad-chart-1.596bc93425a8ac30.webp)

[이 차트는](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 더욱 오해를 부릅니다. 시선이 오른쪽으로 향하면서 시간이 지남에 따라 여러 카운티의 COVID 확진자가 줄었다고 결론 내리기 쉽습니다. 하지만 날짜를 자세히 살펴보면, 오해를 부르는 하향 추세를 만들기 위해 날짜 순서를 바꿨다는 것을 알 수 있습니다.

![잘못된 차트 2](../../../../../translated_images/ko/bad-chart-2.62edf4d2f30f4e51.webp)

이 사례는 색상과 뒤집힌 세로축을 사용합니다. 사망자 수가 많을수록 페이지 아래쪽에 표시됩니다. 이 때문에 증가가 감소처럼 보일 수 있습니다. 차트에 법률이 시행된 시점을 표시한다고 해서 그 법률이 변화를 일으켰다는 점이 입증되는 것은 아닙니다.

![잘못된 차트 3](../../../../../translated_images/ko/bad-chart-3.e201e2e915a230bc.webp)

이 기묘한 차트는 비율을 얼마나 우스꽝스럽게 조작할 수 있는지 보여 줍니다.

![잘못된 차트 4](../../../../../translated_images/ko/bad-chart-4.8872b2b881ffa96c.webp)

허위 <strong>상관관계</strong> 란 의미 있는 인과 관계를 입증하지 않는 통계적 연관성이 있는 것처럼 보이는 관계입니다. [허위 상관관계](https://tylervigen.com/spurious-correlations) 에서는 이혼율과 마가린 소비량처럼 서로 관련이 없는 시계열을 예로 들어 이를 보여 줍니다. Reddit의 한 그룹에서는 [오해를 부르거나 혼란스러운 차트](https://www.reddit.com/r/dataisugly/top/?t=all).

도 모아 둡니다. 오해를 부르는 차트가 얼마나 쉽게 사람의 눈을 속일 수 있는지 이해하는 것은 중요합니다. 데이터 과학자의 의도가 선하더라도, 너무 많은 범주를 보여 주는 원형 차트처럼 잘못된 유형의 차트를 선택하면 오해를 불러일으킬 수 있습니다.

## 색상

위의 'Florida gun violence' 차트에서 색상이 차트에 의미를 더할 수 있음을 확인했습니다. 특히 ggplot2나 RColorBrewer처럼 검증된 다양한 색상 라이브러리와 팔레트를 제공하는 라이브러리로 만들지 않은 차트에서 그렇습니다. 차트를 직접 만든다면 [색채 이론](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 색상에만 의존하지 마세요. 직접 라벨을 붙이고, 쉽게 구분되는 점 모양이나 선 스타일을 사용하며, 충분한 대비를 제공하고, 텍스트 요약이나 데이터 표를 추가하세요. 툴팁은 마우스를 올리지 않아도 볼 수 있는 정보를 보완해야 하며, 대체해서는 안 됩니다.

색상의 의미는 문화와 맥락에 따라 달라집니다. 빨간색이 항상 위험을 뜻하거나 초록색이 항상 성공을 뜻하는 것은 아닙니다. 독자가 의미를 추측하게 하기보다 라벨로 색상의 대응 관계를 설명하세요.

변수 유형에 맞는 팔레트를 선택하세요.

| 변수 | 팔레트 | 예시 |
| --- | --- | --- |
| 순서가 없는 범주 | 순위를 암시하지 않는 구분되는 색상 | 조류 종 |
| 순서가 있는 숫자 값 | 순차형: 밝은색에서 어두운색으로 명확하게 이어지는 변화 | 낮은 값에서 높은 값까지의 생산량 |
| 의미 있는 중간값을 기준으로 한 값 | 발산형: 중립적인 중심에서 두 방향으로 뻗어 나가는 색상 | 0보다 낮거나 높은 변화 |

## 가독성을 고려해 차트 스타일 지정하기

읽기 어려운 차트는 의미가 없습니다. 라벨을 읽을 수 있는 크기를 선택하세요. 주 이름처럼 범주형 변수의 라벨이 길고 많다면 가로 막대 차트를 사용하거나 차트를 작은 패널로 나누세요.

축에 라벨을 붙이고, 필요하면 범례를 제공하며, 데이터를 더 쉽게 이해할 수 있도록 툴팁을 제공하세요.

라벨이 길다면 회전하기 전에 줄바꿈을 시도해 보세요. 선택 사항인 [plot3D 패키지](https://cran.r-project.org/web/packages/plot3D/index.html) 는 3차원 데이터를 그릴 수 있지만, 원근 때문에 점이 가려지고 비교가 왜곡될 수 있습니다. 세 번째 차원이 질문에 답하는 데 필요하지 않다면 2차원 보기나 작은 패널을 사용하세요. 이 수업에서는 plot3D를 설치할 필요가 없습니다.

![3D 차트](../../../../../translated_images/ko/3d.db1734c151eee87d.webp)

## 애니메이션 및 3D 차트 표시

애니메이션은 독자가 변화를 따라가는 데 도움이 될 수 있지만, 주의를 분산시키거나 비교 내용을 기억하기 어렵게 만들 수도 있습니다. 애니메이션 차트를 설계할 때는 일시 정지 제어 기능을 제공하고, 동작 줄이기 설정을 존중하며, 정적인 요약도 함께 제공하세요.

역사적 사례로는 Guardian의 *Bussed Out*, 이 있습니다. 이 프로젝트는 대화형 지도와 차트를 스크롤형 기사와 결합해, 미국 전역에서 노숙을 겪는 사람들을 다른 지역으로 이주시키는 프로그램을 조사합니다. 이를 현재 사용되는 라이브러리 설정 안내가 아니라 스토리텔링 사례로 참고하세요.

![버스 이동](../../../../../translated_images/ko/busing.8157cf1bc89a3f65.webp)

> 《Bussed Out: 미국은 노숙자를 어떻게 이동시키는가》 — [the Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study). 시각화: Nadieh Bremer와 Shirley Wu

이 수업에서 이러한 강력한 시각화 라이브러리를 깊이 있게 다루기에는 내용이 부족하지만, 라이브러리를 사용해 Vue.js 앱에서 D3를 직접 사용해 보고 《위험한 관계》를 애니메이션 소셜 네트워크로 시각화해 보세요.

> *《위험한 관계》* (1782)는 Choderlos de Laclos가 쓴 **서간체 소설**: 로, 편지를 통해 이야기를 전달합니다. 등장인물로는 Vicomte de Valmont와 Marquise de Merteuil이 있습니다. 발신자와 수신자를 매핑하면 그래프를 이야기의 완전한 설명으로 간주하지 않고도 누가 누구와 소통하는지 살펴볼 수 있습니다.

다음 도구를 사용해 웹 앱을 완성합니다. [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3 및 Vue의 호환성 빌드. <strong>노드</strong> 는 등장인물을 나타내고, <strong>링크</strong>, 또는 에지는 편지를 나타냅니다. 힘 시뮬레이션은 노드를 움직여 읽기 쉬운 레이아웃을 만듭니다. 노드를 끌면 위치가 바뀌지만, 그 아래의 서신 데이터는 바뀌지 않습니다. 거리 간격은 레이아웃 선택일 뿐, 우정이나 중요도를 측정한 값이 아닙니다.

오래된 그래프 컴포넌트는 이 연습을 위해 유지된 것이며, Vue 3의 기본 구현으로 제시된 것이 아닙니다. 외부 튜토리얼의 버전으로 바꾸지 말고 저장소에 포함된 프로젝트 종속성을 사용하세요. 애니메이션 보기는 접근성을 위한 완전한 대안을 제공하지 않습니다. 다른 사람을 위해 수정할 때는 발신자–수신자 표와 텍스트 요약을 포함하세요.

![liaisons](../../../../../translated_images/ko/liaisons.90ce7360bcf84765.webp)

## 프로젝트: D3.js를 사용해 네트워크 차트 만들기

> 이 R 트랙은 JavaScript 트랙과 [시작 프로젝트](../../13-meaningful-visualizations/starter/README.md) 및 [해결 프로젝트](../../13-meaningful-visualizations/solution/README.md) 를 공유합니다. 별도의 로컬 웹 앱은 없습니다.

1. 위에 링크된 공용 시작 프로젝트 README의 안내를 따르세요. 프로젝트 종속성을 설치하기 전에 npm과 지원되는 Node.js 버전이 있는지 확인하세요.

2. 열기 `3-Data-Visualization/13-meaningful-visualizations/starter/src`. 그 `assets` 폴더에는 번호가 매겨진 편지와 'to', 'from' 주석이 들어 있습니다.

3. 다음 내용을 완성하세요. `createLinks()` 에서 `components/Nodes.vue` 아래 조회표를 사용하세요. 이름은 정확히 일치해야 합니다. 두 데이터 세트 모두 일관되게 다음 이름을 사용합니다. `Cécile Volanges` (원래 철자가 잘못된 편지 1도 포함해 `Cécile de Volanges`).

인물 이름에서 노드 ID로 연결하는 조회표를 만들고, 편지마다 배열에 항목 하나를 추가하세요. `links` 이름을 알 수 없으면 편지를 잘못된 인물과 연결하는 대신 오류로 처리하세요.

```javascript
const ids = new Map(characters.map((name, id) => [name, id]));
if (ids.size !== characters.length) {
  throw new Error("Character names must be unique");
}
this.links = letters.map((letter) => {
  if (!ids.has(letter.from) || !ids.has(letter.to)) {
    throw new Error(`Unknown character in letter ${letter.letter_num}`);
  }
  return { sid: ids.get(letter.from), tid: ids.get(letter.to) };
});
```

다음으로 포함 여부를 확인하세요. `Map.has`: 노드 ID `0` 가 유효한지 확인하고, 알 수 없는 이름은 이전 편지의 끝점 정보를 재사용하지 말고 오류를 발생시켜야 합니다. 다시 빌드할 때는 배열에 항목을 중복 추가하지 말고 배열을 새로 만드세요. 그래프 회귀 테스트 명령과 노드 15개에 링크 176개가 있어야 한다는 기대 결과는 [공용 수업 자료](../../13-meaningful-visualizations/README.md) 에서 확인하세요.

실행 `npm run serve` 을 공용 시작 프로젝트 디렉터리에서 실행한 뒤 그래프를 살펴보세요. 네트워크를 해석하기 전에 여러 링크를 편지 기록과 대조해 보세요.

## 🚀 도전 과제

인터넷을 둘러보며 오해를 부르는 시각화를 찾아보세요. 작성자는 사용자를 어떻게 속이고 있나요? 의도적인 행동인가요? 시각화를 바로잡아 올바르게 보이도록 수정해 보세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 복습 및 자기 주도 학습

오해를 부르는 데이터 시각화에 관한 다음 글을 읽어 보세요.

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

역사적 자산과 유물의 다음 시각화를 살펴보세요.

https://handbook.pubpub.org/

애니메이션이 시각화를 어떻게 향상할 수 있는지에 관한 이 글을 읽어 보세요.

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 과제

[나만의 맞춤형 시각화 만들기](../../13-meaningful-visualizations/assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->