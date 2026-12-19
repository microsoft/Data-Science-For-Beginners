# 클라우드에서의 데이터 과학

![클라우드 이미지](../../../translated_images/ko/cloud-picture.f5526de3c6c6387b.webp)

> 사진 제공: [Jelleke Vanooteghem](https://unsplash.com/@ilumire) 출처: [Unsplash](https://unsplash.com/s/photos/cloud?orientation=landscape)

데이터나 학습 작업의 규모가 노트북의 용량을 넘어설 때 클라우드 리소스가 도움이 될 수 있습니다.
이 세 강의에서는 클라우드를 소개한 뒤, Azure Machine Learning Studio와 지원되는 Python SDK
를 사용한 고전적인 표 형식 데이터 분류를 살펴봅니다
v2 (`azure-ai-ml`). 과거 심부전 데이터 세트에는 **심부전 환자 중 추적 관찰 기간에 발생한
사망이 기록되어 있으며**, 심장마비나 심부전 발병이 기록된 것은 아닙니다.
이 자료는 교육용 예시이며 임상 의사 결정 도구가 아닙니다.

두 경로는 데이터/스키마 계약과 선택적 관리형 HTTPS 배포를 공유합니다.
로컬 준비 작업과 SDK 객체 검사는 Azure 계정 없이 수행할 수 있습니다. 실제 학습
및 배포에는 명시적인 작업 영역, 권한, 할당량 및 예산
승인이 필요하지만, 오프라인 검사에서는 <strong>아직</strong> 검증되지 않았습니다.

![프로젝트 스키마](../../../translated_images/ko/project-schema.420e56d495624541.webp)

## 주제

1. [데이터 과학에 클라우드를 사용하는 이유](17-Introduction/README.md)
2. [클라우드에서의 데이터 과학: "로우 코드/노 코드" 방식 ](18-Low-Code/README.md)
3. [클라우드에서의 데이터 과학: "Azure ML SDK" 방식 ](19-Azure/README.md)

## 선택형 추가 학습

Microsoft의 [초보자를 위한 생성형 AI](https://github.com/microsoft/generative-ai-for-beginners)
에서는 생성형 AI 애플리케이션을 만드는 방법을 다룹니다. 이는 별도의 선택형 학습
경로이며, 이 모듈에서 다루는 Azure Machine Learning Studio 및 SDK v2를 이용한 고전적인 표 형식 머신러닝의
선수 과정도 대체 과정도 아닙니다.

## 크레딧

이 강의는 ☁️와 💕의 도움을 받아 [Maud Levy](https://twitter.com/maudstweets) 와 [Tiffany Souterre](https://twitter.com/TiffanySouterre)

클라우드 예시에서는 [UCI Heart failure clinical records dataset](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records),
을 사용하며, 이 데이터 세트는 다음 라이선스에 따라 제공됩니다: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
19강에서는 두 클라우드 강의에서 사용한 정확한 원본 파일과 체크섬을 명시합니다.
이 데이터 세트에는 [Larxel이 공유한 Kaggle 미러](https://www.kaggle.com/andrewmvd/heart-failure-clinical-data);
도 있지만, 확인된 원본 데이터 대신 미러의 데이터를 임의로 사용하지 마세요

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->