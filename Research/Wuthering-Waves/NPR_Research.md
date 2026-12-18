> 공개용 텍스트판. 원 보고서의 참조 이미지 및 별도 권리 확인이 필요한 자료는 포함하지 않습니다. 자체 Eevee 시험 파일은 [Blender](Blender/)에서 열 수 있습니다.

# 명조와 엔드필드의 캐릭터 셰이딩 연구

2026년 12월 17일 | 실측·공개 구현·제작 지침



---

## 01. 명조와 엔드필드의 캐릭터는 어디에 빛을 남기는가

얼굴의 평평한 색면과 입체적으로 보이는 옷을 함께 설계하는 방법. 원신·젠레스 존 제로와 비교하고, 공개 구현과 실제 파일로 검증 범위를 나눴다.

*그림 1. 이 연구가 제안하는 검수 순서. 현재 작업은 01~02에 해당한다.*

### 초록

명조의 알토와 엔드필드의 공개 화면을 보면 볼은 넓고 잔잔한 한 면으로 남고, 눈과 금속 장식에는 짧은 거리 안에 어두운 곳과 밝은 곳이 함께 들어간다. 같은 21픽셀 창으로 측정한 밝기 분포 폭은 볼에서 1.0과 1.6, 눈 주변에서는 163.7과 176.1이었다. 이는 두 장면에서 관찰된 배치다. 엔진의 재질 상수나 보편적인 비율은 아니다. [W3](https://cdn2.unrealengine.com/wuthering-waves-img-8-1920x1080-bc629e041eda.jpg?resize=1&w=1920)[E4](https://live.staticflickr.com/65535/55384146115_c2159f4ef3_h.jpg)

개발진 발언과 공개 구현은 다른 질문에 답한다. 명조 개발진은 간접광이 얼굴에 복잡한 얼룩을 만들지 않도록 노멀과 광색을 조정한 사례를 공개했다. 엔드필드 개발진은 일부 붓 자국이 빛과 시점에 따라 달라진다고 밝혔다. 반면 얼굴 맵의 채널 배치와 선을 미는 방향은 개별 재현 소스에서 직접 확인했다. [W2](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40)[E1](https://www.gcores.com/articles/192321)[C1](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves)[C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders)

### 현재 작업에 내리는 판단

안젤라의 첫 검수는 **원화와 같은 각도의 무조명 기본색과 가변 외곽선**으로 한다. 눈이 작아 보이면 먼저 눈 위를 덮는 머리와 눈꺼풀의 간격을 고친다. 광택이나 림으로 가리지 않는다. 형태 합격 뒤에만 얼굴 그림자, 머리 띠광, 옷의 재질 차이를 순서대로 켠다.

> **자료 범위**  
> 공개 정지 이미지 3장 · 영역 21곳 · 비교 창 63개 · 고정 버전 6개 저장소에서 받은 62개 파일 · Blender 4.3.2 구조 검사와 독립 모델 렌더 18장. 저작권이 확인되지 않은 원작 모델·맵은 패키지에 넣지 않았다.



---

## 02. 지금 열어 볼 자료 여섯 가지

자료 번호 또는 부록의 제목을 누르면 해당 원문이 열린다. 처음에는 모델과 원화, 그다음에는 재질과 개발자 발표 순서로 보는 편이 빠르다.

| 우선순위 | 직접 열기 | 눈여겨볼 지점 |
| --- | --- | --- |
| 01  비례 | 방랑자·양양 비교 [W7](https://arca.live/b/wutheringwaves/100421893) | 두 모델을 턱 기준으로 겹친 부분부터 본다. 턱 아래와 목의 접속이 다르면 같은 정면 인상이라도 옆모습이 달라진다. |
| 02  구조 | 김병관의 카르티시아 [W8](https://sketchfab.com/3d-models/cartethyia-b31be15a1e1f426cb29c77e9e3810e03) | 모델 검사기에서 외곽을 실제로 바꾸는 머리 덩어리와 표면 무늬를 구별한다. 뷰어가 안 열리면 다음 자료로 간다. |
| 03  원화 | 진천우 설정화 2안 [E5](https://image.gcores.com/c85fc148ad799e80603ea65866fe757c-3000-2000.jpg?x-oss-process=image/quality,q_90/format,webp) | 옷깃 두께, 앞의 끈이 뒤에서 연결되는 위치, 망토 사이의 빈 공간을 앞·옆·뒤에서 따라간다. |
| 04  대조 | Shuyuan Ji의 4방향 렌더 [E6](https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html) | UE와 Blender를 비교한 뒤 가장 아래의 얼굴·머리·천·홍채 그래프를 본다. 한 종류의 광택으로 해결하지 않는다. |
| 05  과정 | Vertex Arcade의 Hsin 분석 [W5](https://www.youtube.com/watch?v=ikn2o6ThIxk) | 01:05 얼굴, 04:18 선, 06:16 재질, 10:56 앞머리와 눈, 11:55 형상키, 13:51 리그. 저자가 붙인 챕터 순서다. |
| 06  근거 | KURO GAMES 발표 [W2](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40) | 38~42장. 그림자·간접광·반사가 왜 각기 다른 노멀과 상한을 쓰는지 확인한다. |

### 질문별로 찾아보기

| 쪽 | 질문 |
| --- | --- |
| 03~07 | 측정한 차이는 무엇인가? 개발자가 실제로 공개한 것은 어디까지인가? |
| 08~15 | 모델·노멀·얼굴·머리·눈·옷·선은 어떻게 분리하는가? |
| 16~20 | 실제 파일은 어떻게 구성됐나? 독립 모델로 무엇을 검증했나? |
| 21~23 | Blender와 UE에서 무엇을 분리하고, 안젤라 원화는 어떻게 대조할 것인가? |
| 24~27 | 모델 배포처와 제한, 기술별 연습법, 실험 재현 방법. |
| 28~36 | 자료 72건의 원문 링크, 작성자, 활용 범위와 확인 상태. |

> **열람 범위**  
> 영상은 저자 설명과 챕터를 검토했고, 뷰어는 게시 정보와 검사 항목을 확인했다. 영상을 전편 시청하거나 웹 3D를 직접 회전해 본 결과로 쓰지 않았다.



---

## 03. 무엇을 증거로 삼았나

화면을 보고도 알 수 있는 것과 코드를 열어야 알 수 있는 것을 나눴다. 서로 다른 구현에서 같은 결과가 나올 수 있기 때문이다.

| 구분 | 판단 가능한 것 | 판단할 수 없는 것 |
| --- | --- | --- |
| 개발진 발표·인터뷰 | 공개한 버전과 플랫폼에서 해결하려던 문제, 일부 구현 원리. [W1](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)[W2](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40)[E1](https://www.gcores.com/articles/192321)[E2](https://developer.apple.com/news/?id=cpt08xv8) | 모든 플랫폼·캐릭터의 동일한 구현, 현재 버전의 전체 그래프. |
| 재현 소스 | 특정 커밋이 읽는 채널, 좌표 변환, 조건문과 데이터 연결. [C1](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves)[C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders)[C3](https://github.com/chris0214/Arknights-Endfield-MME-Shader/tree/f9e90932a25678101e3e28a8d91663fa0706a4ed/EndfieldMME/internal) | 게임사 내부 코드와의 동일성, 컴파일 성공이나 GPU 시간. |
| 독립 모델 직접 검사 | 정점·삼각형·형상키·재질 연결·내장 맵의 해상도와 값 범위. [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san) | 원작 캐릭터의 폴리곤 예산과 내부 머티리얼. |
| 공개 화면 측정 | 어느 좁은 구역에서 밝은 점과 어두운 면이 만나는지. [W3](https://cdn2.unrealengine.com/wuthering-waves-img-8-1920x1080-bc629e041eda.jpg?resize=1&w=1920)[W4](https://cdn2.unrealengine.com/wuthering-waves-img-10-1920x1080-cba623d0b901.png?resize=1&w=1920)[E4](https://live.staticflickr.com/65535/55384146115_c2159f4ef3_h.jpg) | 물리적 광량, 거칠기 수치, 특정 머티리얼의 사용 유무. |
| 제작자와 커뮤니티 | 작업 순서와 비교 방법, 모델 구경·배포 경로. [W6](https://www.youtube.com/watch?v=Y8GILGpXbNk)[W7](https://arca.live/b/wutheringwaves/100421893)[E6](https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html)[E7](https://note.com/yuki_i_0402/n/n1a2e2a0af38c) | 저자가 직접 확인하지 않은 메커니즘, 원작 IP 이용 허가. |

### 비교를 망치는 세 가지 혼동

**첫째, MMD와 인게임 모델.** 같은 캐릭터라도 배포 과정에서 리그, 재질과 표정이 달라질 수 있다. 서로 겹쳐 보이는 부위가 있어도 동일 파일이라고 단정하지 않았다.

**둘째, 글에서 제시한 방법과 실제 코드.** 회전각을 사용한다고 적혀 있어도 텍스처에 각도를 저장했는지, 내적을 저장했는지, 런타임에서 뒤집는지를 각각 추적했다.

**셋째, 홍보 컷과 플레이 화면.** 명조의 특별 연출과 콘솔 업스케일링 사례는 최종 화면의 설득력을 보여 준다. 플레이 중 모든 조명이 그렇게 동작하는 것은 아니다.

> **한계**  
> 표본은 무작위 추출이 아니다. 문제를 잘 드러내는 위치를 골라 탐색했다. 반복 창 측정은 민감도 점검이지 통계적 유의성 검정이 아니다.



---

## 04. 볼을 비워 두면 눈이 살아난다

장면별로 피부 내부, 눈 주변, 액세서리를 같은 크기의 창에 넣었다. 밝기의 절대값보다 그 안에서 얼마나 큰 차이가 한꺼번에 나타나는지 봤다.

*그림 2. 21×21픽셀의 밝기 코드 분포 폭 P90−P10. 막대가 길수록 해당 범위 안에 서로 다른 밝기가 함께 있다. 원본은 명조 알토 PV [W3](https://cdn2.unrealengine.com/wuthering-waves-img-8-1920x1080-bc629e041eda.jpg?resize=1&w=1920), 엔드필드 PS5 Pro 공개컷 우측 [E4](https://live.staticflickr.com/65535/55384146115_c2159f4ef3_h.jpg).*

### 창 크기를 바꿔도 같은가

| 위치 | 중심 x, y | 11 px | 21 px | 31 px |
| --- | --- | --- | --- | --- |
| 명조  /  볼 | 1028, 483 | 1.0 | 1.0 | 1.3 |
| 엔드필드  /  볼 | 1140, 303 | 1.0 | 1.6 | 2.4 |
| 명조  /  눈 | 1068, 355 | 154.0 | 163.7 | 111.6 |
| 엔드필드  /  눈 | 1341, 235 | 66.1 | 176.1 | 182.4 |

엔드필드의 눈은 11픽셀에서 66.1, 31픽셀에서 182.4로 달라진다. 작은 창은 눈 내부만, 큰 창은 밝은 장식과 진한 경계까지 포함하기 때문이다. 두 장면 모두 창 크기를 바꾸어도 볼 안의 변화는 작았다.

> **검수에 적용**  
> 피부 전체를 균일하게 만들라는 뜻은 아니다. 눈꺼풀 아래, 콧날과 턱 아래처럼 모양을 설명해야 할 곳에서만 경계를 남겨 본다. 눈이나 금속이 과해지면 밝기를 올리지 않고 반짝이는 면적부터 줄인다.



---

## 05. 얼굴은 어두워져도 형태를 잃지 않는다

알토는 밝은 이마 바로 아래로 넓은 그림자가 지나간다. 단근의 세 장면은 볼의 색이 극적으로 바뀌어도 각 영역 안에서는 변화가 비교적 작다. [W3](https://cdn2.unrealengine.com/wuthering-waves-img-8-1920x1080-bc629e041eda.jpg?resize=1&w=1920)[W4](https://cdn2.unrealengine.com/wuthering-waves-img-10-1920x1080-cba623d0b901.png?resize=1&w=1920)

| 원본 · 위치 | RGB 중앙값 | 밝기 중앙값 | 밝기 폭 |
| --- | --- | --- | --- |
| 알토  이마 | 243,229,255 | 233.9 | 0.2 |
| 알토  눈썹 부근 | 119,105,122 | 109.2 | 4.8 |
| 알토  볼 | 108,94,107 | 97.9 | 1.0 |
| 단근  왼쪽 컷 볼 | 43,33,119 | 41.3 | 1.9 |
| 단근  중앙 컷 볼 | 35,33,109 | 39.0 | 2.0 |
| 단근  오른쪽 컷 볼 | 250,174,158 | 188.7 | 9.4 |

### 얼굴을 밝게 보정하기 전에

알토의 이마와 볼은 밝기 중앙값이 약 136코드 차이 난다. 대신 각각의 면 내부는 단순하다. 명조 개발진은 이 장면에 전용 그림자 텍스처를 썼다고 설명했다. 따라서 눈썹을 덮는 모양은 단순히 위에서 빛을 내려 비춘 결과라고 볼 수 없다. [W1](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)

단근은 중앙 컷과 오른쪽 컷의 볼 밝기 중앙값이 약 150코드 다르다. 이 차이는 각각의 조명 연출이 다르다는 관찰이며, 같은 얼굴·포즈에 색보정 한 가지만 바꾼 통제 실험은 아니다. 두 컷의 색을 평균 내어 피부 기본색을 만들면 양쪽 모두에 맞지 않는다.

### 측정 방법

```
Y′ = 0.2126 R′ + 0.7152 G′ + 0.0722 B′
D  = percentile(Y′, 90) − percentile(Y′, 10)
```

원본 이미지를 RGB 8비트 코드로 디코딩하고, 좌상단을 (0,0)으로 하여 정사각형 창을 잘라 계산했다. Y′는 표시 코드로 만든 요약값이다. 선형 휘도나 실제 빛의 세기가 아니다. JPEG 압축·톤맵·리사이즈·표시 감마·업스케일링이 결과에 영향을 준다.

> **재현 자료**  
> 원본 이미지 링크, 해시, 중심 좌표, 세 창의 중앙값과 백분위는 자료집의 START_HERE.md, measurements.tsv와 read_regions.py에 기록했다.



---

## 06. 얼굴로 들어오는 빛을 경로별로 다룬다

명조는 장면에 어울리는 빛을 유지하면서도, 얼굴이 실제 지형처럼 거칠게 음영을 받지 않도록 제어했다. 이 부분은 개발자가 직접 공개한 사례다. [W1](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)[W2](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40)

### 시간대가 바뀌어도 지켜야 하는 것

Solon Li는 시간대 곡선으로 환경 변화에 따른 캐릭터 밝기를 조절하고, 별도 캐릭터 조명 체계를 쓴다고 밝혔다. 기본색·마스크 그라데이션, 장면의 안정된 조명과 색보정 LUT도 함께 설명했다. 이때 **얼굴의 경계 모양과 장면 전체의 색을 별도 단계로 다루는 것**이 실무에서 유용하다. [W1](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)

| 공개 경로 | 개발진 설명 | 작업용 해석 |
| --- | --- | --- |
| 그림자  38장 | 래스터에서는 배경 CSM과 캐릭터 개별 그림자를 구분한다. RT에서는 인스턴스 구분과 별도 광선을 쓴다. | 배경의 거친 접촉 그림자가 캐릭터의 모든 면에 똑같이 덮이지 않도록 한다. |
| 간접광  39~41장 | 머리와 얼굴에 구면 노멀을 적용하고 카메라 쪽으로 노멀을 조금 기울인다. 간접광의 채도와 밝기를 제한하고 AO·피부 마스크로 조절한다. | 이 노멀을 피부 표면의 기본 노멀이나 외곽선 방향으로 덮어 쓰지 않는다. |
| 반사  42장 | 금속에서 MatCap을 기본으로 두고 반사를 보탠다. 해당 경로에서 거칠기 0~0.3999로 SSR 전환을 피하고 0.9 이상의 금속도를 거울처럼 취급한다. | 수치는 해당 렌더 경로의 스위치다. 일반적인 금속 재질 값이나 다른 엔진의 기본값으로 가져오지 않는다. |

### 모델링 단계에서 이미 준비하는 것

제작진은 표정 라이브러리를 형상키 기반으로 전환하고 관절에 RBF 보정을 적용한 사례도 밝혔다. 인상이 달라지는 주원인이 입꼬리 위치나 어깨 변형이면 조명을 만져도 해결되지 않는다. [W1](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)

> **적용 범위**  
> 2024년 인터뷰와 2025년 발표의 범위가 다르다. 후자의 레이 트레이싱 구현이 모바일에서 항상 쓰인다고 주장하지 않는다.



---

## 07. 재질을 더하기 전에 이유가 보이는 옷

개발진은 일부 캐릭터에서 조명과 관찰 위치에 따라 달라지는 회화적 붓 자국을 언급했다. 정확한 맵 종류나 수식은 공개하지 않았다. [E1](https://www.gcores.com/articles/192321)

### 직업과 실루엣

펠리카의 긴 지팡이를 문서 업무에도 쓸 수 있는 깃펜 형태의 짧은 도구로 바꾸었다는 설명이 좋은 예다. 캐릭터의 직업이 외곽선과 손에 쥐는 크기로 드러난다. 진천우 설정화 2안에서는 앞의 끈과 뒤집히는 외투, 뒤에서 갈라지는 면을 이어 보면 어느 선이 무늬이고 어느 선이 구조인지 구분하기 쉽다. [E1](https://www.gcores.com/articles/192321)[E5](https://image.gcores.com/c85fc148ad799e80603ea65866fe757c-3000-2000.jpg?x-oss-process=image/quality,q_90/format,webp)

| 근거 | 직접 확인한 내용 | 이 연구의 제안 |
| --- | --- | --- |
| 개발진 [E1](https://www.gcores.com/articles/192321)[E2](https://developer.apple.com/news/?id=cpt08xv8) | 콘크리트의 입자와 색반점을 재해석해 배경과 인물을 조화시킨다. Unity 위에 맞춤 렌더링 프레임워크를 구축했다. | 배경과 결 밀도를 비교한다. 기본 URP의 재질 이름을 곧바로 원작 사양이라 부르지 않는다. |
| 독립 재현 [E6](https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html) | UE 5.8에서는 얼굴과 머리의 명암 단계를 완화하고 신체·옷의 디테일을 남겼다. Cycles에서도 얼굴·머리와 몸을 나눠 조절했다. | 일단 무조명에서 네 방향 형태를 맞춘다. 그 뒤 어느 부위에 조명 반응을 허용할지 정한다. |
| 팬 모델 [E7](https://note.com/yuki_i_0402/n/n1a2e2a0af38c) | 의복 주름 노멀, 지면에 닿는 발 주변의 AO, 림·림 그림자, MatCap을 조합했다. | 발의 정적 AO를 과하게 굽지 않는다. 들어 올린 발에 접촉 그림자가 붙어 남는지 본다. |

### 동적인 붓 자국을 시험하려면

이 보고서의 실험안은 옷의 UV에 붓 자국 위치를 고정하고, 광원에 따라 그 범위 안에서 대비만 바꾸는 것이다. 카메라를 돌릴 때 문양이 표면 위를 미끄러지면 실패다. 자국의 위치·세기·반사 폭을 동시에 움직이면 원인을 찾기 어렵다.

> **공개 화면과 제작 파일의 경계**  
> PSSR 비교는 PS5 Pro 출력 사례다. 선이 또렷한 이유를 전부 메시나 셰이더에 돌리지 않는다. 업스케일 이전과 이후 자료가 없으면 같은 필터의 효과를 역산할 수 없다. [E3](https://blog.playstation.com/2026/07/15/arknights-endfield-on-ps5-pro-upgraded-pssr-launches-with-version-1-4/)[E4](https://live.staticflickr.com/65535/55384146115_c2159f4ef3_h.jpg)



---

## 08. 정면에 맞춘 뒤, 옆면에서 틀린 곳을 찾는다

같은 실루엣이라도 턱 밑의 깊이, 눈꺼풀의 경사, 목이 들어가는 위치가 다르면 고개를 돌리는 순간 다른 인물처럼 보인다.

### 얼굴 비교의 기준점을 한 번만 쓴다

사용자가 보낸 글은 방랑자와 양양의 턱을 기준으로 얼굴을 겹치고 목과 턱이 만나는 구조까지 비교한다. 이 방법을 같은 인물의 원화 검수에 쓸 때는 턱 하나만 일치시키지 않는다. 양눈 중심선, 턱끝, 귀가 시작되는 높이를 기록하고 원화·모델에 같은 화면 배율을 적용한다. [W7](https://arca.live/b/wutheringwaves/100421893)

| 각도 | 먼저 확인할 것 | 실수와 교정 |
| --- | --- | --- |
| 정면  0° | 눈 사이 간격, 눈꼬리 기울기, 턱 폭과 앞머리 하단의 삼각형 빈 공간. | 눈이 작다고 홍채부터 키우지 않는다. 눈꺼풀과 앞머리가 각각 가린 넓이를 분리한다. |
| 사선  35~45° | 먼쪽 눈의 가시 면적, 광대에서 턱으로 넘어가는 선, 앞머리 아래 음영의 근원. | 양눈이 정면과 똑같이 넓으면 투영·안구 깊이·얼굴 폭을 먼저 비교한다. |
| 측면  90° | 입술과 턱의 전후, 코끝 돌출, 목의 삽입점, 뒤통수와 머리 다발 사이의 거리. | 정면 시트만 있다면 추정면을 명시한다. 쐐기처럼 꺾이는 턱은 메시에서 고친다. |
| 후면  180° | 머리 뿌리, 겉깃·속깃의 겹침, 외투가 등·골반에서 떨어지는 거리. | 접힌 옷을 검은 선으로만 표시하지 않는다. 벌어진 끝과 겹쳐 들어간 순서가 중요하다. |

### 머리와 옷의 밀도

미카 스튜디오가 음림 사례에서 제안한 큰 덩어리와 보조 가닥의 강약은 유용하다. 다만 그 제작자가 언급한 등신 수를 다른 캐릭터의 규칙으로 적용하지 않는다. 한 장면의 화면 비율이 다르면 카메라 투영과 굽·머리 장식의 영향부터 제거한다. [W6](https://www.youtube.com/watch?v=Y8GILGpXbNk)[W8](https://sketchfab.com/3d-models/cartethyia-b31be15a1e1f426cb29c77e9e3810e03)

> **형태 승인 기준**  
> 외곽선 없는 단색 실루엣만 보아도 턱·머리·어깨·소매가 서로 구분돼야 한다. 원화에서 보이지 않는 측면은 가설로 남겨 승인 전까지 영구적인 디테일을 굽지 않는다.



---

## 09. 그림자 노멀과 외곽선 벡터는 다르다

같은 위치에 있는 정점이라도 표면을 비추는 방향과 외곽선을 밀어내는 방향은 달라도 된다. 이 둘을 합치면 단단한 모서리와 부드러운 선을 동시에 얻기 어렵다.

| 신호 | 역할 | 분리해야 하는 이유 |
| --- | --- | --- |
| 기하 노멀 | 실제 삼각형 면의 방향. 앞뒤 판정과 뒤집힌 면 확인. | 뒤집힌 메시를 조명 노멀로 덮으면 컬링과 그림자가 여전히 틀린다. |
| 조명 노멀 | 면 코너마다 필요한 방향을 저장한다. 얼굴과 머리에서 영역별로 방사형 저작 노멀을 시험한다. [B3](https://docs.blender.org/manual/en/4.5/modeling/modifiers/normals/normal_edit.html)[T3](https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf) | 브로치와 재킷 접힘처럼 단단한 경계까지 구면으로 처리하면 고무처럼 보인다. |
| 간접광용 노멀 | 환경광을 덜 잘게 받도록 특정 부위에서 부드러운 벡터를 사용한다. [W2](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40) | 간접광을 부드럽게 할 필요가 있어도 콧날의 실루엣이나 의상 주름을 바꾸지 않는다. |
| 외곽선용 벡터 | 붙어 있는 면들의 확장 방향을 맞춰, 분리된 노멀 경계에서 틈을 줄인다. [C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders) | 정점 위치가 같아도 머리와 피부처럼 분리된 표면은 평균을 함께 내지 않는다. |

### 실제 코드에서 어디를 보는가

엔드필드 Unity 재현본은 `EndfieldOutlinePass.hlsl` 7~55행에서 조명용 NORMAL과 다른 TEXCOORD7에 저장된 값을 −1~1로 복원한다. 탠전트·비탠전트·노멀 기저로 월드 방향을 만든 뒤 마스크에 따라 팽창한다. 카메라 거리 관련 일부 행은 주석이다. [C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders)

### 변형까지 묶어서 확인

T 포즈에서 옷깃과 관절의 루프를 정리한 뒤 팔을 내린 자세, 팔을 안으로 접은 자세, 고개를 돌려 숙인 자세에서 솔기와 선을 확인한다. 웨이트는 뼈에 대한 영향량이다. 그것만으로 물리 시뮬레이션이 작동한다는 증거가 되지 않는다. [W1](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)[W7](https://arca.live/b/wutheringwaves/100421893)[D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)

> **진단**  
> 광원만 돌릴 때 갈라지면 노멀·탠전트부터, 카메라만 돌릴 때 틈이 나면 선 팽창·깊이부터, 포즈에서만 관통하면 스키닝·형상키부터 살핀다.



---

## 10. 같은 이름의 얼굴 맵이 서로 다른 이유

현업에서 얼굴 SDF라고 부르는 맵 중에는 윤곽까지의 부호 있는 물리적 거리가 아니라, 광원이 돌아갈 때 각 픽셀이 어느 순서로 그늘에 들어갈지를 담은 맵이 있다. [T6](https://studioraming.github.io/mingtoon-docs/en/guides/face-sdf)[T9](https://media.gdcvault.com/gdc2024/Slides/GDC%2Bslide%2Bpresentations/Tanaka_Kosuke_3D_Toon_Rendering.pdf#page=124)

### 공개된 제작 사례

Hi-Fi RUSH 발표에서는 머리의 한쪽 180° 범위에서 광원을 5°씩 옮겨 36개 그림자를 구웠다. 아티스트가 각 마스크를 손으로 손본 뒤 거리장과 비슷한 보간으로 한 장에 모았다. 런타임에는 머리 기준 수평각을 π로 나눈 값을 경계로 쓰며, 반대편에서 오는 빛에는 U축을 뒤집는다. 발표가 인용한 2018년 miHoYo 강연은 이후 게임의 동일 구현을 입증하지 않는다. [T9](https://media.gdcvault.com/gdc2024/Slides/GDC%2Bslide%2Bpresentations/Tanaka_Kosuke_3D_Toon_Rendering.pdf#page=124)

| 읽는 곳 | 실제로 비교하는 값 | 놓치기 쉬운 차이 |
| --- | --- | --- |
| 명조 재현 [C1](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves) | 머리 오른쪽과 빛의 XZ 내적으로 좌우를 판단한다. 정면 내적을 f라 할 때 (1−f)/2를 마스크 A와 비교한다. | 정면 내적이 −0.5 아래로 갈 때를 구분한다. 투영한 축을 다시 정규화하지 않아 광원 고도도 결과에 작용할 수 있다. |
| 엔드필드 재현 [C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders) | 별도 맵의 R과 G를 평균 낸 뒤 외부 임계값과의 차이를 시그모이드로 조정한다. 뒤집기 신호도 따로 받는다. | 장면 그림자와 턱 영역의 감쇠가 뒤따른다. 이 얼굴 분기에는 추가 광원을 누적하지 않는다. |
| 펠리카 재현 [C4](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader) | 저자는 RG를 임계 범위, B를 림 방향으로 구분한다. 다른 맵에서 SSS 영역·목 연결·림 제한을 다룬다. | 같은 작품을 참고했어도 위의 RG 평균 코드와 다르다. 이름만 보고 마스크를 복사하지 않는다. |

### 작업용 최소 규칙

광원 방향은 표면에서 빛을 향하는 벡터로 통일한다. 머리의 앞·오른쪽·위 축을 같은 공간에서 정규화한다. 광원이 바로 머리 위에 있으면 수평 성분이 사라지므로 마지막으로 유효했던 방위 또는 전용 위쪽 그림자로 부드럽게 넘긴다.

> **비대칭 주의**  
> 앞머리나 뺨 장식이 좌우로 다르면 얼굴 명암만 대칭으로 시험한다. 실제 머리카락이 드리우는 그림자까지 뒤집으면 가르마와 맞지 않는다.



---

## 11. 마스크 한 장을 잘못 읽으면 생기는 일

입력값이 0.5인 회색을 색상 텍스처처럼 sRGB 해제하면 선형 수치는 약 0.214가 된다. 그 값이 밝기가 아니라 임계 각도라면 그림자는 예상보다 일찍 움직인다. [T8](https://www.w3.org/TR/css-color-4/#color-conversion-code)[B2](https://docs.blender.org/manual/en/4.5/render/color_management.html)[B7](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-texture-masks-in-unreal-engine)

*그림 3. 0~1을 0~180°에 선형으로 대응시킨 독립 계산. 101개 입력으로 두 수치 경로를 비교했다. 실제 게임의 각도 응답을 역산한 그래프가 아니다.*

| 저장값 | 각도형 정상 | 각도형 잘못 읽음 | 내적형 정상 | 내적형 잘못 읽음 |
| --- | --- | --- | --- | --- |
| 0.25 | 45.0° | 9.2° | 60.0° | 26.1° |
| 0.50 | 90.0° | 38.5° | 90.0° | 55.1° |
| 0.75 | 135.0° | 94.0° | 120.0° | 92.6° |

각도형은 θ = πt, 내적형은 θ = acos(1−2t)다. 위 표의 내적형은 수평 단위벡터와 추가 조건이 없는 경우만 계산했다. 똑같이 0.5를 저장해도 잘못 읽은 쪽은 38.5° 또는 55.1°까지 달라진다.

RGB 채널은 sRGB 설정을 확인한다. 많은 렌더러에서 알파는 색 변환을 받지 않으므로 A에 저장된 값에 이 오차를 일괄 적용할 수 없다. 먼저 실제 샘플값을 회색으로 출력해 본다.

> **실험의 상태**  
> calibrate.py로 계산 완료. 결과는 calibration.tsv에 101행으로 수록했다. 얼굴 그림자용 실제 엔진 패스나 안젤라 모델을 구동한 실험은 아니다.



---

## 12. 빛의 띠보다 머리 다발의 흐름이 먼저다

뿌리에서 끝까지 이어지는 방향을 알 수 없으면 이방성 광택은 작은 플라스틱 조각처럼 끊긴다. 반사 수치를 바꾸기 전에 모델의 결 방향을 눈으로 확인한다.

### 머리카락을 세 단계로 나누기

큰 다발은 뒤통수와 측면의 부피를 결정한다. 중간 다발은 헤어라인과 빈 공간을 만든다. 가는 잔가닥은 회전할 때 형태를 설명하는 곳에만 남긴다. 젠레스 존 제로 제작진은 덩어리와 띠처럼 단순화된 머리카락도 액션 컷에서 수동 조정한다고 설명했다. [W6](https://www.youtube.com/watch?v=Y8GILGpXbNk)[T2](https://s.inside-games.jp/article/2024/12/12/162341.html)

| 시험 | 확인할 내용 | 깨질 때 먼저 볼 것 |
| --- | --- | --- |
| 머리 방향 지도로 표시 | UV가 모근에서 끝까지 같은 방향으로 흐르는지 보고 화살표를 칠해 본다. | 좌우 대칭 섬의 방향 부호, 접힌 UV, 삼각형 탠전트와 모델 축. |
| 광원만 이동 | 가장 큰 띠가 다발의 곡률을 따라 움직이는지 본다. | 광택 폭보다 탠전트가 표면 노멀과 직교하는지, 반각 벡터가 불안정하지 않은지. |
| 카메라만 이동 | 밝은 부분이 문양처럼 머리에 붙거나 표면에서 떨어져 움직이지 않는지 본다. | 시점 기반 MatCap과 결 방향 광택이 같은 위치에 이중으로 들어가는지. |

### MME 재현본의 선택

C3의 헤어 코드는 PMX에 저작 탠전트가 없을 때 생기는 문제를 주석으로 설명한다. 25~68행에서는 노멀을 카메라 기준으로 일부 평탄화하고 결에 수직인 축을 구성한다. 재질 마스크로 두 방향을 섞어 2차원 룩업 텍스처를 읽고 역광 성분을 보탠다. [C3](https://github.com/chris0214/Arknights-Endfield-MME-Shader/tree/f9e90932a25678101e3e28a8d91663fa0706a4ed/EndfieldMME/internal)

머리 방향 축을 T, 광원과 시선의 반각 방향을 H라 하면 단순화한 띠의 기본 항은 √max(0, 1−(T·H)²)이다. 이 값을 거듭제곱하면 띠 폭이 바뀐다. 실제 두 번째 광택은 색과 위치를 분리해야 하며 단순히 세기를 두 배로 키운 효과와 다르다. [T4](https://history.siggraph.org/wp-content/uploads/2022/12/2004-Talks-Scheuermann_Practical-Real-Time-Hair-Rendering-and-Shading.pdf)

> **첫 검수에서는 끈다**  
> 이방성, 림, MatCap을 모두 끈 상태에서 앞머리와 눈 사이의 틈, 큰 다발의 곡률, 잔가닥이 사라지는 거리를 먼저 본다.



---

## 13. 눈의 선명도와 피부의 평면성을 분리한다

알토의 얼굴은 밝은 이마와 넓은 그늘을 갖지만, 작은 눈 안에서는 강한 명암이 남는다. 이 양립을 검수할 때는 눈을 밝히기보다 지워진 경계를 찾는다. [W3](https://cdn2.unrealengine.com/wuthering-waves-img-8-1920x1080-bc629e041eda.jpg?resize=1&w=1920)[E4](https://live.staticflickr.com/65535/55384146115_c2159f4ef3_h.jpg)

| 부분 | 플랫 상태에서 고칠 것 | 그 이후에 추가할 것 |
| --- | --- | --- |
| 눈꺼풀·속눈썹 | 윗선의 두께와 눈꼬리 각, 아래쪽 음영선의 끝. 먼쪽 눈이 앞머리에 묻히는 위치. | 깜빡임에서 각막과 눈꺼풀 관통부터 제거한다. 뒷머리 너머로 눈이 보이는 무조건적 깊이 무시는 배제한다. |
| 홍채·동공 | 홍채의 가장자리와 동공이 충분히 분리되는지, 흰자가 지나치게 밝지 않은지. | 그림에 고정된 반짝임과 시점에 따르는 광택을 다른 레이어에 둔다. 중복되면 하나를 끈다. |
| 뺨·코·턱 | 피부 기본색이 얼룩져 있지 않은지, 콧날 선의 방향이 옆모습과 일치하는지. | 얼굴 영역, 턱의 약한 반응, 머리 그림자 순서다. 보조색은 매끈한 영역 안에서만 작게 변화시킨다. |
| 귀·손·목 | 목과 얼굴의 색이 같은 기준으로 칠해졌는지 확인한다. | 혈색이나 얇은 부위의 투과색은 마지막에 별도 마스크로 시험한다. 모든 피부에 주황색 림을 돌리지 않는다. |

### 실제 파일이 주는 힌트

독립 샘플 Seed-san은 눈 두 재질이 몸과 다른 지도를 읽고, 저장된 외곽선 값이 있어도 선 모드 자체는 꺼져 있다. 엔드필드 Unity 재현본은 홍채 UV의 선택적 변위와 MatCap 합성을 분리한다. 둘을 같은 캐릭터의 파이프라인으로 읽으면 안 된다. [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)[C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders)

펠리카 뷰어의 작성자는 노멀 맵이 없다고 명시했다. 이 뷰어로 실루엣과 채색을 보는 것은 가능해도, 원작 의상에 노멀 맵이 없다고 결론 내릴 수는 없다. [E8](https://sketchfab.com/3d-models/arknights-endfield-perlica-bbed62b3479145acb45c679efffdba47)

> **피부 투과의 증거 수준**  
> 재현 코드에 SSS라는 이름이 있어도 실제 광학적 피하 산란을 계산한다는 뜻은 아니다. 조절된 색 변화와 물리 모델은 별개의 가설이다. [C4](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader)[C6](https://github.com/Foos-Blender-Archive/RyShade/tree/76b0584122a4ca4b330128e7f18b0a2db86700f1)



---

## 14. 검은 천과 검은 금속을 다르게 읽히게

플랫 단계에서는 재킷과 버클의 명도 차이, 겹쳐진 두께, 길이가 다른 반사 모양을 원화와 대조한다. 다음 단계에 와서야 빛을 움직인다.

| 재료 | 먼저 그리는 정보 | 회전할 때만 더할 정보 |
| --- | --- | --- |
| 직물 | 큰 주름이 당겨지는 봉제점과 방향, 두께가 바뀌는 끝단. | 넓고 약한 섬유광. 미세 노멀은 중거리에서 반짝이면 줄인다. |
| 코팅·가죽 | 몸을 감싸는 큰 면, 꺾이는 위치, 접힌 안쪽의 색. | 직물보다 좁은 반사. 손목·팔꿈치의 굽힘에도 반사선이 표면을 따라야 한다. |
| 도색 금속 | 가장자리 두께와 도색 면, 나란한 직선이 휘지 않는 구조. | 특정 각도에서 짧고 강하게 보이는 반사와 선별적인 환경색. |
| 장식·버클 | 중요한 빈틈과 잠금 구조. 작은 문양을 한 번에 모두 밝히지 않는다. | 시점에 따른 MatCap 또는 한정된 반사를 하나씩 켠다. [T5](https://graphicsinterface.org/proceedings/gi2001/gi2001-17/) |

### 채널의 이름보다 읽는 코드를 믿는다

한 재현 프로젝트는 ORM이라고 부르면서 R에 금속도, G에 반사율, B에 AO, A에 매끈함을 둔다. 또 다른 구현의 옷 파일에서도 B의 AO와 A의 매끈함을 확인했다. 일반적인 AO·거칠기·금속도 순서로 연결하면 전혀 다른 결과가 된다. [C4](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader)[C3](https://github.com/chris0214/Arknights-Endfield-MME-Shader/tree/f9e90932a25678101e3e28a8d91663fa0706a4ed/EndfieldMME/internal)

```
색   : BaseColor RGB → sRGB 디코딩 → 선형 조합
데이터 : Mask / 방향 / 폭 → Non-Color → 채널별 검사
거칠기 : Smoothness로 명시된 경우에만 1 − Smoothness
```

MatCap은 시점 공간의 방향을 구에 그려진 명암으로 바꾸는 방법이다. 엔드필드 재현 MME는 거친 옷에서 MatCap의 흐림 단계를 달리한다. 명조 발표가 설명한 RT 금속 반사와는 다른 구현이다. [T5](https://graphicsinterface.org/proceedings/gi2001/gi2001-17/)[C3](https://github.com/chris0214/Arknights-Endfield-MME-Shader/tree/f9e90932a25678101e3e28a8d91663fa0706a4ed/EndfieldMME/internal)[W2](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40)

> **검수 실패 예시**  
> 실내와 역광에서 버클이 항상 같은 흰 얼룩으로 보인다면, 기본색에 구워진 반사와 MatCap, 림이 동시에 더해졌는지부터 분리한다.



---

## 15. 외곽선은 선을 그리지 않을 곳부터 정한다

머리 외곽, 턱, 재킷 끝단과 눈 안쪽의 선은 같은 두께로 칠할 이유가 없다. 어두운 외곽선은 실루엣을, 밝은 림은 수광과 배경 분리를 설명한다.

| 방법 | 유리한 곳 | 실패 지점과 교정 |
| --- | --- | --- |
| 반전 외피 | 머리·옷 바깥 실루엣. 뒤집은 외피를 팽창해 원 모델 뒤의 테두리만 보인다. | 갈라진 코너를 별도 스무딩 벡터로 잇는다. 얇은 속눈썹과 안쪽 조각은 폭을 0으로 둔다. [C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders) |
| 화면 공간 | 거리별 두께 제어와 대상별 선택. 깊이·노멀·스텐실 차이를 본다. | 얇은 가닥이 흔들리면 해상도·시간 누적·패스 위치를 확인한다. 구분 없이 모든 깊이 경계에 선을 넣지 않는다. [B6](https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-materials-in-unreal-engine) |
| 직접 그린 선 | 눈꺼풀, 입꼬리, 앞머리 안쪽과 의상 봉제선. | 표정이 바뀌면 선이 눌리거나 어긋날 수 있다. UV와 형상키를 함께 본다. |

### 크기와 선 두께의 관계

정사영에서 0.5mm의 월드 폭을 세로 1,080픽셀로 찍는 경우, 세로 0.30m를 담으면 약 1.8픽셀이고 1.80m를 담으면 0.3픽셀이다. 이는 화면에 평행한 팽창을 가정한 근사다. 실제 두께는 경사·정점 마스크·AA에 따라 줄어든다. [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)[D3](https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_materials_mtoon-1.0/README.md)

HoyoToon의 명조 재현 패스는 정점 G로 폭을 곱하는 선택지를 두고, 탠전트와 노멀 중 한 방향을 쓴다. 엔드필드 Unity 재현 패스는 별도 벡터와 텍스처 마스크를 쓴다. 어느 쪽도 외곽선을 조명용 노멀 하나로만 정해야 한다는 근거가 아니다. [C1](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves)[C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders)

> **실전 기준**  
> 배경을 흰색과 거의 검은색으로 바꾸고 얼굴·반신·전신을 같은 출력 크기로 확인한다. 얇은 선은 죽더라도 눈구멍이 막히거나 턱선이 이중으로 보이지 않아야 한다.



---

## 16. 파일을 열어 보니 어떤 구조였나

재배포와 변경이 허용된 Seed-san 모델을 VRM 원본 구조와 Blender 양쪽에서 확인했다. 아래 숫자는 실제 두 게임의 캐릭터 예산이 아니다. [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)[D2](https://vrm.dev/en/licenses/1.0/)

| 메시 | 삼각형 | 해석 |
| --- | --- | --- |
| 머리카락 | 7,880 | 짧은 다발과 긴 덩어리가 볼과 눈 위를 가리는 정도를 확인한다. |
| 머리 뒷부분 | 238 | 전체 머리와 분리해 관절과의 연결을 본다. |
| 머리·얼굴 | 10,550 | 표정용 모프 타깃 43개가 있다. VRM 표정 프리셋 18개와는 다른 수치다. |
| 기계 팔 | 3,016 | 피부와 딱딱한 물체의 재질 경계를 대조한다. |
| 옷·몸 | 23,374 | 옷과 피부의 슬롯이 한 메시 안에 공존한다. 메시명으로 재질을 덮어쓰면 안 된다. |
| 합계 | 45,058 | 메시 5개, 스킨 5개, 노드 147개. Blender에서 만든 보조 구체는 제외했다. |

### 재질 17개 중 10개가 MToon을 사용한다

| 슬롯 | 실제 지도와 범위 | 판독할 때 주의할 점 |
| --- | --- | --- |
| 머리카락 | 기본색 512². 폭 마스크 256², 7~255. | 기준 폭 0.5mm. 마스크가 있는 부분은 이보다 얇아질 수 있다. |
| 몸의 기본색 | 1,024². 폭 마스크 512², 0~255. 명암 이동 512², 51~255. | 기준 폭 1.1mm. 폭과 명암 이동은 서로 다른 제어다. |
| 눈 2재질 | 1,024² RGBA를 공유한다. | 외곽선 모드가 꺼졌다. 저장된 수치만 보고 선을 켜면 원래 설정과 달라진다. |
| 표면·반사 | 몸과 가방 노멀 1,024², 플라스틱 MatCap 512². | 내장 이미지 15개 중 1개는 썸네일로, 셰이더 입력은 아니다. |

Blender의 뼈 132개 중 VRM 휴머노이드 역할은 51개다. 스프링 체인 9개와 충돌체 8개는 별도 데이터다. 범용 glTF 가져오기는 이 구조를 전부 재현하지 않으므로 원본 메타데이터를 기준으로 삼았다. [D3](https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_materials_mtoon-1.0/README.md)

> **파일 위치**  
> 자료집의 vrm_check.json과 blender_check.json을 나란히 연다. 모델 출처는 Seed-san model by VirtualCast, Inc. © VirtualCast, Inc. VRM Public License 1.0 적용. [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)[D2](https://vrm.dev/en/licenses/1.0/)



---

## 17. 같은 턱, 다른 선 굵기

광택과 조명을 끄고 텍스처와 선만 남겼다. 행은 시점, 열은 외피 팽창 배수다. 3배에서는 턱밑과 코에 두꺼운 선이 생긴다. 원작이나 안젤라 모델이 아닌 독립 대조군이다.

*도판: 0°  /  선 없음 (공개본에는 이미지 생략)*

*도판: 0°  /  기준 폭 (공개본에는 이미지 생략)*

*도판: 0°  /  3배 (공개본에는 이미지 생략)*

*도판: 42°  /  선 없음 (공개본에는 이미지 생략)*

*도판: 42°  /  기준 폭 (공개본에는 이미지 생략)*

*도판: 42°  /  3배 (공개본에는 이미지 생략)*

*도판: 90°  /  선 없음 (공개본에는 이미지 생략)*

*도판: 90°  /  기준 폭 (공개본에는 이미지 생략)*

*도판: 90°  /  3배 (공개본에는 이미지 생략)*

*그림 4. Blender 4.3.2 Cycles CPU, 640², 4샘플, 정사영 폭 0.35m, Standard, 노출 0. 월드 폭이 켜진 머리·머리카락·옷의 재질만 적용했다. 폭 마스크는 고의로 제외했다. MToon 완전 재현이 아니다.  /  Seed-san model by VirtualCast, Inc. © VirtualCast, Inc. [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)[D2](https://vrm.dev/en/licenses/1.0/)*

정면 턱의 중앙 열 x=320, y=545~579를 읽었다. 선을 뺀 영상보다 RGB 한 채널이라도 32 이상 차이 난 픽셀은 기준 폭 3개, 3배 폭 7개였다. 번짐과 계단 완화를 포함한 변화량이지 순수한 잉크 두께가 아니다.



---

## 18. 시선이 아니라 머리 기준으로 움직이는 그림자

광원만, 머리뼈만, 카메라만 바꿨다. 가상 광원 방향에 따라 넓은 색면을 바꾸는 독립 실험이다. 실제 게임의 마스크를 복원한 것이 아니다.

*도판: A1   광원 30° (공개본에는 이미지 생략)*

*도판: B1   머리 +35° (공개본에는 이미지 생략)*

*도판: C1   카메라 +35° (공개본에는 이미지 생략)*

*도판: A2   광원 100° (공개본에는 이미지 생략)*

*도판: B2   머리 −35° (공개본에는 이미지 생략)*

*도판: C2   카메라 −35° (공개본에는 이미지 생략)*

*그림 5. A는 머리·카메라 0°, B는 광원 65°·카메라 0°, C는 광원 65°·머리 0°. 8샘플. 주변 장면에서 광선을 쏘지 않고 피부 기본색에 독립적인 두 번째 색면을 합성했다.  /  Seed-san model by VirtualCast, Inc. © VirtualCast, Inc. [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)[D2](https://vrm.dev/en/licenses/1.0/)*

| 조작 | 머리와 빛 사이의 각도 | 기준선에서의 경계 x | 결과를 읽는 법 |
| --- | --- | --- | --- |
| A1 → A2 | 30° → 100° | −69.44 → +11.57mm | 같은 얼굴 안에서 그림자가 넘어간다. |
| B1 → B2 | 30° → 100° | −69.44 → +11.57mm | 머리가 돌아도 상대각이 같으면 A와 같은 위치다. |
| C1 → C2 | 65° → 65° | −28.94 → −28.94mm | 뺨의 보이는 면적만 바뀐다. 기준 좌표는 고정된다. |

경계는 영상에서 검출한 값이 아니라 셰이더에 전달한 파라미터의 검산이다. z=1.43m 기준에서 머리 중심의 오른쪽을 +x로 두고 x=(각도/180−0.5)/(4.8×방향 부호)로 계산했다. 머리를 좌우로만 돌린 조건이다.



---

## 19. 고개를 돌리자 뺨을 덮은 외곽선

위 두 장은 빛의 좌우를 바꾼 대조군이다. 아래 두 장은 같은 자세, 같은 빛에서 외곽선의 변형 순서만 다르다. 볼을 덮은 검은색은 그림자 값이 커서 생긴 현상이 아니다.

*도판: D1   광원 +65° (공개본에는 이미지 생략)*

*도판: D2   광원 −65° (공개본에는 이미지 생략)*

*도판: 실패   기본 자세에 고정된 외피 (공개본에는 이미지 생략)*

*도판: 교정   뼈 변형 후 다시 계산한 외피 (공개본에는 이미지 생략)*

*그림 6. 위쪽 경계는 −28.94mm와 +28.94mm로 좌우가 바뀐다. 아래는 머리 −35°, 광원 +65°. 같은 리그의 진단용 렌더로, 안젤라의 오류 화면은 아니다.  /  Seed-san model by VirtualCast, Inc. © VirtualCast, Inc. [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)[D2](https://vrm.dev/en/licenses/1.0/)*

기본 자세에서 만든 선이 머리뼈를 따라가지 않으면 가려져야 할 뒷면이 얼굴 앞까지 올라온다. 자세 계산이 끝난 메시에서 정점 위치와 노멀을 다시 읽어 외피를 갱신했다. 이후 눈과 볼의 검은 조각이 사라졌다.

> **원인 분리**  
> 두 B2 화면에서 RGB 중 하나라도 32 이상 달라진 부분은 32,192픽셀, 전체의 7.86%다. 실시간 환경은 별도 외피에도 같은 스키닝과 표정 변형을 적용하고, 그 뒤에 팽창시킨다.



---

## 20. 네 작품에서 서로 다른 질문을 가져온다

어떤 작품이 더 사실적인지를 순위로 매기지 않았다. 명조와 엔드필드를 중심에 두고, 원신과 젠레스 존 제로에서는 형태와 움직임을 검수하는 방법을 가져왔다.

| 작품 | 개발자 자료가 설명하는 것 | 독립 제작 사례에서 시험할 것 |
| --- | --- | --- |
| 명조 | 시간대별 캐릭터 밝기와 별도 조명. 공개한 RT 경로에서 그림자·간접광·반사의 역할 분리. [W1](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)[W2](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40) | 얼굴 맵 A와 후면 조건, 외곽선 폭의 정점 제어를 각각 켜고 끈다. 표정이 먼저 읽히는지 본다. [C1](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves) |
| 엔드필드 | 시점·조명에 따라 변하는 회화적 표현. 설정화에서 의상과 장비를 연결하는 방식. 맞춤 렌더러 사용. [E1](https://www.gcores.com/articles/192321)[E2](https://developer.apple.com/news/?id=cpt08xv8)[E5](https://image.gcores.com/c85fc148ad799e80603ea65866fe757c-3000-2000.jpg?x-oss-process=image/quality,q_90/format,webp) | 얼굴과 머리에서 색면을 지키며 옷·장비에는 재질별 반사 폭을 시도한다. 개발사 구현으로 단정하지 않는다. [E6](https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html)[C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders)[C3](https://github.com/chris0214/Arknights-Endfield-MME-Shader/tree/f9e90932a25678101e3e28a8d91663fa0706a4ed/EndfieldMME/internal) |
| 원신 | GDC 연사 초록은 애니메이션풍 오픈월드의 미술 방향을 설명한다. 얼굴 맵의 채널까지 밝힌 근거는 아니다. [T1](https://www.gdcvault.com/play/1027539) | 공개 재현 셰이더의 Lightmap AO를 꺼서 원래 그림에 있는 그늘과 추가 차폐를 분리한다. [C7](https://github.com/Hoyotoon/HoyoToon/blob/main/Shaders/Genshin%20Impact/HoyoToonGenshin.shader) |
| 젠레스 존 제로 | 개발진이 시네마틱에서 머리를 덩어리와 띠로 나눠 물리 계산과 손보정을 결합한 과정을 설명했다. [T2](https://s.inside-games.jp/article/2024/12/12/162341.html) | 머리가 회전할 때 띠광이 작은 섬으로 나뉘는지 본다. 별도 구현의 반사와 MatCap은 하나씩 켜 본다. [C8](https://github.com/Hoyotoon/HoyoToon/blob/main/Shaders/ZenlessZoneZero/HoyoToonZenlessZoneZero.shader) |

### 안젤라에 적용한다면

**얼굴에는 명조에서 배운 안정성을, 제복에는 엔드필드에서 관찰한 재료 구분을 우선한다.** 눈과 볼의 구분이 흐리면 첫 번째로 검토할 것은 림이 아니라 앞머리의 여백이다. 옷이 한 덩어리라면 반사값보다 옷깃의 겹침과 재봉 방향, 단추가 닿는 두께부터 확인한다.

그다음 전신 크기에서 고유한 실루엣이 남는지, 얼굴을 돌릴 때 큰 머리 덩어리가 잘 이어지는지 본다. 네 작품의 설정을 하나씩 모두 더하는 방식보다, 실패한 항목의 원인을 찾는 방식이 빠르다.

> **비교의 한계**  
> 원신과 젠레스 존 제로에는 같은 창 분석을 수행하지 않았다. 이 표는 측정 결과의 우열이 아니라 작업에 가져올 질문을 비교한다.



---

## 21. Blender에서는 색, 방향, 반사를 따로 본다

실제 렌더 실험은 Blender 4.3.2의 Cycles에서 했다. 아래 EEVEE 구성은 4.5 문서를 근거로 한 제작 제안이다. 두 렌더러가 같은 노드를 같은 방식으로 지원한다고 가정하지 않는다.

### 첫 통과: 무조명 텍스처와 외곽선만

```
색 이미지(sRGB) → Emission, Strength 1 → Material Output
알파가 있을 때: Transparent와 Emission을 해당 알파로 혼합
외곽선: 평가된 표면 → 부위별 폭 × 방향 → 뒷면만 표시
```

광택, 림, AO, 장면 그림자, 자동 색 변화는 끈다. Standard와 노출 0을 기록하고, 최종 보기 변환과 대조할 때만 AgX 등을 따로 비교한다. Emission은 장면에 영향을 줄 수 있으므로 별도 검수 장면과 독립 배경을 쓴다. [B2](https://docs.blender.org/manual/en/4.5/render/color_management.html)[B4](https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/emission.html)

### 두 번째 통과: 하나의 방향으로만 명암을 바꾼다

| 환경 | 시험할 연결 | 주의 |
| --- | --- | --- |
| EEVEE [B1](https://docs.blender.org/manual/en/4.5/render/shader_nodes/converter/shader_to_rgb.html) | Diffuse BSDF → Shader to RGB → 색 단계 변환 → Emission. 먼저 회색 구에서 확인한다. | Shader to RGB는 EEVEE 전용이다. 광원색이 경계까지 바꾸면 방향 내적 경로와 비교한다. |
| Cycles | 명시적인 키 방향과 저작 노멀 내적 → Map Range 또는 Color Ramp → 두 색을 합성한다. | 물리적인 차폐와 다른 값이다. 얼굴은 방향 마스크로 별도 처리하고 몸과 합친다. |
| 노멀 [B3](https://docs.blender.org/manual/en/4.5/modeling/modifiers/normals/normal_edit.html) | Normal Edit 대상은 얼굴·머리 정점 그룹부터 시작한다. 방사형과 방향형을 비교한다. | 옷과 장비에 일괄 적용하지 않는다. 적용 전후, 그리고 엔진으로 가져온 뒤를 비교한다. |

### 실제로 열어 볼 수 있는 노드

RyShade.blend에서 노드 그룹 7개, 머티리얼 14개, 테스트 메시 데이터 19개를 확인했다. RyShade 주 그룹은 48개 노드이고 리그는 없다. MaterialBall.obj는 12,814개 정점과 25,624개 삼각형이다. 저장소의 MTL이 없어 형상만 검증했다. [C6](https://github.com/Foos-Blender-Archive/RyShade/tree/76b0584122a4ca4b330128e7f18b0a2db86700f1)

> **쓸 때는**  
> 기존 캐릭터에 통째로 연결하지 않는다. 별도 테스트 파일에서 필요한 NodeTree만 불러와 밝기 조절이 어디서 일어나는지부터 추적한다.



---

## 22. Unreal에서는 노출까지 고정해야 비교가 된다

다음은 공개 문서와 실험을 바탕으로 한 구현안이다. 실제 안젤라 프로젝트에 적용하거나 엔진에서 컴파일한 결과가 아니다.

| 기능 | 구성 | 실패할 때 우선 검사 |
| --- | --- | --- |
| 검수용 재질 [B5](https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine) | Unlit에 기본색을 연결한다. 불투명, 알파 컷, 반투명 부위를 구분한다. | Unlit도 톤매퍼를 통과할 수 있다. 출력색이 파일 RGB와 다르면 감마 및 보기 변환을 먼저 본다. |
| 마스크 [B7](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-texture-masks-in-unreal-engine) | 색과 데이터 텍스처를 분리하고 후자는 sRGB를 끈다. 샘플러 형식과 압축 설정을 함께 기록한다. | 얼굴 경계가 멋대로 이동하면 값 0.5를 직접 표시한다. 다음으로 밉과 채널 섞임을 본다. |
| 노출 [B8](https://dev.epicgames.com/documentation/en-us/unreal-engine/auto-exposure-in-unreal-engine) | 한 진단 카메라와 고정 노출을 쓴다. 자동 노출은 마지막 환경 테스트에서만 다시 켠다. | 얼굴이 배경 밝기에 따라 갑자기 변하면 캐릭터 셰이더보다 노출 적응부터 분리한다. |
| 윤곽 [B6](https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-materials-in-unreal-engine) | 스텐실로 대상 선택. 깊이 경계와 외피를 각각 확인한다. | 같은 곳에 검은 선이 두 줄 생기면 후처리와 외피가 중복되었는지 본다. |

### 머리 기준 그림자: 직접 설계한 의사 코드

```
q = float2(dot(L, Right), dot(L, Forward));
d = q / max(length(q), 1e-5);
u = d.x < 0 ? 1 - uv.x : uv.x;
t = acos(clamp(d.y, -1, 1)) / PI;
e = readLinearMask(u, uv.y) - t;
w = max(minWidth, 0.5 * fwidth(e));
lit = smoothstep(-w, w, e);
result = lerp(topOrBottomMask, lit, smoothstep(0.02, 0.12, length(q)));
```

L은 표면에서 광원으로 향하는 단위 벡터다. 위·아래에 가까운 빛은 머리 위축과의 내적으로 구분해 별도 마스크를 고른다. 0.02와 0.12는 시험값이다. fwidth는 픽셀에서 이웃 값의 변화량을 근사해 얇은 경계를 완화한다. [T7](https://learn.microsoft.com/en-us/windows/win32/direct3dhlsl/dx-graphics-hlsl-fwidth)

> **실제 적용 전**  
> 머리뼈의 축은 캐릭터별로 넘긴다. 단일 전역 회전값을 공유하면 두 명이 반대쪽을 볼 때 한쪽의 그림자가 틀린다. 실험은 수평 회전만 검증했다.



---

## 23. 먼저 원화와 틀린 부분을 찾아낼 화면

아래는 제작팀에 넘길 검수 규격이다. 17~19쪽은 허가된 다른 모델의 선행 실험이며, 안젤라의 형태·텍스처·리그는 이 연구에서 합격 처리하지 않았다.

### 지금 필요한 화면

*그림 7. 카메라를 고정한 4열 대조. 각도가 다른 원화를 옆에 붙여 놓고 비례를 재지 않는다. 3D 모델에서 없는 면을 그린 곳은 가설로 표시한다.*

| 단계 | 같은 조건에서 비교할 것 | 다음 단계로 넘기지 않는 조건 |
| --- | --- | --- |
| 1  T 포즈 | 정면·양쪽 3/4·측면·후면. 정사영에서 머리 높이로 좌표를 통일하고 눈꼬리·턱·어깨·소매 끝을 기록한다. | 시점마다 눈높이가 바뀌거나 목의 시작점이 틀림. 원화의 원근에 맞추지 않고 신체부터 변형함. |
| 2  기본색 | 모든 물리 광택을 끈다. 어두운 배경과 밝은 배경에서 머리, 리본, 눈과 제복의 큰 색면만 비교한다. | 그림자가 없어지면 소매와 몸이 구분되지 않음. 입체가 필요한 부분을 그림만으로 가림. |
| 3  외곽선 | 선 없음과 기준 폭을 비교한다. 얼굴·반신·전신에서 턱과 콧날, 머리 끝, 소매를 따로 본다. | 표정에서 선이 눈을 덮음. 팔을 내릴 때 검은 면이 생김. 앞머리 조각이 떨림. |
| 4  변형 | 팔 내리기·팔꿈치 접기·고개 좌우와 숙임·눈 감기·입 벌리기를 한 동작씩 확인한다. | 깃이 목을 통과함. 목과 턱 사이가 갈라짐. 눈꺼풀 선 또는 외피가 원래 자리에 남음. |

### 이후에만 켤 것

명암 테스트는 광원만, 머리만, 카메라만 돌려 원인을 나눈다. 그다음 한 번에 한 부위만 켠다. 눈 → 머리 띠광 → 옷과 금속 → 외부 조명 순서다. 얼굴이 달라 보이면 마지막으로 켠 효과를 꺼서 원인을 확인한다.

> **피드백을 남기는 단위**  
> 같은 카메라의 원화·수정 전·수정 후를 붙이고, 눈이나 턱이 어느 방향으로 얼마나 달라졌는지 표시한다. 새 렌더가 예뻐 보여도 시점이나 노출이 달라졌다면 비교를 다시 한다.



---

## 24. 실제 캐릭터를 어디서 확인할 수 있나

한국 커뮤니티에서 시작해 제작자 계정과 개별 모델의 게시 조건까지 추적했다. MMD용 배포판은 애니메이션·표정용으로 변환된 판본일 수 있어 게임용 메시와 같다고 볼 수 없다.

### 명조

| 경로 | 확인 사항 | 자료의 용도 |
| --- | --- | --- |
| 국내 공유 글 → 배포 계정 [P1](https://gall.dcinside.com/mgallery/board/view/?id=wutheringwaves&no=5974)[P2](https://www.aplaybox.com/u/811099367/model) | 국내 글은 공개한 계정과 활동 페이지를 찾는 단서다. 개별 게시물에 적힌 저자와 일치하는지 확인한다. | 여러 캐릭터와 형태를 찾는 출발점. 계정 화면은 스크립트를 요구한다. |
| 카르티시아 [M1](https://www.aplaybox.com/details/model/6qC03myCISp0) | 鸣潮 / 白泽 명의. 물리·웨이트·표정·툰을 다룰 수 있는 범위와 출처 조건을 명시한다. | 텍스처·부품 분리, 재배포 및 상업 이용은 금지한다. 원문 조건을 확인했고 파일은 동봉하지 않았다. |
| 心 두 형태 [M2](https://www.aplaybox.com/details/model/r9SvHzwXZyUG)[M3](https://mmd-baekseo.vercel.app/resources/2244) | 한국어 MMD 백서에 크레딧과 개변 관련 패널·본문 차이가 적혀 있다. 배포 페이지의 본문은 재확인하지 못했다. | 가입과 영상 한정 안내는 색인에 근거한다. 직접 파일을 받은 것처럼 기록하지 않았다. |

### 명일방주: 엔드필드

| 경로 | 확인 사항 | 자료의 용도 |
| --- | --- | --- |
| 국내 공유 글 → 팬 제작자 [P3](https://gall.dcinside.com/mgallery/board/view/?id=endfield&no=811053)[P4](https://www.aplaybox.com/u/760844862/model) | 茶叶味香皂 계정은 커뮤니티가 소개한 창작자 계정이다. 게임사의 공식 모델함이 아니다. | 관리자·미미노 등 개별 게시물별로 조건을 확인한다. |
| 미미노 [M4](https://www.aplaybox.com/details/model/ss0PD0Fo5Gln) | 팬 제작자는 일부 웨이트·표정·물리·의상 조정 조건과 개인 비영리 범위를 명시했다. | 분리·재배포는 금지한다. 팔로우·반응 요건을 사용자 계정으로 대신 진행하지 않았다. |
| 다른 게시처 [M5](https://www.deviantart.com/anhbanaa/gallery/100276755/arknights-endfield-model)[M6](https://www.deviantart.com/anhbanaa/art/Li-Zhiyan-MMD-Model-DL-1323750881) | DeviantArt의 Li Zhiyan 게시자는 원 제작자를 따로 적었다. 게시자와 제작자가 다르다. | 배포 주체를 추적하는 단서다. 재업로드 권한이나 압축 파일의 내용은 확인하지 않았다. |

> **조건이 충돌하면**  
> 게임사 지침 [M7](https://wutheringwaves.kurogames.com/p/jp/produce.html)[M8](https://endfield.gryphline.com/en-us/news/4497), 개별 모델 조건, 동봉 문서를 따로 기록한다. 기업 프로젝트에 적용할 수 있는지는 별도 문제다. 비영리 영상 허가를 업무용 캐릭터의 부품 사용 허가로 읽지 않는다.



---

## 25. 다운로드 수보다 중요한 것은 내부를 본 범위

제작자의 공개 구현과 자료의 출처가 다른 게임 모델을 분리했다. 실제 확보한 여섯 묶음에는 코드, 라이선스, 문서, 테스트 모델이 함께 포함된다. 62개 캐릭터를 뜻하지 않는다.

| 자료집 폴더 | 파일 | 직접 확인한 내용과 제한 |
| --- | --- | --- |
| wu [C1](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves) | 6 | GPL v3. 명조 재현 셰이더. common.hlsl 299~328행의 얼굴 분기와 외곽선 속성을 확인했다. |
| ef [C2](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders) | 10 | MIT. 엔드필드 Unity 재현. EndfieldLighting.hlsl 162~192행과 OutlinePass를 확인했다. |
| mme [C3](https://github.com/chris0214/Arknights-Endfield-MME-Shader/tree/f9e90932a25678101e3e28a8d91663fa0706a4ed/EndfieldMME/internal)[C5](https://github.com/chris0214/Arknights-Endfield-MME-Shader/blob/f9e90932a25678101e3e28a8d91663fa0706a4ed/ASSET_LICENSE_BOUNDARY_CN.md) | 30 | MIT인 내부 셰이더와 고지. 저자가 구분한 PMX·게임 텍스처·참고 리소스는 제외했다. |
| ry [C6](https://github.com/Foos-Blender-Archive/RyShade/tree/76b0584122a4ca4b330128e7f18b0a2db86700f1) | 7 | GPL v3. RyShade.blend의 그룹과 별도 OBJ의 형상, Unity 소스. 미완성 프로젝트이며 일부 외부 참조가 없다. |
| gltf [D4](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/AnisotropyDiscTest)[D5](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/AnimatedMorphCube) | 7 | 이방성 디스크와 모프 큐브. 모델 CC0, 메타문서 CC BY 4.0. 방향과 형상 변화를 분리 검증한다. |
| vrm [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)[D2](https://vrm.dev/en/licenses/1.0/) | 2 | 모델과 README. 원본을 변경하지 않았다. 이 샘플의 메타데이터는 저작자 표시를 요구하고 재배포와 변경을 허용한다. |

### 찾았지만 자료집에 넣지 않은 경로

레바테인과 원신 자산 목록 [P7](https://github.com/4163/laevatain-assets)[P8](https://github.com/SilentNightSound/GI-Model-Importer-Assets)은 원작 파일의 공유 허가를 확인할 수 없었다. 모델 검사기를 제공하는 카르티시아와 펠리카 [W8](https://sketchfab.com/3d-models/cartethyia-b31be15a1e1f426cb29c77e9e3810e03)[E8](https://sketchfab.com/3d-models/arknights-endfield-perlica-bbed62b3479145acb45c679efffdba47) 역시 공개 표기가 게임사의 권한을 보장하지 않는다. 게시 설명과 수치만 대조했다.

원신 향릉 [P5](https://www.aplaybox.com/details/model/t4ElwbdPgnnJ), 젠레스 존 제로 니콜 [P6](https://www.aplaybox.com/details/model/BJsPjGvX0gE9)은 검색 색인과 게시 경로까지만 확인했다. 일본의 엔드필드 팬 모델 [E7](https://note.com/yuki_i_0402/n/n1a2e2a0af38c)은 저자가 2026년 8월 28일부터 배포를 중지했다고 밝혀 제작기만 참조했다. 별도 도구 [A7](https://github.com/ijbolnation/endfieldtools/)는 실행하지 않았다.

> **보고서의 자료와 다른 것**  
> 명조·엔드필드의 재현 셰이더는 받았지만 게임에서 쓰인 원본 리그·메시·맵은 확보하지 않았다. 실측 대상으로 사용한 캐릭터는 Seed-san 한 종류다.



---

## 26. 아티스트에게 필요한 기술과 도구

설치 목록부터 늘리지 않는다. 먼저 손으로 한 번 원인을 구별한 다음, 반복되는 가져오기·각도 기록·오류 검사를 자동화한다. 플러그인의 코드를 사용할 수 있다고 샘플 모델도 함께 허가된 것은 아니다.

| 먼저 익힐 것 | 작은 연습 | 활용할 자료 |
| --- | --- | --- |
| 비례와 형태 | 눈과 턱의 기준점을 세 뷰에 놓고 앞뒤 폭을 수정한다. 조명은 꺼 둔다. | 원화 [E5](https://image.gcores.com/c85fc148ad799e80603ea65866fe757c-3000-2000.jpg?x-oss-process=image/quality,q_90/format,webp), 비교 [W7](https://arca.live/b/wutheringwaves/100421893), VRM [D1](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san) |
| 변형과 웨이트 | 눈을 감거나 팔을 내렸을 때의 관통을 형상키와 웨이트로 구분한다. | 모프 큐브 [D5](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/AnimatedMorphCube), Rain [D7](https://studio.blender.org/characters/rain/v4/) |
| 표면 방향 | 모서리를 살려야 하는 옷과 부드러워야 하는 얼굴에 서로 다른 노멀을 쓴다. | Normal Edit [B3](https://docs.blender.org/manual/en/4.5/modeling/modifiers/normals/normal_edit.html), 메인광 [A4](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample) |
| 텍스처 저작 | 모든 채널을 회색으로 따로 표시하고 용도를 표로 남긴다. 얼굴 광원 방향을 뒤집는다. | Face SDF [T6](https://studioraming.github.io/mingtoon-docs/en/guides/face-sdf), MToon [D3](https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_materials_mtoon-1.0/README.md) |
| 재질과 움직임 | 시점만 바꿔 띠광과 림의 움직임을 기록한다. 천과 금속에 같은 반사가 뜨는지 본다. | 디스크 [D4](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/AnisotropyDiscTest), EEVEE [D6](https://sketchfab.com/3d-models/free-download-mugicha-npr-shader-for-blender-a2a32069e9664746b9319a5f52fa30b4) |

### 추가 도구를 고를 때

| 목적 | 도구와 적용 조건 |
| --- | --- |
| VRM 확인 [A1](https://github.com/saturday06/VRM-Addon-for-Blender) | VRM Add-on for Blender. 확인 시점 저장소는 Blender 2.93~5.3, MIT 또는 GPL v3 선택지를 명시한다. 실제 호환은 해당 릴리스를 본다. |
| MMD 확인 [A2](https://github.com/MMD-Blender/blender_mmd_tools) | MMD Tools 4.x는 Blender 4.2~5.2용이다. GPL v3. 허가받은 PMX·PMD의 뼈와 모프 검사에 쓰며 PMX 편집기의 전체 대체재는 아니다. |
| Unity 비교 [A3](https://github.com/Unity-Technologies/com.unity.toonshader)[A4](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample)[A5](https://github.com/lilxyzw/lilToon) | 공식 Unity Toon Shader는 Companion License와 샘플 조건을 나눠 본다. 최소 URP 예제와 lilToon은 MIT다. 에디터·URP 버전을 먼저 고정한다. |
| 대조용 자산 [D8](https://vroid.pixiv.help/hc/en-us/articles/4402394424089)[A6](https://hub.vroid.com/en/characters/7939147878897061040/models/2292219474373673889) | VRoid 공식 샘플도 개별 사용 조건을 확인한다. VRoid_B는 추가 후보로, 이번 직접 렌더에는 쓰지 않았다. |

> **설치·유지보수**  
> 본 연구는 외부 플러그인 없이 Blender 기본 glTF 임포터와 Python으로 검사했다. 별도 플러그인은 테스트 파일에서 왕복 가져오기와 표정을 확인한 뒤 도입한다.



---

## 27. 같은 결과를 다시 얻는 방법

PDF는 읽기용, 자료집은 출처와 원본 확인용, 실험집은 렌더와 계산을 다시 실행하기 위한 묶음이다. 실행하지 않아도 실측표와 18장의 원본 렌더를 볼 수 있다.

| 파일 | 확인할 항목 |
| --- | --- |
| NPR_Study_Kit_62.zip | START_HERE.md → MANIFEST.tsv → source. 원 저장소 커밋, 파일별 SHA-256, 제작자와 라이선스, 메시·재질 검사 JSON과 63행 표를 확인한다. |
| NPR_Experiments.zip | NPR_Research.md와 72항목 출처 대장, 101행 수치 실험표, 외곽선 9장, 방향 8장, 실패 대조 1장, 경계 위치와 차이 측정표를 담았다. |
| 실험 표 | calibration.tsv는 색 처리에 따른 각도 변화, heading.tsv는 기준선의 이론 위치, trial_stats.tsv는 실제 렌더 간 변화 픽셀 수다. |

### 두 압축을 같은 새 폴더에 풀고 실행한다

```
python verify_kit.py
python calibrate.py > calibration.tsv
blender -b --factory-startup --offline-mode -Y -t 2 \
  --python-exit-code 1 -P seed_trial.py
blender -b --factory-startup --offline-mode -Y -t 2 \
  --python-exit-code 1 -P direction_trial.py
python measure_trials.py
```

Blender 4.3.2, Python 3과 NumPy·Pillow를 사용했다. 명령은 새 폴더의 같은 이름 결과물을 갱신한다. 운영체제별 한 줄 명령과 통제값은 실험집 README에 있다. 렌더러 버전과 하드웨어가 달라지면 픽셀까지 일치하지 않을 수 있다.

### 결론

두 작품에서 배울 만한 공통점은 **피부, 눈, 머리와 옷에 같은 양의 변화를 주지 않는 것**이다. 표시 화면의 짧은 거리 안에서 눈과 장식은 볼보다 크게 변했다. 어떤 수식이 그 폭을 만들었는지는 이 관찰만으로 결정할 수 없다.

> **제작 판단**  
> 형태가 안 맞을 때는 조명을 추가하지 않는다. 그림자가 틀릴 때는 머리 기준 방향과 맵의 수치 변환을 확인한다. 자세에서 선이 망가지면 셰이더 세기를 바꾸기 전에 외피의 변형 순서부터 확인한다.



---

## 28. 명조  /  개발 발언·측정·모델 분석

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[W1 | 명조 인터뷰 · 2024.05.21](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)** · Solon Li / Epic Games · 개발진  
시간대 곡선, 독립 조명, 기초 색·마스크 그라데이션, 표정·관절, 알토의 위쪽 광원. 인터뷰 원문. 게임의 내부 파일 제공처가 아님  
원문: <https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en>

**[W2 | Unreal Fest Tokyo · 2025](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40)** · Xin Wang / KURO GAMES · 개발진  
슬라이드 38~42. RT 그림자, GI용 구면 노멀과 피부 억제, MatCap 기반 반사 보강. 발표 자료. 해당 렌더 경로로 한정  
원문: <https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40>

**[W3 | 알토 PV 정지 화면](https://cdn2.unrealengine.com/wuthering-waves-img-8-1920x1080-bc629e041eda.jpg?resize=1&w=1920)** · KURO GAMES / Epic Games · 실측  
1920×1080, 8개 ROI. 눈 위의 평평한 그림자와 작은 금속 반점. 원화상 미동봉. 좌표·해시·코드 수록  
원문: <https://cdn2.unrealengine.com/wuthering-waves-img-8-1920x1080-bc629e041eda.jpg?resize=1&w=1920>

**[W4 | 단근 PV 장면 비교](https://cdn2.unrealengine.com/wuthering-waves-img-10-1920x1080-cba623d0b901.png?resize=1&w=1920)** · KURO GAMES / Epic Games · 실측  
1920×1080, 5개 ROI. 세 조명에서 볼의 명도·영역 내 변화. 원화상 미동봉. 좌표·해시·코드 수록  
원문: <https://cdn2.unrealengine.com/wuthering-waves-img-10-1920x1080-cba623d0b901.png?resize=1&w=1920>

**[W5 | Hsin 모델 해설 · 2026.10.03](https://www.youtube.com/watch?v=ikn2o6ThIxk)** · Vertex Arcade · 제작자  
제작사 제공·협찬 표기. 얼굴 01:05, 선 04:18, 앞머리 10:56, 리그 13:51. 저자 설명·챕터 확인. 전편 재생·모델 수령 아님  
원문: <https://www.youtube.com/watch?v=ikn2o6ThIxk>

**[W6 | 음림 MMD와 게임 · 2026.05.07](https://www.youtube.com/watch?v=Y8GILGpXbNk)** · 미카 스튜디오 · 제작자  
팔다리 비례, 팔 윤곽 폭, 강약 있는 머리 다발, 스타킹 해석. 저자 설명 확인. 신체 비율은 제작자의 견해  
원문: <https://www.youtube.com/watch?v=Y8GILGpXbNk>

**[W7 | 방순이 모델링 분석 · 2024.03.03](https://arca.live/b/wutheringwaves/100421893)** · 요청안받음 / 아카라이브 · 제작자  
사용자가 보낸 글. 방랑자와 양양의 턱·목·눈 정렬, 장식 웨이트, 부츠 경계. 글 본문 확인. 게임 파일과 동일하다는 주장은 채택하지 않음  
원문: <https://arca.live/b/wutheringwaves/100421893>

**[W8 | 카르티시아 · 3D 뷰어](https://sketchfab.com/3d-models/cartethyia-b31be15a1e1f426cb29c77e9e3810e03)** · 김병관 @libras / Sketchfab · 제작자  
Blender·3ds Max·Substance 3D Painter 제작, 75.2k 삼각형, 39.6k 정점. 설명·뷰어 항목 확인. 회전 재생·다운로드 권한 미검증  
원문: <https://sketchfab.com/3d-models/cartethyia-b31be15a1e1f426cb29c77e9e3810e03>



---

## 29. 엔드필드  /  개발 발언·측정·재현

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[E1 | 테스트판 개발진 인터뷰 · 2024.12.16](https://www.gcores.com/articles/192321)** · Wing / 海猫·hyf / GCORES · 개발진  
시점과 빛이 바꾸는 붓 자국, 펠리카 소품, 진천우 초안과 2안, 렌더러 개조. 인터뷰 직접 인용과 기자 설명을 구분  
원문: <https://www.gcores.com/articles/192321>

**[E2 | 렌더러 인터뷰 · 2026.06.02](https://developer.apple.com/news/?id=cpt08xv8)** · Will·Yayan / Apple Developer · 개발진  
Unity 기반의 맞춤 렌더링, 그래픽 추상화와 데이터 중심 구조. 인터뷰. 범용 URP 패스의 증거가 아님  
원문: <https://developer.apple.com/news/?id=cpt08xv8>

**[E3 | PS5 Pro PSSR · 2026.07.15](https://blog.playstation.com/2026/07/15/arknights-endfield-on-ps5-pro-upgraded-pssr-launches-with-version-1-4/)** · David Gu / Hypergryph · 개발진  
버전 1.4의 출력 선명도와 시간 안정성, 의상 표현 사례. PlayStation.Blog. 해당 플랫폼 한정  
원문: <https://blog.playstation.com/2026/07/15/arknights-endfield-on-ps5-pro-upgraded-pssr-launches-with-version-1-4/>

**[E4 | PSSR 공개 정지 화면](https://live.staticflickr.com/65535/55384146115_c2159f4ef3_h.jpg)** · Hypergryph / PlayStation.Blog · 실측  
1600×900, 오른쪽 NEW PSSR 부분 8개 ROI. 눈·볼·펜던트 구분. 원화상 미동봉. 좌표·해시·코드 수록  
원문: <https://live.staticflickr.com/65535/55384146115_c2159f4ef3_h.jpg>

**[E5 | 진천우 설정화 2안](https://image.gcores.com/c85fc148ad799e80603ea65866fe757c-3000-2000.jpg?x-oss-process=image/quality,q_90/format,webp)** · Hypergryph / GCORES · 관찰  
앞뒤의 비대칭 끈, 망토 분할, 머리 길이와 옆선의 차이. 인터뷰에 실린 원화. 이미지 미동봉  
원문: <https://image.gcores.com/c85fc148ad799e80603ea65866fe757c-3000-2000.jpg?x-oss-process=image/quality,q_90/format,webp>

**[E6 | 엔드필드풍 UE와 Cycles 대조](https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html)** · Shuyuan Ji · 제작자  
4각도 비교, 얼굴 AO·머리 NPR·천·홍채 MatCap 노드별 그림. 제작자 설명. 원 게임 그래프나 파일이 아님  
원문: <https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html>

**[E7 | lilToon 팬 모델 실험](https://note.com/yuki_i_0402/n/n1a2e2a0af38c)** · 射当ユウキ / note · 제작자  
채도, 의복 주름 노멀, 바닥 AO 베이크, 양·음의 림, MatCap. 원문에서 2026.08.28 배포 중단. 기법만 참고  
원문: <https://note.com/yuki_i_0402/n/n1a2e2a0af38c>

**[E8 | 펠리카 · 3D 뷰어](https://sketchfab.com/3d-models/arknights-endfield-perlica-bbed62b3479145acb45c679efffdba47)** · VuckyZ @VuckyZ123 / Sketchfab · 제작자  
60.9k 삼각형, 33.3k 정점. 게시자가 노멀 맵 부재 명시. CC BY 표기만으로 원 IP 허가가 되지 않음. 열람에 한정  
원문: <https://sketchfab.com/3d-models/arknights-endfield-perlica-bbed62b3479145acb45c679efffdba47>



---

## 30. 실제 코드를 비교할 수 있는 구현

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[C1 | 명조 재현 · HoyoToon](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves)** · HoyoToon 기여자 · 파일  
wu 6파일. 마스크 A, 수평축 반전, 정점 G 기반 선 두께 옵션. GPL v3 전문 동봉. 정적 코드만 확인  
원문: <https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves>

**[C2 | 엔드필드 캐릭터 · Unity](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders)** · TheOnlyProblem / congyuxiaoyoudao · 파일  
ef 10파일. RG 평균, 턱 처리, 홍채, TEXCOORD7의 스무딩 노멀. MIT 소스 및 고지 동봉. 게임 모델·텍스처 제외  
원문: <https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/tree/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders>

**[C3 | 엔드필드 재현 · MME](https://github.com/chris0214/Arknights-Endfield-MME-Shader/tree/f9e90932a25678101e3e28a8d91663fa0706a4ed/EndfieldMME/internal)** · 克里斯提亚娜 / chris0214 · 파일  
mme 30파일. 머리 LUT, 천과 눈 분기, 전용 탠전트 없는 모델 대응. MIT 내부 코드·허가 범위 고지 동봉. 게임 에셋 제외  
원문: <https://github.com/chris0214/Arknights-Endfield-MME-Shader/tree/f9e90932a25678101e3e28a8d91663fa0706a4ed/EndfieldMME/internal>

**[C4 | 펠리카풍 캐릭터 · URP](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader)** · Morgana-lgtm · 제작자  
독립 구현의 ORM 정의, 얼굴 SDF·Refine, 머리 방향 세터, 림. 저자 README. 별도 허가 불확실, 미동봉  
원문: <https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader>

**[C5 | 엔드필드 MME 허가 명세](https://github.com/chris0214/Arknights-Endfield-MME-Shader/blob/f9e90932a25678101e3e28a8d91663fa0706a4ed/ASSET_LICENSE_BOUNDARY_CN.md)** · 克里斯提亚娜 / chris0214 · 조건  
원저자가 MIT 코드와 게임 명칭 텍스처·PMX·참고용 파일을 구분. 동봉. 저자 허가가 확인되지 않은 자료 제외  
원문: <https://github.com/chris0214/Arknights-Endfield-MME-Shader/blob/f9e90932a25678101e3e28a8d91663fa0706a4ed/ASSET_LICENSE_BOUNDARY_CN.md>

**[C6 | RyShade · Blender와 Unity](https://github.com/Foos-Blender-Archive/RyShade/tree/76b0584122a4ca4b330128e7f18b0a2db86700f1)** · RyShade / Foos-Blender-Archive · 파일  
ry 7파일. 48노드 주 그룹, 재질 테스트 OBJ·Unity 소스. GPL v3. 작업 중 프로젝트, OBJ의 원 MTL 없음  
원문: <https://github.com/Foos-Blender-Archive/RyShade/tree/76b0584122a4ca4b330128e7f18b0a2db86700f1>

**[C7 | 원신풍 셰이더](https://github.com/Hoyotoon/HoyoToon/blob/main/Shaders/Genshin%20Impact/HoyoToonGenshin.shader)** · HoyoToon 기여자 · 코드  
재현 셰이더 속성. Lightmap AO 옵션과 머티리얼 분기 검토용. 열람. 원 게임 내부 공식 명세 아님  
원문: <https://github.com/Hoyotoon/HoyoToon/blob/main/Shaders/Genshin%20Impact/HoyoToonGenshin.shader>

**[C8 | 젠레스 존 제로풍 셰이더](https://github.com/Hoyotoon/HoyoToon/blob/main/Shaders/ZenlessZoneZero/HoyoToonZenlessZoneZero.shader)** · HoyoToon 기여자 · 코드  
MatCap과 다중 반사 속성 구조를 비교하는 용도. 열람. 원 게임 내부 공식 명세 아님  
원문: <https://github.com/Hoyotoon/HoyoToon/blob/main/Shaders/ZenlessZoneZero/HoyoToonZenlessZoneZero.shader>



---

## 31. 원본을 확인할 수 있는 독립 샘플

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[D1 | Seed-san · VRM 1.0](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)** · VirtualCast, Inc. / VRM Consortium · 파일  
vrm 2파일. 5개 메시, MToon 10재질, PNG 15장, 리그·표정. VRM Public License 1.0. 이 파일은 크레딧 필수, 원본 그대로 동봉  
원문: <https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san>

**[D2 | VRM Public License 1.0](https://vrm.dev/en/licenses/1.0/)** · VRM Consortium · 조건  
표시·재배포·변경·면책과 개별 메타데이터 조합 확인. 배포 시 원본 고지 및 파일별 조건 유지  
원문: <https://vrm.dev/en/licenses/1.0/>

**[D3 | MToon 1.0 표준](https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_materials_mtoon-1.0/README.md)** · VRM Consortium · 명세  
선 두께 단위, 마스크, 색 이동과 MatCap, 월드 좌표와 화면 좌표. 명세 열람. 별도 엔진이 동일한 동작을 보장하지 않음  
원문: <https://github.com/vrm-c/vrm-specification/blob/master/specification/VRMC_materials_mtoon-1.0/README.md>

**[D4 | 이방성 디스크 GLB](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/AnisotropyDiscTest)** · Eric Chadwick / Khronos · 파일  
12개 메시. 강도와 러프니스가 이방성에 미치는 영향 대조군. 모델 CC0, 메타문서 CC BY 4.0. gltf 폴더  
원문: <https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/AnisotropyDiscTest>

**[D5 | 형상키 큐브 GLB](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/AnimatedMorphCube)** · Microsoft / Khronos · 파일  
두 모프 사이 변화와 임포트 확인. D4와 합쳐 gltf 7파일. 모델 CC0, 메타문서 CC BY 4.0. gltf 폴더  
원문: <https://github.com/KhronosGroup/glTF-Sample-Assets/tree/6927e3f720516e33929f0361d564a2c075f4b3d2/Models/AnimatedMorphCube>

**[D6 | Mugicha NPR · EEVEE](https://sketchfab.com/3d-models/free-download-mugicha-npr-shader-for-blender-a2a32069e9664746b9319a5f52fa30b4)** · Mugicha3G / Sketchfab · 제작자  
Blender NPR 예제 장면과 매뉴얼을 안내하는 배포처. CC BY-SA 4.0 표기. 게시자 설명 확인, 추가 다운로드 미검증  
원문: <https://sketchfab.com/3d-models/free-download-mugicha-npr-shader-for-blender-a2a32069e9664746b9319a5f52fa30b4>

**[D7 | Rain 리그 v4](https://studio.blender.org/characters/rain/v4/)** · Blender Studio · 제작자  
표정, 포즈, 의상 관통을 평가할 비교 리그. 저자가 명시한 Blender Foundation 크레딧 유지. 미동봉  
원문: <https://studio.blender.org/characters/rain/v4/>

**[D8 | VRoid 공식 샘플 이용 조건](https://vroid.pixiv.help/hc/en-us/articles/4402394424089)** · pixiv / VRoid · 조건  
샘플 아바타별 조건 확인법. VRoid_B 등을 비교하는 경우. 공식 샘플도 일괄 CC0가 아님  
원문: <https://vroid.pixiv.help/hc/en-us/articles/4402394424089>



---

## 32. 모델 배포 조건과 팬 가이드

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[M1 | 카르티시아 전 형태 MMD](https://www.aplaybox.com/details/model/6qC03myCISp0)** · 鸣潮 / 白泽 · 조건  
게시일 2025.08.26. 물리·웨이트·표정·툰 조정 허용 범위 확인. 원문 확인. 출처 필수, 부품·텍스처 분리와 재배포·상업 금지. 미동봉  
원문: <https://www.aplaybox.com/details/model/6qC03myCISp0>

**[M2 | 心 두 형태 MMD](https://www.aplaybox.com/details/model/r9SvHzwXZyUG)** · 鸣潮 / 白泽 · 경로  
한국어 자료실에서 추적한 원 게시물. JS 화면. 실제 조건은 M3와 원문 상호 대조 필요. 파일 미수령  
원문: <https://www.aplaybox.com/details/model/r9SvHzwXZyUG>

**[M3 | 心 배포 조건 해설](https://mmd-baekseo.vercel.app/resources/2244)** · MMD 백서 · 경로  
개변·크레딧 표기가 패널과 본문에서 다름을 정리. 가입 후 다운로드, 영상 한정으로 안내. 한국어 2차 색인  
원문: <https://mmd-baekseo.vercel.app/resources/2244>

**[M4 | 미미노 MMD · 비공식](https://www.aplaybox.com/details/model/ss0PD0Fo5Gln)** · 茶叶味香皂 · 조건  
파생 모델. 물리·웨이트·표정과 의상 일부 변경을 조건부 허용. 본문상 개인·비영리, 분리·재배포 금지. 팔로우·반응 요구 표시. 미동봉  
원문: <https://www.aplaybox.com/details/model/ss0PD0Fo5Gln>

**[M5 | 엔드필드 배포 갤러리](https://www.deviantart.com/anhbanaa/gallery/100276755/arknights-endfield-model)** · anhbanaa / DeviantArt · 경로  
게시 제목과 제작자 출처를 찾는 보조 경로. 배포물 원 출처와 허가가 불확실. 열람에 한정  
원문: <https://www.deviantart.com/anhbanaa/gallery/100276755/arknights-endfield-model>

**[M6 | Li Zhiyan 배포 게시물](https://www.deviantart.com/anhbanaa/art/Li-Zhiyan-MMD-Model-DL-1323750881)** · anhbanaa / DeviantArt · 경로  
원 제작자로 茶叶味香皂를 기재. 직접 배포와 구분. 실제 아카이브와 재배포권 미확인. 원저자 우선  
원문: <https://www.deviantart.com/anhbanaa/art/Li-Zhiyan-MMD-Model-DL-1323750881>

**[M7 | 명조 2차 창작 안내](https://wutheringwaves.kurogames.com/p/jp/produce.html)** · KURO GAMES 일본어판 · 조건  
비영리 범위와 원소재의 단순 복제 제한을 구분. 일본어판 안내. 다른 지역까지 확대 해석하지 않음  
원문: <https://wutheringwaves.kurogames.com/p/jp/produce.html>

**[M8 | 엔드필드 팬 콘텐츠 가이드](https://endfield.gryphline.com/en-us/news/4497)** · GRYPHLINE 영문판 · 조건  
개인·비법인단체 범위, 비영리 정의, 실물 조형 관련 파일의 별도 제한. 공식 자원 추출이나 타인 파일 재배포 허가와 별개  
원문: <https://endfield.gryphline.com/en-us/news/4497>



---

## 33. 한국어 검색 경로와 재배포 구별

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[P1 | 명조 MMD 공유 글](https://gall.dcinside.com/mgallery/board/view/?id=wutheringwaves&no=5974)** · 디시인사이드 명조 갤러리 · 경로  
국내 게시물에서 공식 게시처 추적. 목록 찾기에만 사용. 이용 조건은 M1과 개별 모델에서 확인  
원문: <https://gall.dcinside.com/mgallery/board/view/?id=wutheringwaves&no=5974>

**[P2 | 명조 모델 모음](https://www.aplaybox.com/u/811099367/model)** · 鸣潮 / 模之屋 · 경로  
M1이 직접 기재한 공식 배포 계정. 계정 첫 화면은 JS 의존. 각 파일의 본문이 우선  
원문: <https://www.aplaybox.com/u/811099367/model>

**[P3 | 엔드필드 MMD 공유 글](https://gall.dcinside.com/mgallery/board/view/?id=endfield&no=811053)** · 디시인사이드 엔드필드 갤러리 · 경로  
팬 제작자 계정 추적. 공식 배포 목록 아님. 이용 조건은 M4 등에서 확인  
원문: <https://gall.dcinside.com/mgallery/board/view/?id=endfield&no=811053>

**[P4 | 엔드필드 팬 MMD 모음](https://www.aplaybox.com/u/760844862/model)** · 茶叶味香皂 / 模之屋 · 경로  
관리자, 미미노 등 팬 제작본을 찾는 경로. 공식 계정 아님. 개별 파일 조건 우선  
원문: <https://www.aplaybox.com/u/760844862/model>

**[P5 | 원신 향릉 MMD 후보](https://www.aplaybox.com/details/model/t4ElwbdPgnnJ)** · miHoYo / 观海 표기 · 경로  
원신 비교용 페이지. 검색 색인과 JS 화면 확인. 본문·회원 요건 재확인 전 미사용  
원문: <https://www.aplaybox.com/details/model/t4ElwbdPgnnJ>

**[P6 | 젠레스 존 제로 니콜 MMD 후보](https://www.aplaybox.com/details/model/BJsPjGvX0gE9)** · 观海子 표기 · 경로  
젠레스 존 제로 비교용 페이지. 검색 색인과 JS 화면 확인. 본문·회원 요건 재확인 전 미사용  
원문: <https://www.aplaybox.com/details/model/BJsPjGvX0gE9>

**[P7 | 레바테인 자산 목록](https://github.com/4163/laevatain-assets)** · 4163 / GitHub · 미확인  
비공식 자산 목록. 게시 정보만 확인. 게임 원본의 이용·전재·배포 허가 확인 안 됨. 다운로드 안 함  
원문: <https://github.com/4163/laevatain-assets>

**[P8 | 원신 자산 목록](https://github.com/SilentNightSound/GI-Model-Importer-Assets)** · SilentNightSound / GitHub · 미확인  
비공식 자산 모음. 게시 정보만 확인. 게임 원본의 이용·전재·배포 허가 확인 안 됨. 다운로드 안 함  
원문: <https://github.com/SilentNightSound/GI-Model-Importer-Assets>



---

## 34. 비교 작품과 기술 문헌

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[T1 | 원신 미술 방향 · GDC 2021](https://www.gdcvault.com/play/1027539)** · Haoyu Cai / miHoYo · 개발진  
애니메이션식 오픈월드와 실사풍의 구성 차이. GDC 연사 초록 확인. 내부 셰이더 공식으로 해석하지 않음  
원문: <https://www.gdcvault.com/play/1027539>

**[T2 | 젠레스 존 제로 · 2024.12.12](https://s.inside-games.jp/article/2024/12/12/162341.html)** · 디자인·애니메이션팀 / Inside Games · 개발진  
머리 블록과 띠, 시네마틱에서 동역학과 손보정. 원 인터뷰. 실시간 모발 셰이더의 증거로 쓰지 않음  
원문: <https://s.inside-games.jp/article/2024/12/12/162341.html>

**[T3 | Guilty Gear Xrd · GDC 2015](https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf)** · Junya Motomura / ASW · 발표  
형태를 위한 저작 노멀, 정점 신호, 외곽선에 관한 비교 선례. 발표자 원본 슬라이드. 네 작품에 전용됐다는 뜻이 아님  
원문: <https://media.gdcvault.com/gdc2015/presentations/Motomura_Junya_GuiltyGearXrd.pdf>

**[T4 | 실시간 헤어 · SIGGRAPH 2004](https://history.siggraph.org/wp-content/uploads/2022/12/2004-Talks-Scheuermann_Practical-Real-Time-Hair-Rendering-and-Shading.pdf)** · Thorsten Scheuermann · 문헌  
머리 방향과 하이라이트 이동, 이중 광택 제어. 저자 발표 문헌. 응용 근거  
원문: <https://history.siggraph.org/wp-content/uploads/2022/12/2004-Talks-Scheuermann_Practical-Real-Time-Hair-Rendering-and-Shading.pdf>

**[T5 | Lit Sphere · GI 2001](https://graphicsinterface.org/proceedings/gi2001/gi2001-17/)** · Sloan·Martin·Gooch·Gooch · 문헌  
정면 구에 담은 명암을 다른 표면에 적용하는 회화적 모델. 학회 원문. MatCap의 원리 비교용  
원문: <https://graphicsinterface.org/proceedings/gi2001/gi2001-17/>

**[T6 | Face SDF와 제작 도구](https://studioraming.github.io/mingtoon-docs/en/guides/face-sdf)** · Studio Raming / MingToon · 명세  
광원 방향에 따른 피복 순서와 맵 제작 방식. 문서 참고. 플러그인 구매·설치 안 함  
원문: <https://studioraming.github.io/mingtoon-docs/en/guides/face-sdf>

**[T7 | HLSL fwidth](https://learn.microsoft.com/en-us/windows/win32/direct3dhlsl/dx-graphics-hlsl-fwidth)** · Microsoft Learn · 명세  
픽셀 단계에서 화면상 변화 폭의 근사값 구하기. API 문서  
원문: <https://learn.microsoft.com/en-us/windows/win32/direct3dhlsl/dx-graphics-hlsl-fwidth>

**[T8 | CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/#color-conversion-code)** · W3C · 명세  
표준 sRGB의 선형화 변환 참조, 수치 실험의 기반. 표준 문헌. 게임 LUT와 별개  
원문: <https://www.w3.org/TR/css-color-4/#color-conversion-code>



---

## 35. Blender·Unreal 제작 문서

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[B1 | Shader to RGB](https://docs.blender.org/manual/en/4.5/render/shader_nodes/converter/shader_to_rgb.html)** · Blender Foundation · 명세  
EEVEE 전용. BRDF 결과 색을 재매핑할 때의 한계. Blender 4.5 문서  
원문: <https://docs.blender.org/manual/en/4.5/render/shader_nodes/converter/shader_to_rgb.html>

**[B2 | 색 관리](https://docs.blender.org/manual/en/4.5/render/color_management.html)** · Blender Foundation · 명세  
Non-Color, Standard·AgX 보기 변환을 구분. Blender 4.5 문서  
원문: <https://docs.blender.org/manual/en/4.5/render/color_management.html>

**[B3 | Normal Edit](https://docs.blender.org/manual/en/4.5/modeling/modifiers/normals/normal_edit.html)** · Blender Foundation · 명세  
방사형·방향형 맞춤 노멀, 혼합·정점 그룹 제어. Blender 4.5 문서  
원문: <https://docs.blender.org/manual/en/4.5/modeling/modifiers/normals/normal_edit.html>

**[B4 | Emission](https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/emission.html)** · Blender Foundation · 명세  
플랫 검수에서 표면색을 조명과 분리. Blender 4.5 문서  
원문: <https://docs.blender.org/manual/en/4.5/render/shader_nodes/shader/emission.html>

**[B5 | UE Shading Models](https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine)** · Epic Games · 명세  
Unlit와 일반 라이팅 머티리얼의 영향 범위 차이. 엔진 문서. 프로젝트 빌드와 구분  
원문: <https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine>

**[B6 | UE Post Process Materials](https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-materials-in-unreal-engine)** · Epic Games · 명세  
CustomDepth·Stencil과 외곽선 타이밍. 엔진 문서. 렌더 경로·플랫폼 지원 확인 필요  
원문: <https://dev.epicgames.com/documentation/en-us/unreal-engine/post-process-materials-in-unreal-engine>

**[B7 | UE Texture Masks](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-texture-masks-in-unreal-engine)** · Epic Games · 명세  
패킹과 sRGB 해제, 텍스처 샘플러 일치. 엔진 문서  
원문: <https://dev.epicgames.com/documentation/en-us/unreal-engine/using-texture-masks-in-unreal-engine>

**[B8 | UE Auto Exposure](https://dev.epicgames.com/documentation/en-us/unreal-engine/auto-exposure-in-unreal-engine)** · Epic Games · 명세  
노출 고정, 자동 노출과 비교 시 통제 항목. 엔진 문서  
원문: <https://dev.epicgames.com/documentation/en-us/unreal-engine/auto-exposure-in-unreal-engine>



---

## 36. 플러그인·도구와 추가 발표

제목을 누르면 원문이 열린다. 확인일 2026.12.17 KST. 파일 확보 여부는 항목별로 구분했다.

**[A1 | VRM Add-on for Blender](https://github.com/saturday06/VRM-Addon-for-Blender)** · saturday06 · 도구  
VRM 가져오기·내보내기, MToon과 표현 확인용. MIT 또는 GPL v3. 설치 전 해당 버전 개별 확인  
원문: <https://github.com/saturday06/VRM-Addon-for-Blender>

**[A2 | MMD Tools](https://github.com/MMD-Blender/blender_mmd_tools)** · MMD-Blender · 도구  
허가받은 PMX·PMD 모델의 뼈·모프·물리 정보 관찰. GPL v3. 모델 사용권과 별개  
원문: <https://github.com/MMD-Blender/blender_mmd_tools>

**[A3 | Unity Toon Shader](https://github.com/Unity-Technologies/com.unity.toonshader)** · Unity Technologies · 도구  
공식 툰 셰이더의 기능·파이프라인 대조. Unity Companion License. 샘플 캐릭터는 별도 조건  
원문: <https://github.com/Unity-Technologies/com.unity.toonshader>

**[A4 | URP Toon Lit 예제](https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample)** · ColinLeung-NiloCat · 도구  
메인 조명과 외곽선의 최소 구조 학습. MIT. 프로젝트와 URP 버전 호환은 별도 확인  
원문: <https://github.com/ColinLeung-NiloCat/UnityURPToonLitShaderExample>

**[A5 | lilToon](https://github.com/lilxyzw/lilToon)** · lilxyzw · 도구  
Unity에서 림·마스크·재질 그룹을 바꿔보는 비교용. MIT. 대상 버전은 개별 확인. 설치하지 않음  
원문: <https://github.com/lilxyzw/lilToon>

**[A6 | VRoid_B 샘플](https://hub.vroid.com/en/characters/7939147878897061040/models/2292219474373673889)** · pixiv / VRoid Hub · 도구  
표준 VRM으로 타깃 리그를 교차 확인하는 후보. D8의 조건 및 개별 모델 페이지 확인. 미동봉  
원문: <https://hub.vroid.com/en/characters/7939147878897061040/models/2292219474373673889>

**[A7 | Goo Engine 기반 자료 안내](https://github.com/ijbolnation/endfieldtools/)** · ijbolnation / endfieldtools · 경로  
README의 호환 버전과 프로젝트 범위만 대조. 본편 자료 다운로드나 클라이언트 변경 없이 제외  
원문: <https://github.com/ijbolnation/endfieldtools/>

**[T9 | Hi-Fi RUSH 얼굴 맵 · GDC 2024](https://media.gdcvault.com/gdc2024/Slides/GDC%2Bslide%2Bpresentations/Tanaka_Kosuke_3D_Toon_Rendering.pdf#page=124)** · Kosuke Tanaka·Takashi Komada / Tango · 발표  
124~127장 부근. 각도별 36개 광원 베이크, 수작업 보정, 보간·통합, 좌우 반전. 다른 게임의 공개 선례. 네 작품의 내부 구현과 동일시하지 않음  
원문: <https://media.gdcvault.com/gdc2024/Slides/GDC%2Bslide%2Bpresentations/Tanaka_Kosuke_3D_Toon_Rendering.pdf#page=124>

