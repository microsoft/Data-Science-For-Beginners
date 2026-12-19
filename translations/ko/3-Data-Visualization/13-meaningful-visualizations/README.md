# 의미 있는 시각화 만들기

|![ Sketchnote by [(@sketchthedocs)](https://sketchthedocs.dev) ](../../../../translated_images/ko/13-MeaningfulViz.4db6f1997e519908.webp)|
|:---:|
| 의미 있는 시각화 - _스케치노트: [@nitya](https://twitter.com/nitya)_ |

> “데이터를 충분히 오래 고문하면 무엇이든 자백하게 된다” -- [로널드 코스](https://en.wikiquote.org/wiki/Ronald_Coase)

데이터 과학자의 기본 역량 중 하나는 여러분이 궁금해하는 질문에 답하는 데 도움이 되는 의미 있는 데이터 시각화를 만드는 능력입니다. 데이터를 시각화하기 전에 이전 강의에서 했던 것처럼 데이터를 정리하고 준비해야 합니다. 그런 다음 데이터를 가장 잘 표현할 방법을 결정할 수 있습니다.

이 강의에서는 다음 내용을 살펴봅니다:

1. 적절한 차트 유형 선택하기
2. 오해를 부르는 차트 피하기
3. 색상 활용하기
4. 가독성을 높이도록 차트 스타일 지정하기
5. 애니메이션이나 3D가 도움이 되는 경우와 데이터를 가리는 경우
6. 창의적인 시각화 만들기

## [강의 전 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/24)

## 적절한 차트 유형 선택하기

이전 강의에서는 차트 작성에 Matplotlib과 Seaborn을 사용해 여러 가지 흥미로운 데이터 시각화를 만들어 보았습니다. 일반적으로 다음 표를 참고하면 질문에 맞는 [적절한 차트 유형](https://chartio.com/learn/charts/how-to-select-a-data-vizualization/) 을 선택할 수 있습니다:

| 필요한 작업:               | 사용할 차트:                 |
| -------------------------- | ------------------------------- |
| 시간에 따른 데이터 추세 표시 | 선형 차트                            |
| 범주 비교         | 0 기준선이 있는 막대 차트        |
| 전체와 부분 비교   | 막대 차트, 누적 막대 차트                |
| 관계 표시         | 산점도; 그룹 비교에는 패싯 사용 |
| 분포 표시         | 히스토그램, 상자 그림, 바이올린 플롯          |
| 비율 표시           | 막대 차트; 전체를 이루는 항목이 몇 개뿐이라면 원형, 도넛형 또는 와플 차트 |

> ✅ 숫자 텍스트는 그래프로 그리기 전에 숫자로 변환하고, 단위와 결측값을 확인하세요. 시간 순서처럼 관측값을 연결하는 데 의미가 있을 때만 선을 사용하세요. 범주 이름이 자동으로 연속형 척도가 되는 것은 아닙니다.

## 오해를 피하세요

데이터 과학자가 데이터에 맞는 차트를 신중하게 선택하더라도, 데이터 자체의 신뢰성을 훼손하는 대가를 치르면서 특정 주장을 입증하는 방식으로 데이터를 표현할 수 있는 방법은 많습니다. 오해를 유발하는 차트와 인포그래픽의 사례는 무수히 많습니다!

[![Alberto Cairo의 『How Charts Lie』](../../../../translated_images/ko/tornado.9f42168791208f97.webp)](https://www.youtube.com/watch?v=oX74Nge8Wkw "How charts lie")

> 🎥 위 이미지를 클릭하면 오해를 유발하는 차트에 관한 컨퍼런스 강연을 볼 수 있습니다

이 차트는 날짜를 기준으로 X축을 반전해 사실과 정반대를 보여 줍니다:

![잘못된 차트 1](../../../../translated_images/ko/bad-chart-1.93130f495b748bed.webp)

[이 차트](https://media.firstcoastnews.com/assets/WTLV/images/170ae16f-4643-438f-b689-50d66ca6a8d8/170ae16f-4643-438f-b689-50d66ca6a8d8_1140x641.jpg) 는 더욱 오해를 불러일으킵니다. 시선이 오른쪽으로 향하면서 시간이 지남에 따라 여러 카운티의 COVID 확진자 수가 감소했다고 결론 내리게 됩니다. 실제로 날짜를 자세히 살펴보면 오해를 유발하는 하락 추세를 만들도록 날짜 순서가 바뀌어 있음을 알 수 있습니다.

![잘못된 차트 2](../../../../translated_images/ko/bad-chart-2.c20e36dd4e6f617c.webp)

이 사례는 색상과 반전된 세로축을 사용합니다. 사망자 수가 많을수록 페이지 아래쪽에 표시됩니다. 이 때문에 증가가 감소처럼 보일 수 있습니다. 차트에 표시된 법률의 시행 시점만으로는 그 법률이 변화를 일으켰다고 단정할 수 없습니다:

![잘못된 차트 3](../../../../translated_images/ko/bad-chart-3.6865d0afac4108d7.webp)

이 기묘한 차트는 비율을 얼마나 우스꽝스럽게 왜곡할 수 있는지 보여 줍니다:

![잘못된 차트 4](../../../../translated_images/ko/bad-chart-4.68cfdf4011b45447.webp)

허위 <strong>상관관계</strong> 란 통계적 연관성이 있는 것처럼 보이지만 의미 있는 인과관계가 성립함을 입증하지는 않는 경우를 말합니다. [허위 상관관계](https://tylervigen.com/spurious-correlations) 는 이혼율과 마가린 소비량처럼 서로 관련 없는 시계열을 사용해 이를 보여 줍니다. Reddit 그룹에서도 [오해를 유발하거나 혼란스러운 차트](https://www.reddit.com/r/dataisugly/top/?t=all).

를 모으고 있습니다.

## 색상

위의 ‘Florida gun violence’ 차트에서 색상이 차트에 의미를 더할 수 있음을 확인했습니다. 특히 Matplotlib이나 Seaborn처럼 검증된 다양한 색상 라이브러리와 팔레트가 기본 제공되지 않는 도구로 만든 차트에서 더욱 그렇습니다. 차트를 직접 만든다면 [색채 이론](https://colormatters.com/color-and-design/basic-color-theory)

> ✅ 색상에만 의존하지 마세요. 차트에 직접 레이블을 붙이고, 구분 가능한 마커 모양이나 선 스타일을 사용하며, 충분한 대비를 확보하고, 텍스트 요약이나 데이터 표를 제공하세요. 툴팁은 마우스를 올리지 않아도 확인할 수 있는 정보를 보완해야 하며 대체해서는 안 됩니다.

색상이 의미하는 바는 문화와 맥락에 따라 다릅니다. 빨간색이 항상 위험을, 초록색이 항상 성공을 뜻하지는 않습니다. 독자가 의미를 추측하게 하지 말고 레이블로 색상과 의미의 대응 관계를 설명하세요.

변수의 종류에 맞는 팔레트를 선택하세요:

| 변수 | 팔레트 | 예시 |
| --- | --- | --- |
| 순서가 없는 범주 | 순위가 암시되지 않는 서로 다른 색상 | 조류 종 |
| 순서가 있는 숫자 값 | 순차형: 밝은색에서 어두운색으로 명확하게 이어지는 변화 | 낮음에서 높음까지의 생산량 |
| 의미 있는 중간값을 중심으로 한 값 | 발산형: 중립적인 중심에서 양쪽 방향으로 갈라지는 색상 | 0보다 낮거나 높은 변화 |

## 가독성을 높이도록 차트 스타일 지정하기

읽을 수 없다면 차트는 의미가 없습니다. 레이블을 쉽게 읽을 수 있는 크기를 선택하세요. 주 이름처럼 범주형 변수의 레이블이 길고 많다면 가로 막대 차트를 사용하거나 차트를 더 작은 패널로 나누세요.

축에 레이블을 붙이고, 필요하다면 범례를 제공하며, 데이터를 더 잘 이해할 수 있도록 툴팁을 제공하세요.

레이블이 길다면 회전하기 전에 줄바꿈을 시도해 보세요. [Matplotlib의 3D 도구 모음](https://matplotlib.org/stable/tutorials/toolkits/mplot3d.html) 은 3차원 데이터를 그릴 수 있지만, 원근감 때문에 점이 가려지고 비교가 왜곡될 수 있습니다. 세 번째 차원이 질문에 대한 답을 제공하는 경우가 아니라면 2차원 뷰나 작은 패널을 사용하세요.

![3D 플롯](../../../../translated_images/ko/3d.0cec12bcc60f0ce7.webp)

## 애니메이션과 3D 차트 표시

애니메이션은 독자가 변화를 따라가도록 도울 수 있지만, 주의를 산만하게 하거나 비교 내용을 기억하기 어렵게 만들 수도 있습니다. 애니메이션 차트를 만들 때는 일시 정지 기능을 제공하고, 동작 줄이기 설정을 존중하며, 정적인 요약도 함께 제공하세요.

역사적인 사례로 Guardian의 *『Bussed Out』*, 이 있습니다. 이 작품은 인터랙티브 지도와 차트를 스크롤형 기사와 결합해 미국 전역에서 노숙을 경험하는 사람들을 다른 지역으로 이주시키는 프로그램을 조사합니다. 현재의 라이브러리 설정 안내가 아니라 스토리텔링 사례로 참고하세요.

![이송](../../../../translated_images/ko/busing.7b9e3b41cd4b981c.webp)

> 의 시각 자료는 Nadieh Bremer와 Shirley Wu가 만들었습니다. “『Bussed Out: How America Moves its Homeless』”는 [Guardian](https://www.theguardian.com/us-news/ng-interactive/2017/dec/20/bussed-out-america-moves-homeless-people-country-study)에 실렸습니다.

이 강의만으로는 이 강력한 시각화 라이브러리를 깊이 있게 설명하기 어렵지만, 라이브러리를 사용해 Vue.js 앱에서 D3를 활용하고, 『Dangerous Liaisons』를 애니메이션 소셜 네트워크로 시각화해 보세요.

> *『위험한 관계』* (1782)는 Choderlos de Laclos가 쓴 작품으로, **서간체 소설**: 입니다. 즉, 편지로 이야기를 전달합니다. 등장인물에는 Vicomte de Valmont와 Marquise de Merteuil이 있습니다. 발신자와 수신자를 매핑하면 그래프를 이야기 전체의 완전한 설명으로 간주하지 않으면서 누가 누구와 소통하는지 살펴볼 수 있습니다.

다음 도구를 사용해 웹 앱을 완성합니다: [vue-d3-network](https://github.com/emiliorizzo/vue-d3-network), D3, 그리고 Vue의 호환성 빌드. 여기서 <strong>노드</strong> 는 등장인물을 나타내고, <strong>링크</strong>, 또는 간선은 편지를 나타냅니다. 힘 시뮬레이션은 노드를 움직여 읽기 쉬운 레이아웃을 만듭니다. 노드를 드래그하면 위치가 바뀌지만 서신 데이터 자체는 바뀌지 않습니다. 노드 사이의 거리는 레이아웃을 위한 선택일 뿐, 우정이나 중요도를 측정한 값이 아닙니다.

이전 그래프 구성 요소는 이 연습을 위해 유지된 것이며, Vue 3의 기본 구현으로 소개되는 것은 아닙니다. 외부 튜토리얼의 버전으로 바꾸지 말고 저장소에 포함된 프로젝트 종속성을 사용하세요. 애니메이션 뷰는 접근성을 위한 완전한 대안을 제공하지 않습니다. 다른 사람을 위해 응용할 때는 발신자–수신자 표와 텍스트 요약을 포함하세요.

![위험한 관계](../../../../translated_images/ko/liaisons.7b440b28f6d07ea4.webp)

## 프로젝트: D3.js를 사용해 네트워크 차트 만들기

> 이 강의 폴더에는 완성된 프로젝트를 담은 `solution` 폴더가 있으며, 참고용으로 확인할 수 있습니다.

1. 시작 폴더의 루트에 있는 README.md 파일의 지침을 따르세요. 프로젝트 종속성을 설치하기 전에 컴퓨터에서 NPM과 Node.js가 실행 중인지 확인하세요.

2. 다음 `starter/src` 폴더를 여세요. 소설의 모든 편지가 번호와 ‘to’, ‘from’ 주석과 함께 들어 있는 .json 파일을 찾을 수 있는 `assets` 폴더가 있습니다.

3. 의 코드를 완성해 `components/Nodes.vue` 시각화를 활성화하세요. 이름이 `createLinks()` 인 메서드를 찾아 다음 코드를 추가하세요.

각 등장인물 이름에서 해당 노드 ID를 찾을 수 있도록 조회 테이블을 만들고, 편지마다 링크를 하나씩 생성하세요. 이름은 정확히 일치해야 합니다. 데이터셋에서는 일관되게 `Cécile Volanges`를 사용하며, 1번 편지도 포함됩니다. (그 원본 표기는 `Cécile de Volanges`)였습니다. 간선을 만들기 전에 양쪽 끝점을 모두 확인하세요. 이름을 찾을 수 없을 때 노드 0을 대신 사용하거나 이전 편지의 끝점을 재사용하지 마세요.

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

`Map.has` 은 유효한 ID와 알 수 없는 이름을 구분합니다. `0`를 사용하면 그래프를 다시 만들 때 중복 간선이 생기는 것도 방지할 수 있습니다. 참고 솔루션에서는 이 알고리즘을 `this.links` 로 분리해 브라우저 없이 테스트할 수 있게 했습니다. 이 강의 디렉터리에서 `src/graph.mjs` 를 실행하세요. `node --test tests/graph.test.mjs`두 데이터셋 모두 15명의 등장인물 사이에서 정확히 식별된 링크 176개를 만들어야 합니다. 같은 등장인물 사이에 반복해서 오가는 편지는 각각 별도의 간선으로 유지됩니다.

JavaScript 배열과 브라우저 이벤트에 대한 선택적 배경 지식은 Microsoft의 [초보자를 위한 웹 개발](https://github.com/microsoft/Web-Dev-For-Beginners)을 참고하세요. 이 자료는 시각화 연습을 보완할 뿐, 대체하지는 않습니다.

를 실행하고 `npm run serve` 시작 폴더에서 그래프를 살펴보세요. 네트워크를 해석하기 전에 여러 링크를 편지 기록과 비교해 확인하세요.

## 🚀 도전 과제

인터넷을 둘러보며 오해를 유발하는 시각화를 찾아보세요. 작성자는 어떻게 사용자를 속이나요? 의도적인가요? 시각화를 올바른 모습으로 보여 주도록 수정해 보세요.

## [강의 후 퀴즈](https://ff-quizzes.netlify.app/en/ds/quiz/25)

## 복습 및 자기 학습

오해를 유발하는 데이터 시각화에 관한 다음 글을 읽어 보세요:

https://gizmodo.com/how-to-lie-with-data-visualization-1563576606

http://ixd.prattsi.org/2017/12/visual-lies-usability-in-deceptive-data-visualizations/

역사적 자산과 유물에 관한 다음 시각화를 살펴보세요:

https://handbook.pubpub.org/

애니메이션이 시각화를 어떻게 향상할 수 있는지 다룬 다음 글을 읽어 보세요:

https://medium.com/@EvanSinar/use-animation-to-supercharge-data-visualization-cd905a882ad4

## 과제

[나만의 맞춤형 시각화 만들기](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->