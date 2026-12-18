> 공개용 텍스트판. 원 보고서의 참조 이미지 및 별도 권리 확인이 필요한 자료는 포함하지 않습니다. 자체 Eevee 시험 파일은 [Blender](Blender/)에서 열 수 있습니다.



---

## 01. 그림의 비율을 움직이는 입체로 옮길 때

명조·엔드필드 스타일 연구의 제작편. 원화의 실루엣, 공개 리그의 실제 변형, 머리와 의상의 단면, Eevee의 그림자를 서로 다른 근거로 검증했다.

*무광 기준, 색띠, 국부 그림자 보호를 같은 화면에서 비교한 자체 시험편 07. 캐릭터에 적용한 화면이 아니다.*

### 요약

제작 순서를 바꿔야 했다. **몸과 원화 자세의 오차를 먼저 분리하고, 표정이 닫히는 구조를 만든 뒤, 마지막에 조명을 켠다.** 실제 리그에서 팔 길이가 거의 같은데 자세만으로 손끝이 약 38mm 오르내렸다. 눈의 중심만 안에 넣은 모형은 55°에서 닫아도 흰색이 남았다. 조명의 방향을 바꾸면 같은 표식이 다시 가려졌다.

공개 모델의 점 개수나 재질 구성을 복제하지 않고, 어떤 관계를 지켜야 하는지 시험했다. 세 방향 설계가 일치하는지, 가린 면이 실제로 감춰지는지, 가중치가 피부와 소매를 함께 움직이는지, 기본색과 조명이 구분되는지를 각각 재현한다.

> **이 자료의 범위**  
> 2026년 12월 17일 확인. 인게임 모델이나 개발사 내부 문서를 보유했다는 뜻이 아니다. 실험은 모두 분리해 수행했다. 본 캐릭터의 최종 체형·모델·리그·셰이더 승인이 아니다.



---

## 02. 먼저 열어 볼 여섯 곳

참고할 대상을 작업별로 골랐다. 출처 기호를 누르면 해당 원문으로 간다. 공개 사이트에서 열리는 파일이라도 가져다 쓸 수 있다는 뜻은 아니다.

| 목적 | 출처와 실제 확인 범위 | 추천하는 읽는 법 |
| --- | --- | --- |
| 각도별 얼굴 | Arc System Works의 모델링 해설. [P1](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p35)[P2](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p38)[P3](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p46)[P4](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p54) | 정면에 없던 선이 ¾에서 어디에 생기는지, 눈꼬리와 입꼬리의 깊이를 대조한다. |
| 몸과 표정 | Blender Studio의 Rain v4. 실파일·변형 뼈·기본 메시를 열었다. [R1](https://studio.blender.org/characters/rain/v4/) | 모델을 고치는 순서보다 어떤 점들이 한꺼번에 움직여야 하는지 본다. |
| 제작 단계 | 亥と卯의 원화·러프·상세·스키닝 자료. [P5](https://area.autodesk.jp/column/tutorial/celllook-character-modeling/04-texture-rigging-skin-weight/)[P6](https://area.autodesk.jp/download/celllook-character-modeling/) | 헤어 뿌리 틈이 생겼을 때 채색보다 앞서 수정을 되돌린 예를 본다. |
| 명조 구조 | 공개 장리 PMX의 눈·입·표정 통계. [W3](https://www.bilibili.com/blackboard/activity-4CEFBOuMiR.html) 별도 공개 음림 자료. [W6](https://www.aplaybox.com/details/model/C27adfI9hnjA) | MMD 배포형과 인게임판을 분리한다. 화면이 아니라 움직이는 경계의 대응을 비교한다. |
| 머리 단면 | pixiv의 VRM과 VirtualCast의 Seed-san. [R5](https://github.com/pixiv/ChatVRM/blob/b542aa00e19dccf9fc48ba340cf7eee011d2329a/public/AvatarSample_B.vrm)[R6](https://vroid.pixiv.help/hc/en-us/articles/4402394424089-VRoidPreset-A-Z)[R7](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san) | 같은 머리카락이라도 양면 얇은 면과 속이 있는 외피를 다르게 처리한다. |
| 엔드필드 재현 | Shuyuan Ji의 노드 사례, 독립 URP 제작자 두 명의 외곽선 패스. [E3](https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html)[C6](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/Outline%20shader.shader#L40-L79)[C7](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/blob/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders/Library/EndfieldOutlinePass.hlsl#L7-L55) | 효과 이름이 같아도 어떤 UV 및 노멀을 읽는지부터 따진다. |

### 자료의 근거를 읽는 순서

**개발진 진술**은 공개한 범위에 한한다. **파일 판독**은 특정 버전의 메시·텍스처·코드를 직접 본 결과다. **시험편**은 같은 현상을 독립적인 최소 구조로 재현했다. **제안**은 본편 적용 전의 작업 기준이다. **접근 보류**는 배포 호스트·목록만 확인했을 수 있다.

파일에는 제작사·제작자 모델, 원화·게임 텍스처, 재현 셰이더 소스를 묶지 않았다. 공개된 출처 목록과 직접 만든 시험편, 공개 리그에서 만든 실측표를 담았다. 배포 조건은 장면·애드온·텍스처마다 확인한다.

> **읽는 경로**  
> 체형부터 검토한다면 3쪽으로, 얼굴과 표정은 10쪽으로, 머리와 옷은 17쪽으로, 그림자와 조명은 21쪽으로 간다. 기본편에서는 네 게임의 표정·색·연출 차이를 다룬다.



---

## 03. 보이는 길이와 실제 뼈 길이는 다르다

한 장에서 보인 팔꿈치나 허리 폭은 먼저 화면 위 좌표로 취급한다. 고개·몸통·팔의 방향과 원근을 정하지 않은 상태에서는 뼈 길이가 아니다.

| 표식 | 사선 원화 [A1](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Angela.png) | 분리판 [A2](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Groups.jpg) | 실무 해석 |
| --- | --- | --- | --- |
| 머리 기준 H | 405px, y30→435 | 162px, y24→186 | 헤어 상단→턱. 두상의 맨 윗면과 구별 |
| 어깨 근처 | 1.25–1.31H | 1.27H | 의상 외곽이지 견봉 자체가 아니다. |
| 옆머리·뒤쪽 끝 | 1.83–2.02H / 약 3.08H | 뒤쪽 약 3.25H | 뒤 끝 일부는 원화에서 가림. 평균내지 않는다. |
| 소매 끝 근처 | 2.73–2.87H | 2.88–2.96H | 손목 관절과 소매 단은 일치하지 않는다. |
| 손끝 | 3.30H | 3.30H | 팔을 모은 포즈의 가시 끝점 |
| 치마 단 | 3.48H | 3.56H | 가운 끝이나 골반 기준이 아니다. |

### 몸과 옷을 분리하는 방법

분리판 상단의 폭 480px 칸에서 팔을 뺀 겉옷은 1.70H 높이에서 0.77H, 2.07H에서 0.60H, 2.51H에서 0.94H, 3.09H에서 1.33H, 3.56H에서 1.61H로 보인다. 치마 폭은 마지막 높이 부근에서 약 0.75H다. 이 수치에 몸통을 맞추면 가운의 벌어진 앞섶까지 신체 너비로 만들어 버린다.

작화의 서로 다른 팔 레이어에서 어깨→팔꿈치→손목→손끝을 대략 연결하면 화면 오른팔은 2.08H, 왼팔은 1.86H다. 전신 사선에서는 각각 약 2.05H와 1.93H다. 차이를 좌우 길이로 고정하지 않고 옆면으로 숨은 깊이를 검증한다. [A2](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Groups.jpg)[A3](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Parts.jpg)[A6](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Poses.png)

### 판정 예시 · 착장 초안 S01

정면 헤어 상단 y13, 턱 y167. 어깨 1.25H, 옆머리 1.95H는 가깝지만 치마 단 3.83H는 두 원화보다 낮다. 손끝 3.56H는 팔을 펼친 자세의 영향도 있으므로 자세 대조 전에는 줄이지 않는다.

> **확정하지 않는 범위**  
> 등판·뒷목·하체·신발과 정면의 관절 중심은 재구성 가설이다. 현재 사진의 각도에만 맞춰 몸통을 비틀거나 특정 등신 표준에 맞추지 않는다.



---

## 04. 뼈의 표면점과 움직이는 축을 나눈다

정면·정측면·후면을 같은 지면과 배율, 하나의 중립 A 자세에 놓는다. 머리카락·옷을 걷어 낸 불투명한 몸 기준판을 사용한다.

| 기준 | 표면에서 잡을 것 | 미리 정하지 않을 것 |
| --- | --- | --- |
| 쇄골·어깨 [H1](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-1-the-pectoral-girdle)[H5](https://www.proko.com/course-lesson/landmarks-of-the-human-body) | 목패임 양옆의 쇄골 시작과 바깥 끝, 견봉을 분리한다. 뒤에서 견갑골의 방향을 본다. | 견봉 위 코트 끝을 팔 회전점으로 삼지 않는다. 흉곽 축을 그대로 두어도 쇄골이 움직일 수 있다. |
| 흉곽과 허리 | 앞 늑골궁·옆 갈비 아래점·등의 볼륨을 나눠 그린다. 측면에서는 팔을 감춘 몸선도 낸다. | 가장 가는 부분이 항상 해부학 기준이라는 전제. 흉곽 전체를 한 바퀴 같은 높이로 잘라 버리기. |
| 골반과 고관절 [H3](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-3-the-pelvic-girdle-and-pelvis) | 양쪽 골반 앞점(ASIS), 뒤점(PSIS), 허벅지 위쪽 회전 중심을 다르게 표시한다. | 치마 허리선을 골반으로 읽거나, 앞점의 후면 투영을 실제 뒤점으로 부르기. |
| 팔꿈치·손목 [H2](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-2-bones-of-the-upper-limb) | 팔꿈치 뒤 돌기와 굽힘축을 분리한다. 손바닥과 엄지 방향이 세 투영에서 이어지게 한다. | 앞에 모인 손을 중립의 손 위치에 강제로 맞추기. 커프스를 손목으로 대체하기. |
| 무릎·발목 [H4](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-4-bones-of-the-lower-limb) | 무릎뼈와 뒤로 접히는 축, 안팎 복사뼈, 뒤꿈치·발볼 접지점을 각각 기록한다. | 다리를 일직선으로 만들면 중심이 잡힌다는 가정. 신발 굽을 나중에 바꿔도 원래 자세가 유지된다는 가정. |

### 두 투영을 한 세트로 다루는 최소 계산

앞판에서 좌우 거리 x, 측면에서 깊이 d, 공통 높이 h를 읽는다. 두 점 사이의 길이는 √(Δx² + Δd² + Δh²)다. 실제 몸의 관절점이나 그에 대응하는 회전축끼리 연결할 때만 쓴다. 서로 다른 방향에서 드러나는 외곽의 최댓값끼리는 같은 공간의 점이라고 볼 수 없다.

> **다음 단계로 넘어가는 조건**  
> 중립 자세의 세 뷰가 맞고, 같은 팔 길이로 원화 자세가 가능하고, 체형이 의도한 실루엣을 유지할 때만 의상 두께를 검토한다. 숫자가 맞아도 과도한 허리 꺾임이나 어깨 돌출이 있으면 보류한다.



---

## 05. 같은 팔인데 손끝이 38mm 올라갔다

Blender 5.3.1에서 공개 리그의 팔 길이는 그대로 두고 자세만 바꿨다. 손을 앞으로 모은 원화와 양팔을 벌린 제작 시트에서 손끝 높이를 그대로 맞출 수 없는 이유다.

*실제 변형 뼈에서 읽은 좌우 관절의 정면 정투영. 회색은 A 자세, 주황은 쇄골 구간이다. 단순화한 선은 살·손가락 면이나 충돌을 나타내지 않는다. [R1](https://studio.blender.org/characters/rain/v4/)*

| 자세 | 3차원 합 | 정면 합 | 어깨 높이 | 중지 끝 높이 |
| --- | --- | --- | --- | --- |
| T 자세 | 589.54 | 589.51 | 1,250.82 | 1,224.96 |
| A 자세 | 589.53 | 584.20 | 1,250.82 | 698.29 |
| 손 앞으로 | 589.48 | 544.15 | 1,250.82 | 736.52 |
| 쇄골 15° 들기 | 589.53 | 583.69 | 1,274.03 | 722.44 |

단위 mm. 리그의 왼팔 기준. 위팔 시작점→팔꿈치→손목→중지 끝의 세 구간 직선거리 합을 사용했다. 3차원 합의 범위는 0.051mm이고, 모으기에서는 손이 앞으로 와 정면 합이 40.05mm 줄었다. A 자세에서 쇄골만 15° 회전시킨 별도 조건은 어깨가 23.21mm 상승했다. [H1](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-1-the-pectoral-girdle)[H5](https://www.proko.com/course-lesson/landmarks-of-the-human-body)

### 이 결과로 내릴 수 있는 판단

원화 속 손끝이 높다고 팔을 자르지 않는다. 먼저 같은 팔로 손을 모으고, 쇄골·팔꿈치·손목이 소매 안에서 어디에 닿는지 본다. 이 리그의 38mm를 다른 캐릭터에 더하거나 빼지 않는다. 양손 중심을 모은 실험이지 손가락을 깍지 끼운 완성 자세는 아니다.

Rain Rig (CC) Blender Foundation | studio.blender.org · CC BY. 변형 뼈만 불러와 FK 설정 후 양팔의 방향을 바꿔 새로 측정했다. 손가락 끝에는 원래 굴곡이 남는다. joint/read_joints.py 및 joint_motion.json. [R1](https://studio.blender.org/characters/rain/v4/)



---

## 06. 세 방향이 맞아도 먼저 고쳐야 할 선

중립 A 자세의 2D 설계안 S03을 원본 해상도에서 검사했다. 관절을 표시한 파란 점의 중심과 실제 그린 윤곽은 별개로 측정했다.

| 지점 | 공통 y | 앞·뒤 반폭 | 옆면 축차 | 판정 |
| --- | --- | --- | --- | --- |
| 어깨 | 852 | 159 | +5 | 회전점. 견봉과 별개 |
| 팔꿈치 | 1,173 | 272 | +20 | 약간 뒤 |
| 골반 앞점 | 1,264 | 119 | −92 | 앞쪽 표면 기준 |
| 고관절 | 1,360 | 94 | +8 | 골반 안쪽 |
| 손목 | 1,470 | 382 | −8 | 약간 앞 |
| 무릎 | 2,022 | 76 | −11 | 축보다 약간 앞 |
| 발목 | 2,748 | 73 | +9 | 측면 발 지지 구간 안 |

단위 px. 3,380×3,180에서 앞·뒤 중심 x=886, 2,750. 측면 x=1,786을 기준으로 앞은 음수다. 세 뷰의 관절 높이와 앞뒤 반폭은 맞는다. 다만 관절이 일렬에 가깝다는 사실만으로 무게중심·가동성까지 검증되지는 않는다.

### 갈비뼈·두상·골반의 표기

① 정수리선은 y328, 맨머리 상단은 y365다. 이 37px를 머리카락 여유로 남길 거라면 두 선에 이름을 달리해야 한다. ② y1000의 옆 갈비 기준점과 그보다 낮은 늑골궁 윤곽을 구분한다. ③ 후면에 보이는 골반 앞점은 투영한 지표다. 뒤쪽 뼈를 직접 그린 표식으로 쓰지 않는다. [H1](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-1-the-pectoral-girdle)[H3](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-3-the-pelvic-girdle-and-pelvis)

### 앞으로 모인 양손에 길이가 충분한가

초안의 작화 단위 H=400px. 정면의 가로 거리, 측면의 깊이, 공통 높이를 조합하면 팔 세 구간은 0.852 + 0.795 + 0.479 = 2.126H다. 가슴 중심축 앞 0.45H, 높이 3.30H에 손끝을 놓으면 어깨에서 직선거리는 2.081H. 남는 길이는 약 0.044H뿐이다. [A1](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Angela.png)[A2](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Groups.jpg)

> **보류 · 치수는 가설이며 원화의 신체 측정치가 아니다**  
> 정면 중심에서 앞쪽 약 0.62H는 팔을 직선으로 다 펴는 한계다. 실제 원화의 시점·자세와는 다르다. 몸과 소매를 뚫지 않고 양팔을 모을 수 있는지 별도로 확인한 뒤 착장으로 넘어간다.



---

## 07. 허리 폭만 늘렸을 때와 깊이까지 바꿨을 때

S02·S04 정면, 후면, 측면의 같은 높이에서 외곽을 측정했다. 가운데는 초기 깊이를 유지하고 새 너비만 넣은 비교용 가설이다. 앞은 위쪽이다.

*같은 배율의 타원 근사, 단위 px. 점선은 초기안, 점은 앞뒤 중심이다. 위쪽 골반은 비교용 수평선이며 실제 장골능으로 확정하지 않았다. 옷과 머리카락은 너비에 포함하지 않았다.*

허리의 좌우 폭은 210→238px, 앞뒤 깊이는 176→190px로 달라졌다. 타원 면적은 초기 대비 폭만 바꾸면 13%, 깊이까지 바꾸면 22% 커진다. 앞·뒤 판의 너비는 세 줄 모두 일치했다. 골반 앞점의 높이 2.34H에서는 298×235 → 308×230px다.

정렬 기준은 정면 x886, 측면 x1786, 후면 x2750과 공통 y328 + 400h다. 채널 R<233의 내부 영역에서 4px 미만 선을 제거하고 몸 중심점을 포함한 구간을 읽었다. S07 곡선 중심의 허리는 234×186px로 이 외곽 측정보다 각 4px 작다. S07은 앞이 아래이므로 방향도 구별한다. 타원은 실제 가슴·등·골반의 비대칭 단면을 대체하지 않는다.

> **몸통이 나아진 것과 위팔에 여유가 생긴 것은 별개다**  
> 겹침이 의심되는 1.68H 단면은 295×250 → 295×249px로 거의 같다. 허리 개선만으로 팔을 앞으로 모을 때의 간섭까지 해결됐다고 판단할 수 없다. [H3](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-3-the-pelvic-girdle-and-pelvis)[H5](https://www.proko.com/course-lesson/landmarks-of-the-human-body)



---

## 08. 손이 닿는 자세도 위팔에서 겹칠 수 있다

다음 판 S04·S05에서 두피선·갈비 측점·후면 골반 투영을 분리했다. 그런데 S06에서 팔 길이만 맞추면 겨드랑이 아래에 다른 문제가 남았다.

*앞을 위로 본 높이 1.675H 단면. 몸은 정면과 측면의 외곽을 맞춘 타원이다. 원은 위팔의 단순화한 반경 0.11H와 옷 여유를 포함한 0.125H다. 실제 몸을 잘라 본 단면이 아니다.*

| 고정할 것 | 바꿔 볼 것 | 정량 확인 |
| --- | --- | --- |
| 좌우 위팔·아래팔·손 길이와 원화 양손 끝의 x, y | 몸통 회전각·화면상 중심과 양 어깨 위치, 팔꿈치의 방향 | 두 어깨 앞 이동 약 0.085H. 팔 관절 투영 변화는 S06 대비 한 축 최대 6.82px. |
| 머리 높이 405px의 원화 좌표계와 의상 기준의 분리 | 겉으로 보이지 않는 손목과 손끝의 깊이 | 대안의 손목 굽힘 15.4°와 19.0°. 손 중심선 사이 최소 거리 0.106H, 약 42.9px. |

대안은 화면상 몸통 중심을 오른쪽 19.55px·아래 3.80px 옮기고 좌우 방향을 32.08°로 가정했다. 가상 쇄골 안쪽은 (±0.08, 1.28, 0.13)H. 이 안의 앞중심 투영선은 원화 넥타이보다 오른쪽으로 약 30–45px 벗어난다. 타이는 피부 위의 축이 아니나 차이가 커 형상 기준에서는 보류했다. 몸 기준을 고정한 다른 가정에서는 팔꿈치를 43.6px나 움직여야 했다.

> **보류 · 3D 제작 통과가 아니라 조건을 만족하는 하나의 해**  
> 1.565–1.65H는 어깨와 위팔이 연결되는 구간으로 일부 겹침을 허용했다. 전완·소매·손가락·어깨의 볼륨과 실제 가동 간섭은 검사하지 않았다. 이 해만으로 옷을 입히거나 팔 길이를 변경하지 않는다.

재현: joint/test_reach2.py. S04의 폭·앞쪽 깊이·뒤쪽 깊이 7점을 보간했다. 선분 중심과 타원의 간격을 보수적으로 추정한 기하 실험으로, 정확한 피하 조직의 충돌 계산은 아니다.



---

## 09. 옆에서 얇게 보이면 겨드랑이가 풀릴까

위팔의 정면 폭과 관절 위치를 유지한 채 앞뒤 두께만 바꿨다. 옆모습은 분명 달라져도 몸통과 가까워지는 방향에 따라 실제로 남는 간격은 거의 같을 수 있다.

*S08 설계의 단면을 다시 그렸다. 위가 몸 앞쪽이다. 적갈색 점선은 기존안, 청록색은 옆면만 줄인 안이다. H=400 설계 단위. 세 위치 모두 정면 폭을 유지했다.*

1.68H 단면을 타원으로 가정한다. 좌우의 반폭 a=42.5, 앞뒤 반깊이 b=62→55.5다. 정면 좌우 방향에서 접촉 방향까지의 각을 θ로 놓으면 그 방향으로 가장 멀리 나온 점까지의 투영 거리는 √((a cos θ)² + (b sin θ)²)다.

| 방향 | 0° | 15° | 30° | 45° | 60° | 75° | 90° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 기존안 | 42.5 | 44.1 | 48.1 | 53.2 | 57.7 | 60.9 | 62.0 |
| 수정안 | 42.5 | 43.5 | 46.1 | 49.4 | 52.6 | 54.7 | 55.5 |
| 확보분 | 0.0 | 0.6 | 2.0 | 3.7 | 5.2 | 6.2 | 6.5 |

> **외형은 개선, 접촉은 보류**  
> 위팔의 직선적인 인상은 줄었다. 그러나 깊이를 13만큼 줄여도 한쪽 여유는 최대 6.5이고, 30°에서는 2.0이다. 어깨를 앞으로 내밀 때 흉곽과 동시에 돌아가는 단면까지 봐야 한다. 표의 값은 팔 단면의 투영 변화이지, 실제 표면 사이 거리나 맞춤 오차의 실측값이 아니다.



---

## 10. 움직이지 않는 기준부터 정한다

사선 그림의 홍채에서 실제로 보이는 금색 영역을 사용한다. 시선이 바뀌면 중심도 움직이므로 고개 각도, 시선, 표정이 같은 판에서만 오차를 비교한다.

사용자가 직접 보낸 사선 703×765 그림에서 왼쪽 중심 L=(269.856,447.721), 오른쪽 중심 R=(495.632,404.611)px. 거리 D=229.855px, 선의 기울기 −10.81°는 화면 회전각이지 고개의 좌우 회전각이 아니다. 중점을 원점, (R−L)/D를 가로축, 그 축을 화면 아래쪽으로 90° 돌린 축을 세로축으로 둔다.

| 높이 / D | 왼쪽 x / D | 오른쪽 x / D | 너비 / D | 수정 때 특히 볼 곳 |
| --- | --- | --- | --- | --- |
| 0.40 | −0.649 | +0.782 | 1.431 | 오른쪽 옆머리와 근접 |
| 0.50 | −0.606 | +0.750 | 1.356 | 볼의 가장자리가 흐르는 길 |
| 0.60 | −0.537 | +0.704 | 1.241 | 입선과 피부 경계를 분리 |
| 0.70 | −0.441 | +0.592 | 1.033 | 하악 범위로 전환 |
| 0.80 | −0.300 | +0.440 | 0.740 | 좌우가 다르게 좁아짐 |
| 0.90 | −0.166 | +0.257 | 0.423 | 턱 끝과 목을 혼동하지 않기 |

### 재현 절차와 한계

각 눈의 검색창에서 R−B>70, G−B>37, R>120, G>92를 만족한 픽셀의 중심을 잡았다. 볼 안쪽에서 바깥으로 이동해 세 채널 평균이 178 미만인 첫 윤곽을 찾았다. 그림별 색이 다르므로 렌더에는 같은 문턱값을 적용하지 않고 메시 경계나 ID 마스크를 쓴다.

수동 근삿점은 앞머리 M의 골 (−0.252,−0.806), 코 표시 (−0.170,+0.365), 입 중앙 (−0.040,+0.612), 턱 (−0.016,+0.993)이다. 작화 분리판과 겹치는 구간의 좌우 평균 절대차는 0.017D와 0.005D다. [A2](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Groups.jpg)

> **합격선은 임시 내부 기준**  
> 평행이동·화면 회전·등방 확대만 허용한다. 좌우 각각 평균 절대차 0.03D 이하, 최댓값 0.06D 이하를 목표로 하되 볼→턱의 굽음이 틀리면 수치와 관계없이 기각한다. 가려진 뺨, 정면·측면 깊이까지 원화에서 읽어 낸 값은 아니다.



---

## 11. 정면과 측면이 맞는데 사선이 틀렸다

작가가 나눈 광대의 앞쪽 능선과 하악 뒤쪽의 역할을 간단한 단면 시험으로 분리했다. 두 방향에서 맞춘 두께만으로 사선 모양까지 정해지지 않는다. [P1](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p35)[P4](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p54)

*위 정면과 정측면, 아래 34° 사선. 각 화면의 좌 A와 우 B는 같은 높이에서 같은 폭·깊이를 갖는다. 피부나 인물의 실루엣이 아닌 단면만을 비교하는 도형이다.*

11개 높이에 걸쳐 만든 308점·280사각면의 열린 시험편이다. 각 높이의 좌우·전후 최댓값은 보존하고 그 사이의 곡률만 바꿨다. 높이 32mm에서 사선 폭은 105.644mm에서 96.552mm로 **8.61%** 줄었다. 이 비율은 캐릭터를 그만큼 깎으라는 지시가 아니다.

### 실제 검수에서는

정면에서 뺨의 앞쪽 능선을 고정하고, 측면에서 턱을 뒤로 접는 지점과 목이 시작하는 선을 구분한다. 34°·46°·55°·65°를 양방향으로 돌려 볼의 가장자리에서 턱으로 꺾이는 지점이 튀지 않는지 본다. 입꼬리의 안쪽 깊이를 한 점으로 접지 않는다. [P2](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p38)

파일: lab/01_Jaw_Lab.blend. 4.3.2에서 제작·렌더, 5.3.1에서 재개방. 01_Angle_Only를 조절해 바뀐 영역을 본다.



---

## 12. 눈·입의 고리와 볼의 흐름을 따로 읽기

완성된 표정의 수보다 경계의 연속성을 먼저 봤다. Rain v4의 원본 머리 메시에서 선과 정점 연결 수를 다시 표시한 결과다. [R1](https://studio.blender.org/characters/rain/v4/)[R2](https://studio.blender.org/training/stylized-character-workflow/5e5407ec8faf011a381510d7/)

*좌측부터 정면·46°·정측면. 빨간 점은 세 갈래, 파란 점은 다섯 갈래인 내부 정점이다. Rain Rig (CC) Blender Foundation | studio.blender.org · CC BY. 외곽 분리 및 검수 색을 추가했다. [R1](https://studio.blender.org/characters/rain/v4/)*

| 메시에서 확인한 것 | 검사할 이유 |
| --- | --- |
| 정점 6,395개. 사각면 6,316개, 삼각면 2개. 내부 3·5갈래 정점은 54·64개다. | 시선이 머무는 눈꺼풀의 접힘과 입꼬리를 어디서 제어할지 찾는다. 사각형의 비율만으로 품질을 평가하지 않는다. |
| 선택한 순환 경로 중 눈 38개, 입 36개, 코·입 바깥을 감싸는 길은 54개 정점이다. | 루프마다 역할과 길이가 다르다. 같은 수로 복제하기보다 닫힐 때 어떤 점이 당겨져야 하는지 먼저 확인한다. |
| 왼쪽 볼·턱선 두 가중 그룹의 교집합 46점, 그중 턱선 그룹과 목 그룹은 별도로 23점이 겹친다. | 가중치 0.001 초과 기준. 턱 아래에서 목으로 이어지는 면은 볼륨과 주름 양쪽을 보고 독립적으로 다룬다. |

### 다른 제작 파일에서 본 반례

DeepSeek-chan의 점 8,911개와 삼각형 16,649개로 된 얼굴도 표정이 작동한다. 눈 뒤쪽에는 한 정점에 34개 선이 모인다. 삼각형으로 배포된 결과만 보고 제작 단계의 조형 방식, 편집 편의나 원래 사각면 배치를 확정할 수는 없다. [R4](https://github.com/tegnike/deepseek-chan-vrm/tree/3aceb037df7a8b8126efea89d3a75664d1af868d)

머리만 선택해 선을 새로 그린 분석도다. 원본 재질, 별도 치아·눈·헤어 파츠, 게임 엔진의 결과가 아니다.



---

## 13. 키 하나의 변화와 리그의 결과는 다르다

중립 메시에서 형상키 하나만 적용한 경우와, 실제 제어기를 움직인 경우를 분리했다. 표정이 조형한 면에서 자연스럽게 완성되는지 확인한다.

*윗눈꺼풀 제어기 Y: 0, −15, −30mm. 아래쪽은 고정. 리그가 함께 구동한 눈 감기 키는 0, 0.375, 0.75다. 마지막은 완전 눈 감기를 보증하는 지점이 아니다.*

*턱 X 회전 0°, 7°, 14°. 턱 움직임이 입 주변과 볼로 퍼진다. 치아·혀·완성 표정은 평가에서 제외했다.*

형상키만 적용하고 변위 0.1mm 초과를 센 별도 시험에서 양 눈 감기는 616점, 입 벌리기는 1,393점이었다. 눈의 경우 590개는 네 갈래, 26개는 경계점이었다. 입의 경우 네 갈래 1,377점과 3·5갈래 2·14점이 움직였다. 특이점의 존재 자체가 실패는 아니다.

Rain Rig (CC) Blender Foundation | studio.blender.org · CC BY. 외곽 분리 및 검수 색을 추가했다. [R1](https://studio.blender.org/characters/rain/v4/) 위 변형 그림은 스크립트 자동 실행을 끄고 뼈와 래티스를 평가했다. 후처리 평활·세분화는 제외했다.



---

## 14. 장리의 눈과 입은 서로 다르게 닫힌다

공식 캠페인에서 공개된 MMD판을 대상으로 파일 안의 경계와 모프를 직접 집계했다. 인게임 데이터를 꺼낸 것이 아니다. [W3](https://www.bilibili.com/blackboard/activity-4CEFBOuMiR.html)

| 대상 | 파일 판독 | 응용할 원리 |
| --- | --- | --- |
| 좌우 눈 | 한쪽당 28개 점의 피부 경계. 눈 감기 시 양쪽의 모든 경계점이 이동한다. | 윗선만 덮지 말고 아래 눈꺼풀과 양쪽 끝의 접촉도 확인한다. |
| 눈 감기 모프 | 피부 352/1,288점, 속눈썹 588/588점, 흰자 183/204점. 두 홍채 슬롯은 각각 0/290점 이동. | 홍채가 안 움직여도 앞면이 덮으면 보이지 않는다. 단순히 홍채를 줄이거나 지우는 것과 다르다. |
| 입 벌리기 모프 | 피부 쪽 32점과 입 안쪽 32점은 인덱스가 다르지만 중립·중간·끝에서 위치가 맞았다. | 머티리얼·UV가 분리돼도 이음새가 벌어지지 않아야 한다. 중간 값에서 입술과 내벽을 함께 본다. |
| 눈의 경계 | 흰자 쪽과 피부 쪽의 일부 지점이 겹친다. 눈과 입이 서로 다른 연결 관계를 쓴다. | 입의 사례를 보고 눈도 전부 용접하거나, 눈을 보고 입도 단순 겹침으로 처리해선 안 된다. |

### 실측 범위

장리 ZIP 42,227,257바이트. PMX 헤더 기준 정점 83,911개, 삼각형 115,380개, 재질 34개, 텍스처 참조 25개, 뼈 843개, 모프 118개다. 숫자는 배포판 전체의 수치다. 분석에서는 눈 감기와 입 벌리기의 정점 모프만 단독으로 더했다. 변위 0.0001 PMX 단위를 넘는 점을 움직였다고 보았다.

### 비교 대상의 권리와 공백

카를로타가 든 143,049,195바이트 ZIP은 무결성·목록·안내문까지만 확인했다. 영상용 제한 때문에 메시를 추가 판독하지 않았다. 등록형 사이트의 모델 목록과 영상 설명은 직접 파일을 열었다는 뜻이 아니다. [W4](https://www.bilibili.com/blackboard/era/KqVQ6ABJ5iHyAz2W.html)[W5](https://www.aplaybox.com/u/811099367/model)[W6](https://www.aplaybox.com/details/model/C27adfI9hnjA)[W9](https://www.youtube.com/watch?v=Y8GILGpXbNk)

> **수록하지 않은 것**  
> 원저작자 鸣潮 / 白泽의 파츠·텍스처를 추출하거나 이식하지 않았다. 배포 원문을 우선하며, 모델·이미지·변환본을 이 자료에 넣지 않았다.



---

## 15. 먼 눈이 보이는 것과 튀어나온 것은 다르다

장리 MMD판 일부 면의 앞뒤 순서를 CPU로 비교했다. 55°에서 먼 홍채가 상당히 보여도 피부의 바깥 경계를 넘지 않을 수 있었다.

*한쪽 홍채가 앞에서 보이는 픽셀 수. 계단형 가시성 비교다. 정면의 물리적 표면적을 구한 것이 아니다. [W3](https://www.bilibili.com/blackboard/activity-4CEFBOuMiR.html)*

| 각도 | 홍채 | 흰자 | 두 면의 외부 픽셀 | 해석 |
| --- | --- | --- | --- | --- |
| 46° | 18,316 | 8,357 | 0 / 0 | 홍채는 정면의 55.5%가 보인다. |
| 55° | 13,640 | 5,159 | 0 / 0 | 합 18,799→6,362→0으로 닫힌다. |
| 60° | 10,748 | 3,356 | 0 / 12 | 외곽 가까이. 표본화 오차도 확인. |
| 65° | 7,221 | 365 | 296 / 159 | 일부가 바깥으로 잡힌다. 모방 목표가 아니다. |

### 어떤 조건에서 나온 값인가

정투영 3,200×768에 PMX 단위당 1,280px를 두었다. 피부·코·눈썹·속눈썹·흰자·홍채 일부만 대상으로 깊이 순서를 비교했다. 다른 앞머리, 알파 잘림, 시점 보정, 물리, 실제 게임 재질은 없다. 두께가 없는 머티리얼 면까지 세므로 완성 화면의 가시량과 같지 않다.

목표 캐릭터의 46°나 55°에서 홍채를 강제로 없애지 않는다. 같은 원화가 있는 각도는 원화에 맞춘다. 다른 각도에서는 피부 바깥으로 떠 나오는 면, 속눈썹 분리, 눈 감기에서 흰자 잔존을 우선 검사한다. [A4](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Expressions.png)[A5](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Blink.png)[P3](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p46)

> **판정 · 원작 정답값으로 쓰지 않는다**  
> 측면에서 41.4%가 보여야 한다는 규칙은 없다. 형상의 가시 면적과 외부로 튀어나온 면적을 구별해야 한다는 증거다.



---

## 16. 평판의 가운데만 안으로 넣으면 생기는 일

반경 46mm의 굽은 개구부에 같은 텍스처를 붙였다. 행은 서로 다른 단면, 열은 왼쪽부터 46° 열림, 55° 열림, 55° 닫힘이다.

*A 전체 돌출 · B 가운데만 넣은 평판 · C 안쪽 곡면. 이 확대판은 단면을 읽기 위한 별도 렌더다. 아래 수치는 같은 각도의 420×792 원 시험판에서 계산했다.*

| 형상 | 깊이와 결과 |
| --- | --- |
| A · 기준 실패 | 표면 위로 +1.2mm. 외곽이 돌출되고 경계가 제대로 덮이지 않는다. |
| B · 기각 | 중심 −1.3mm지만 끝은 +0.856mm. 46° 외부 136/119px. 55° 외부 0이어도 완전히 닫으면 두 렌더러 모두 흰색 87px가 남았다. |
| C · 원리 채택 | 곡률을 따라 −1.3mm 유지. 55° 가시 픽셀은 Cycles 801→398→0, Eevee 732→364→0. 시험한 다섯 방향에서 바깥 노출 없음. |

03_Aperture_Lab.blend. Blender 5.3.1. 기호는 Cycles / Eevee 순. 0°,34°,46°,55°,65° 및 닫힘을 포함한 16장. sRGB Straight RGBA 512×256, 알파 임계 0.5. 경계 1px 유예. 반투명·각막·본체 적용은 미검증이다.



---

## 17. 앞머리의 두께는 한 숫자가 아니다

화면에서 같은 폭으로 보이는 다발도 한 장으로 휜 표면일 수 있고, 안쪽과 바깥쪽이 만나는 부피일 수 있다. 세 배포 파일에서 일부 연결 성분을 골라 잘랐다.

| 파일과 표본 | 윗부분 15% | 중간 50% | 아랫부분 85% | 무엇을 보았나 |
| --- | --- | --- | --- | --- |
| pixiv [R5](https://github.com/pixiv/ChatVRM/blob/b542aa00e19dccf9fc48ba340cf7eee011d2329a/public/AvatarSample_B.vrm) 0번 파트 1번 성분 | 23.19 × 6.84 | 27.08 × 5.75 | 23.19 × 5.11 | 열린 곡면. 양면 렌더와 알파 마스크를 사용한다. |
| Seed-san [R7](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san) 주 다발 4번 성분 | 24.98 × 14.14 | 43.79 × 7.76 | 28.16 × 6.01 | 닫힌 횡단면. 경계 에지는 8개여서 물체 전체가 밀폐된 것은 아니다. |
| DeepSeek-chan [R4](https://github.com/tegnike/deepseek-chan-vrm/tree/3aceb037df7a8b8126efea89d3a75664d1af868d) | 비교용 | 깊이 약 0.06 | 비교용 | head_00069의 중간은 거의 평평한 열린 단면이다. |

단위 mm. 로컬 Y 최댓값에서 아래로 내려가며 잘라 주축 폭 × 그에 수직인 점 분포 폭을 구했다. 이 값은 벽 두께나 두피로부터의 거리가 아니다. 가닥을 따라 수직으로 자른 단면도 아니다.

### 메시·재질·가중치를 따로 읽는 이유

pixiv 표본의 위→아래 다섯 높이에서 머리뼈에 연결된 평균 가중치는 0.998 → 0.753 → 0.219 → 0 → 0이었다. 각 높이의 ±8% 구간을 함께 썼다. 머리뼈 값이 0이어도 다른 머리카락 본에 연결될 수 있다. 재질 슬롯 수로 실제 가닥 수를 셀 수 없다.

같은 파일의 16번 텍스처가 기본색과 그림자색에 연결되어 있었고 알파 범위는 0–255였다. 18번 노멀의 RGB 범위는 각각 119–122, 112–185, 241–255였다. 32번 MatCap에는 검은 이미지가 연결돼 있었다. 연결과 실제 기여는 다르다. [R5](https://github.com/pixiv/ChatVRM/blob/b542aa00e19dccf9fc48ba340cf7eee011d2329a/public/AvatarSample_B.vrm)[R6](https://vroid.pixiv.help/hc/en-us/articles/4402394424089-VRoidPreset-A-Z)

> **눈을 감을 때 움직이는 면도 다르다**  
> 같은 VRM의 눈 감기에서 0.1mm 넘게 이동한 속눈썹 정점은 150/150, 눈선 260/260, 흰자 144/290, 홍채 0/290였다. 홍채를 줄이는 대신 다른 면으로 덮는 방법을 검토할 근거다. 이 비율을 복제할 필요는 없다.



---

## 18. 머리 다발을 옆으로 돌려 보기

정면의 폭과 색이 다른 단면을 숨겼다. 같은 폭의 평판, 열린 곡면, 닫힌 겉껍질을 정면과 거의 옆에서 보고, 뿌리를 고정한 채 서로 반대 방향으로 휘었다.

*윗줄 0°와 86°, 아랫줄 반대 굽힘. 02번 자체 실험. 각 화면은 왼쪽부터 평판, 곡면, 겉껍질이다. 개별 다발의 광택이 아니라 실루엣을 비교한다.*

열린 면의 경계 에지는 각각 64개였다. 겉껍질에 끝마개 두 면을 더하자 경계 에지는 0이 됐다. 끝마개는 다각형이라 세분화 이전에 다시 다듬어야 한다. UV 면적 0인 면은 없었다. 네 본의 FK에서 뿌리는 이동하지 않았고, 끝은 24.81–25.20mm 움직였다. 가장 많이 눌린 에지 길이는 원래의 약 82%였다.

### 가려지는 곳부터 정한다

먼저 두피와 속머리의 빈 곳을 본다. 겉머리는 정수리에서 관자 뒤로 이어지는 큰 흐름과 볼을 감는 작은 흐름을 분리한다. 옆에서 보이는 뿌리와 묶음에만 돌아가는 면을 주고, 안쪽의 짧은 다발은 열린 곡면도 비교한다. 포니테일은 목을 돌릴 때 귀·칼라와 갈라지는지 확인한다.

亥と卯는 앞머리 뿌리의 두께와 좌우 굽음을 함께 손봐 두피가 비치는 문제를 다뤘다. 상세 단계에는 MAX와 눈 TGA, 웨이트 단계에는 MAX와 텍스처 8개가 있었다. 압축 목차만 확인했다. Rain은 공개된 강의 목차와 모델을 구분했다. [P5](https://area.autodesk.jp/column/tutorial/celllook-character-modeling/04-texture-rigging-skin-weight/)[P6](https://area.autodesk.jp/download/celllook-character-modeling/)[R3](https://studio.blender.org/training/stylized-character-workflow/live-hair-retopology/)

02_Hair_Lab.blend 실험은 Blender 4.3.2에서 제작 후 5.3.1에서 재개방했다. 시험을 통과한 것은 단면 비교 방식이다. 캐릭터의 머리 모양이나 제작 착수를 확정한 것이 아니다.



---

## 19. 팔꿈치를 꺾으면 소매가 팔을 뚫는다

반지름 19mm인 안쪽 원통과 26mm인 겉 소매를 같은 두 본으로 움직였다. 중립에서 7mm 여유를 둬도 굽히는 방식에 따라 안팎이 겹쳤다.

*위 80° 굽힘, 아래 120° 굽힘과 65° 비틀기. 열은 왼쪽부터 A–D. 동일 반경·길이의 서로 다른 웨이트 처리. 05_Cuff_Lab.blend의 Blender 5.3.1 렌더.*

| 조건 | 팔 / 소매의 전이 반폭 | 80° | 120° + 65° | 판정 |
| --- | --- | --- | --- | --- |
| A | 선형 혼합 ±42 / ±9mm | 68 | 276 | 소매가 관절에서 급격히 꺾인다. |
| B | 선형 혼합 모두 ±42mm | 0 | 208 | 같은 가중치로도 큰 굽힘에 실패한다. |
| C | 부피 보존 모두 ±42mm | 0 | 100 | 중앙 단면은 살아도 면이 관통한다. |
| D | 부피 보존 모두 ±80mm | 0 | 0 | 시험한 자세에서 통과. 형태는 재검토. |

숫자는 팔과 소매의 삼각형 교차 쌍 수. 침투 거리나 뚫린 구멍의 수와 다르다. 같은 위상에서만 비교했다. Blender의 부피 보존 옵션과 일반 선형 혼합을 나눠 측정했다. [B6](https://docs.blender.org/manual/en/5.0/modeling/modifiers/deform/armature.html)



---

## 20. 겹침이 없으면 끝일까

전이 폭을 넓히면 소매가 끼는 현상은 줄었다. 하지만 가장 넓은 범위에서는 팔 중심이 관절에서 눈에 띄게 벗어났다. 31개 폭과 여섯 자세의 186가지를 비교했다.

*120° 굽힘과 +65° 비틀기. 뼈 중심선과 단면 중심 사이 최대 거리(mm). 관통이 없어져도 기준선에서 멀어질 수 있다.*

| 반폭 | 팔–소매 교차 | 소매의 자기 교차 | 최단–최장 세로 에지 비 | 판정 |
| --- | --- | --- | --- | --- |
| ±42mm | 100 | 81 | 0.309–2.144 | 두 종류의 교차 |
| ±52mm | 0 | 10 | 0.298–1.926 | 자기 교차가 남는다. |
| ±54mm | 0 | 0 | 0.303–1.892 | 여섯 자세에서 처음 모두 통과 |
| ±80mm | 0 | 0 | 0.449–1.602 | 관통과 늘어짐은 별개 |
| ±102mm | 0 | 0 | 0.555–1.477 | 중심 이동 17.3mm |

각도를 바꿔 보니 ±54mm에서 비틀지 않고 120°만 굽힌 경우 세로 에지가 원래의 0.186배까지 줄었다. 따라서 충돌이 없는 최소 폭을 정답으로 쓸 수 없다. 먼저 겨드랑이와 팔꿈치의 접을 자리, 천의 여유를 설계하고, 마지막에 필요한 자세에만 형태 보정을 검토한다.

전이 반폭 ±42~102mm를 2mm 간격으로 바꿨다. 굽힘/비틀기는 0/0, 80/30, 105/65, 120/0, 120/±65도. BVHTree에서 서로 인접하지 않은 면의 겹침을 검사했다. 실제 천, 손목뼈, 재킷 패턴을 모사한 시험은 아니다.



---

## 21. 조명보다 먼저 색 공간을 확인한다

똑같은 노멀 이미지를 두 번 넣었다. 한쪽만 색으로 읽었더니 정면을 향해야 하는 띠가 옆으로 기울어 보였다. 조명과 램프를 보정해도 원인은 사라지지 않는다.

*정면광과 +45°의 Cycles 렌더. A는 단색, B는 데이터로 읽은 노멀, C는 일부러 잘못된 sRGB 노멀. 동일한 그림과 카메라로 Eevee까지 비교했다.*

| 설정 | Cycles 중앙값 | Eevee 중앙값 | 관찰 |
| --- | --- | --- | --- |
| A · 발광 | 197 | 197 | 광원 이동에도 같은 단색 기준을 제공한다. |
| B · 정면광 | 185 / 197 / 185 | 185 / 197 / 185 | 정면의 좌우 대칭이 남는다. |
| B · −45° | 193 / 169 / 106 | 194 / 169 / 107 | 방향을 바꾸면 밝은 쪽도 바뀐다. |
| C · 정면광 | 151 / 176 / 176 | 151 / 176 / 176 | 같은 입력이 한쪽으로 쏠린다. |

색 텍스처는 표시 변환에 맞게, 방향과 거리, 부위 표식은 데이터로 읽는다. 노멀의 탄젠트 축과 UV를 지정하고, 녹색 축을 뒤집기 전에 +45°와 −45°에서 응답 방향을 비교한다. 알파의 경계는 색 공간과 별도로 확인한다. [B7](https://docs.blender.org/manual/ko/5.0/render/shader_nodes/displacement/normal_map.html)[B8](https://docs.blender.org/manual/en/5.0/render/eevee/material_settings.html)

> **재현 조건**  
> UV0 · 192×64 · RGB (64,128,238), (128,128,255), (191,128,238). Standard, 태양광 세기 π, 그림자 끔. Cycles 6 / Eevee 8샘플. 각 띠의 9×9px 중앙값을 8비트 표시값으로 기록했다. 정면 세 조명과 36° 정면광을 합쳐 8장이다.



---

## 22. 게임 화면에서 어디까지 역산할 수 있나

누가 무엇을 공개했는지가 출발점이다. 게임사 인터뷰, 제작자의 재현, 특정 배포 모델, 직접 만든 시험 장면에 같은 결론을 붙일 수 없다.

| 근거 | 확인할 수 있는 내용 | 그 근거만으로는 말할 수 없는 것 |
| --- | --- | --- |
| 명조 · 개발진 [W1](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)[W2](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40) | Solon Li는 환경과 시간에 따라 캐릭터의 밝기를 다루는 곡선을 설명했다. Xin Wang은 별도로 광선 추적과 간접광을 다뤘다. | 이 발표로 MMD 파일의 얼굴 채널이나 PC·모바일의 특정 눈 반사 공식을 알 수 없다. |
| 명조 · 제작자와 사용자 [W7](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves)[W8](https://arca.live/b/wutheringwaves/100421893)[W9](https://www.youtube.com/watch?v=Y8GILGpXbNk) | HoyoToon의 독립 셰이더, 한국어 모델링 분석, 음림 MMD와 게임 화면 비교의 관찰 지점을 나눴다. | 재현한 코드가 원본은 아니다. MMD 파일이 게임에서 그대로 돌아간다고 가정하지 않는다. |
| 엔드필드 · 개발진 [E1](https://www.gcores.com/articles/192321)[E2](https://developer.apple.com/news/?id=cpt08xv8) | 개발진이 말한 화풍과 렌더러 선택은 참고한다. 공개 시점과 기기 조건이 다르다. | 인터뷰에 없는 마스크 배치나 얼굴용 거리 함수를 상용 버전의 사실로 취급할 수 없다. |
| 엔드필드 · 개인 재현 [E3](https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html) | Shuyuan Ji는 화면 의존 UE 표현과 Cycles에서 얼굴·머리를 NPR, 몸을 PBR로 나누는 실험을 구별했다. | 우리의 형태 검수까지 PBR로 바꿀 이유가 되지 않는다. 단계별 분리라는 발상만 참고한다. |

### 그림을 만드는 세 가지 방향

기하가 바뀌면 윤곽과 가림이 달라진다. 조명 노멀은 그 자리에 남는 색띠만 움직인다. 외곽선용 벡터는 확장한 껍질이 벌어지는 방향을 결정한다. 먼저 단색과 외곽선 없는 판을 빼서 무엇이 틀렸는지 판별한다. [B9](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf#page=21)

Tango의 공개 사례는 5°마다 36방향을 렌더해 얼굴 음영 기준을 수정한다. 머리와 빛의 상대각을 다루는 선례이지 여기서 다룬 게임의 내부 명세는 아니다. 각도별 연출 보정은 중립 형상의 오류를 고친 뒤 검토한다. [B10](https://media.gdcvault.com/gdc2024/Slides/GDC%2Bslide%2Bpresentations/Tanaka_Kosuke_3D_Toon_Rendering.pdf#page=124)[P7](https://cgworld.jp/special-feature/202611-lasengle.html)

### 한 장의 화면에서 결론을 내리지 않는 법

머리만 돌릴 때 코 옆의 띠가 움직이는 것과, 얼굴은 그대로인데 배경의 시간대에 따라 인물이 더 밝아지는 것은 다른 문제다. 먼저 배경과 노출을 고정하고 0°·±37° 조명을 비교한다. 다음에는 광원을 고정하고 카메라만 움직인다. 움직임이 서로 다르면 같은 조절값 하나로 맞추지 않는다.

> **부족한 근거**  
> 네 작품을 동일한 노출과 배율로 직접 실행해 비교한 결과는 아니다. 원신과 젠레스 존 제로는 기본편의 표현 비교에만 쓰고, 이 편의 검증값은 자체 파일과 공개된 자료에서만 가져왔다.



---

## 23. 얼굴의 그림자, 눈의 반사, 앞머리의 가림

Perlica에서 영감을 받았다고 밝힌 독립 제작자의 코드를 줄 단위로 읽었다. 아래 표는 URP 구현을 해석한 것이며, 엔드필드의 소스나 이 보고서의 Blender 렌더 코드가 아니다.

| 읽은 위치 | 처리 방법 | 오판을 줄이는 확인 장면 |
| --- | --- | --- |
| 얼굴 음영 [C1](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/FaceToonShader.shader#L156-L178) | 머리 기준 방향을 구하고 좌우에 맞춰 U를 반전한다. R·G 평균을 사용하는 경로와 카메라·역광·법선 보정이 함께 있다. | ① 머리는 고정하고 빛만 이동한다. ② 빛은 고정하고 머리를 돌린다. ③ 카메라만 돌린다. 코 옆 그림자가 어느 실험에서 뒤집히는지 나눈다. |
| 가장자리 [C2](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/FaceToonShader.shader#L235-L245) | 얼굴 텍스처 B를 가장자리 광량에 쓴다. 이 파일의 역할이지 모든 얼굴 맵의 표준은 아니다. | B만 0→1로 바꾼다. 정면과 사선에서 피부 전체가 변하면 채널이나 색 공간을 먼저 의심한다. |
| 눈 [C3](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/EyeToonShader.shader#L133-L146) | 시선과 노멀의 관계로 MatCap을 읽는 경로가 있다. | 각막 모사 이전에 흰자와 홍채가 제대로 닫히는지 본다. 그 뒤 카메라만 움직여 빛점의 이동을 확인한다. |
| 앞머리 [C4](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/BangsShadowSimple.shader#L42-L65) | 주광 방향에 따라 별도 그림자 위치와 알파를 움직인다. | 앞머리를 가린 판과 노출한 판을 비교한다. 얼굴 고유 음영과 같은 색이라도 주광을 뒤집어 두 원인을 분리한다. |

### 한국어 해설에서 역추적한 별도 사례

如风의 URP 재현을 소개한 한국어 번역과 영상 경로를 찾았다. Zhihu 원문은 직접 읽지 못했으므로 원저자가 특정 채널 수식을 썼다고 단정하지 않았다. 위 표의 구현 근거는 번역이 아니라 Morgana-lgtm의 공개 저장소다. [E4](https://techartnomad.tistory.com/m/725)[E5](https://zhuanlan.zhihu.com/p/2010357453523530486)[E6](https://www.bilibili.com/video/BV1gpfvBhEFX/)

### 실험을 쪼개는 순서

왼쪽에서 비출 때만 코의 반대쪽이 어색하다면 U 반전을 확인한다. 양쪽 모두 눈썹과 볼이 엉뚱하게 어두워진다면 표식 채널과 데이터 변환부터 본다. 빛이 아니라 카메라를 움직여야만 오류가 생긴다면 림·시점 보정과 눈의 반사 경로를 우선 차단한다.

> **실행 여부**  
> 표의 확인 장면은 실험 제안이다. 해당 URP 프로젝트를 빌드한 것은 아니다. 25–26쪽에서 실제로 실행한 것은 다른 재질을 사용한 Blender 테스트다.



---

## 24. 같은 선처럼 보여도 저장 위치가 다르다

비슷한 화면을 내는 코드 두 편이 서로 다른 데이터를 기대했다. 메시에 노멀이 있다는 사실만으로 두 외곽선 재질이 호환되지는 않는다.

### 헤어와 외곽선의 구분

Morgana-lgtm의 헤어 구현은 Kajiya–Kay 계열 반사와 룩업 텍스처를 조합한다. 광택을 넣기 전에 다발의 뿌리→끝 기준과 UV가 일치하는지 본다. 칠해 둔 무늬와 시점에 따라 움직이는 반사를 각각 끄고 비교해야 끊김의 원인을 찾을 수 있다. [C5](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/HairToonShader.shader#L155-L187)

| 독립 구현 | 어떤 값을 읽나 | 도입 전 검사 |
| --- | --- | --- |
| Morgana-lgtm [C6](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/Outline%20shader.shader#L40-L79) | UV1의 두 성분에서 양의 Z를 복원하고 탄젠트 좌표계를 거쳐 확장 방향을 얻는다. | 두 번째 UV가 실제로 전달되는지, 미러된 면의 탄젠트 부호가 맞는지 확인한다. |
| congyuxiaoyoudao [C7](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/blob/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders/Library/EndfieldOutlinePass.hlsl#L7-L55) | TEXCOORD7로 별도의 평활화 방향을 읽는다. | 버텍스 입력이 서로 다르므로 위 셰이더로 바로 교체하지 않는다. |
| blurfeng [C8](https://github.com/blurfeng/arknights-endfield-npr/blob/c5be997dab13b6b404d2476fcec97ec7c7872a31/README.md) | Unreal 프로젝트의 README와 에셋 이름을 확인했다. | 그래프를 실행하지 않았다. 기능이나 FPS를 검증값처럼 쓰지 않는다. |

### 파일을 구할 때는 세 층을 따로 확인한다

新杨 XIYAG의 Blender용 브리지는 ① 도구, ② 42종 재질팩, ③ 별도 PMX로 나뉜다. README와 안내서에서 요구 버전과 슬롯 연결 절차를 읽었다. 소개 영상의 1.2.1·2.0은 브리지 0.6.16과 같은 번호 체계가 아니다. [E7](https://github.com/X-I-Y-A-G/character-material-bridge-blender/blob/4b9cd2a2424a896a5feffa39b6661ab28a66aa8c/README.md)[E8](https://github.com/X-I-Y-A-G/character-material-bridge-blender/blob/4b9cd2a2424a896a5feffa39b6661ab28a66aa8c/docs/USER_GUIDE.md)[E10](https://www.bilibili.com/video/BV13nyyBXEUs/)[E11](https://www.bilibili.com/video/BV1Ra2cBVELS/)[E12](https://www.bilibili.com/video/BV1cv6mBKEeX/)

茶叶味香皂의 관리자 소개와 배포 경로는 커뮤니티 제작물이다. 개별 파일의 접근 및 이용 조건을 확인하지 못해 받거나 묶음에 넣지 않았다. 이번 검증이 엔드필드 공식 모델을 열어 본 연구라는 뜻은 아니다. [E9](https://www.aplaybox.com/u/760844862/model)[E13](https://www.bilibili.com/video/BV1fPzpBxEse/)

> **교환 파일은 조건부**  
> 변환 전에는 UV별 역할과 노멀의 공간, 재질 슬롯, 알파 임계값, 본 이름을 적는다. 변환 후 같은 조명에서 기본색·노멀·그림자·외곽선을 한 번에 하나씩 켠다. 특수 노드가 빠지면 GLB를 최종 룩으로 취급하지 않고 편집 가능한 Blender 파일을 기준으로 남긴다. 이번 연구는 GLB 전송을 검증하지 않았다.



---

## 25. 두 광원을 더하기 전에 한 등부터 맞춘다

Blender 5.3.1의 Eevee에서 직접 만든 세 재질을 동시에 렌더했다. 단색이 변하지 않아야 무엇이 빛이고 무엇이 그림자인지 구분할 수 있다.

*위는 왼쪽에서 비춘 광원 하나, 아래는 의도적으로 과하게 밝힌 두 광원이다. 왼쪽 A 단색, 가운데 B 두 단계 음영, 오른쪽 C 같은 음영에 앞판의 투영 그림자를 추가했다.*

A는 발광색만 둔다. B는 먼저 어두운 색을 놓고, 광원별로 면 노멀과 빛 방향의 내적이 0.36을 넘는 곳에만 밝은색과의 차이를 더한다. C는 그 가산량에 실제 그림자 판정을 곱한다. 컷오프 마스크와 광색을 모두 반영한다. [B1](https://developer.blender.org/docs/release_notes/5.3/eevee/)[B2](https://docs.blender.org/manual/id/5.3/render/shader_nodes/shader/light_accumulation.html)[B3](https://docs.blender.org/manual/fi/5.3/render/shader_nodes/input/light_evaluation.html)[B4](https://docs.blender.org/manual/en/5.3/render/shader_nodes/input/light_info.html)[B5](https://docs.blender.org/manual/sl/5.3/render/shader_nodes/input/shadow_raycast.html)

Light Info의 Power는 이미 π로 나눈 값이다. 태양광 두 개를 각각 π로 두면 두 영역이 겹친 부분이 하얗게 잘렸다. 같은 구도에서 각 세기를 π/2로 바꿔 확인했다. 실제 환경에서는 목적에 맞춰 밝기 합을 다시 정해야 한다.

06_NativeLight_Lab.blend · Eevee 8샘플 · 1152×448 · Standard. 광원 고도 32°, 방위 −37°/0°/+37°. 태양광만 사용했다. 점광원, 면광원, 간접광, 실시간 게임 엔진 성능이 검증된 것은 아니다.



---

## 26. 표식을 살리되 윗그림자는 얼마나 남았나

같은 광원에서 그림자를 통째로 없애는 대신 표식 높이의 가림만 부드럽게 줄였다. 앞판에 가까운 띠와 표식 주변을 따로 세어 부작용도 확인했다.

*07번의 왼쪽광. 이전 페이지 맨 위와 비교한다. 오른쪽 C에만 국부 완화가 들어갔다. 입체 표면의 그림과 실제 머리카락을 대신한 시험편이다.*

| 광원 | 표식 주변 06 → 07 | 바로 위 06 → 07 | 해석 |
| --- | --- | --- | --- |
| 정면 | 1,447 → 248 | 5,106 → 4,951 | 표식 띠 변화가 약 83% 줄었다. |
| 왼쪽 37° | 1,806 → 395 | 4,865 → 4,737 | 위쪽은 약 97%가 남는다. |
| 오른쪽 37° | 2,345 → 341 | 5,454 → 5,325 | 반대 방향에서도 경향이 유지된다. |
| 그림자 끔 | 0 → 0 | 0 → 0 | 시험 구역 안의 음성 대조군이다. |

07의 가림 = (1 − Shadow Raycast) × 0.62 × smoothstep(0.49, 0.68, Generated.z). 이 높이 마스크는 다른 부분의 그림자까지 없앤다. 실제 적용 후보는 표식 근처만 칠한 별도 데이터 마스크다. 앞머리 이외의 물체가 가리는 상황은 아직 검사하지 않았다.

가운데 G − 오른쪽 G > 18인 8비트 픽셀 수다. 패널별 x=[96,288), 표식 y=[192,225), 위쪽 y=[125,190). 처음 표식 창의 맨 위 경계에서 단색 비교도 1px 차이가 검출돼 2행을 줄였다. 원래 값도 기록했다. 카메라 28° 회전은 좌표가 달라져 집계에서 제외했다.

> **후보로 남길 이유**  
> 강한 그림자 경계가 부드러워지면서 원래의 날카로운 인상까지 약해졌다. 단색에서 형태가 맞은 뒤, 국부 마스크와 실제 다발을 넣고 그 손해를 다시 판단한다.



---

## 27. 본 작업에서 채택할 것과 보류할 것

연구용 파일은 본체에 넣을 부품이 아니다. 무엇이 틀리면 어디부터 다시 볼 것인지 판단하는 기준이다.

| 순서 | 다음 단계로 넘어가는 조건 | 되돌아가야 할 신호 |
| --- | --- | --- |
| 1 · 2D 체형 | 정면·옆·뒤에서 관절 높이, 흉곽과 골반의 깊이, 어깨축을 대조한다. 손을 모은 원작 자세에 같은 길이의 양팔이 닿는지도 본다. | 손끝은 맞는데 상완이 몸을 통과하거나, 옷선을 뼈 중심으로 오인한다. 이 경우 어깨부터 다시 본다. |
| 2 · 얼굴 | 사선 원화와 눈 중심을 맞춘다. 볼에서 턱으로 흐르는 모양과 옆얼굴의 입술 깊이를 각각 보고, 눈·입을 0/50/100% 움직인다. | 숫자는 맞지만 볼이 꺾이거나 눈을 감아도 흰자가 보인다. 머리카락으로 덮기 전에 개구부를 고친다. |
| 3 · 머리·옷 | 속머리와 겉머리, 옷과 몸을 분리해 단면과 실루엣을 확인한다. 팔·목을 움직이며 소매가 스스로 접히는 곳과 몸을 뚫는 곳을 나눈다. | 몸과 교차가 없어도 천이 뒤집히거나 관절의 중심이 떠난다. 주름을 그려 숨기지 않는다. |
| 4 · UV·기본색 | 무광 단색과 외곽선의 켬/끔을 대조한다. 색·노멀·알파·부위 표식을 따로 검사한다. | 각도를 바꿀 때마다 무늬 위치가 달라지거나 가려진 면을 선이 통과한다. |
| 5 · 조명 | 광원 하나, 머리 회전, 카메라 회전, 두 등 순으로 늘린다. 07은 후보로만 남긴다. | 빛을 바꿔 기본형을 꾸며야 하거나 서로 다른 얼굴 표정에서 보호 영역이 어긋난다. |

시험편 01–05는 Blender_QA_Labs.zip, 06–07은 Eevee_Native_06_07.zip에 들어 있다. 각 압축 안의 실행 안내부터 본다. 일반 열기와 렌더에는 자동 실행 스크립트가 필요 없다.

> **기술 범위**  
> 07의 Cycles 경로는 단색 대체다. Eevee 노드를 Cycles로 이식한 것이 아니다. 이 검증은 오프라인 시험이며 Windows 그래픽카드의 실시간 성능, GLB 변환, 상용 게임 엔진 적용은 판정하지 않았다.

### 가장 빠른 반례 세 가지

① 시간 여유가 없다면 01의 정면·사선·옆면만 본다. 두 각도를 맞춰도 볼이 다르다. ② 03에서 B와 C의 55° 눈 감기를 비교한다. 중심보다 개구부 전체를 봐야 한다. ③ 06과 07의 왼쪽광에서 오른쪽 표면만 비교한다. 그림자를 다 없애는 것과 가림을 조절하는 것은 다르다.

근거를 다시 찾으려면 뒤의 자료대장이나 NPR_Sources.tsv를 사용한다. 아이디는 이 제작편 기준이다. 실험에 쓴 입력 파일의 해시와 재현 경로는 동봉한 시작 안내에 정리했다.



---

## 28. 원화와 몸의 기준점

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[A1 · 전신 사선 원화](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Angela.png)**  
사용자 프로젝트 · 원화  
1024×1536. 외곽·포즈·옷 경계 측정. 하단은 잘려 있다.

**[A2 · 몸·팔·뒷머리·얼굴 분리판](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Groups.jpg)**  
사용자 프로젝트 · 분리판  
1440×1280. 독립 레이어별 투영 비례만 판독. 정면 설계도가 아니다.

**[A3 · 작화 파츠 표](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Parts.jpg)**  
사용자 프로젝트 · 파츠  
47개 2D 부품의 역할 구분. 3D 개체 수를 정하는 숫자가 아니다.

**[A4 · 표정 비교](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Expressions.png)**  
사용자 프로젝트 · 표정  
기존 작화에서 표정별로 변하는 면을 대조. 고정색 렌더의 비교용.

**[A5 · 눈 감기 비교](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Blink.png)**  
사용자 프로젝트 · 눈  
홍채·흰자·눈썹·눈꺼풀의 가림 순서를 보는 자료.

**[A6 · 자세 비교](https://github.com/kimjae134679/Angela-Desktop-Art/blob/main/Art/Poses.png)**  
사용자 프로젝트 · 포즈  
팔을 들었을 때 소매와 손의 경계. 관절 중심은 직접 보이지 않는다.

**[H5 · Landmarks of the Human Body](https://www.proko.com/course-lesson/landmarks-of-the-human-body)**  
Stan Prokopenko · 원 강의  
흉곽을 그대로 유지해도 어깨축은 달라진다. 골반 앞점을 기준으로 기울기를 본다.



---

## 29. 뼈 지표와 얼굴의 세부 위치

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[H1 · 쇄골과 견갑골](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-1-the-pectoral-girdle)**  
OpenStax · Anatomy and Physiology 2e  
쇄골 양 끝, 어깨봉우리와 위팔뼈 관절은 같은 위치가 아니다.

**[H2 · 위팔·아래팔·손목](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-2-bones-of-the-upper-limb)**  
OpenStax · Anatomy and Physiology 2e  
팔꿈치와 손목의 뼈 지표와 관절 구조를 구분하는 그림.

**[H3 · 골반과 볼기뼈](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-3-the-pelvic-girdle-and-pelvis)**  
OpenStax · Anatomy and Physiology 2e  
장골능과 위앞엉덩뼈가시, 엉덩관절 소켓의 위치.

**[H4 · 무릎·정강이·발목](https://openstax.org/books/anatomy-and-physiology-2e/pages/8-4-bones-of-the-lower-limb)**  
OpenStax · Anatomy and Physiology 2e  
무릎뼈·넙다리뼈·정강뼈·종아리뼈와 복사뼈. 표면점과 회전 중심을 분리.

**[P1 · 볼 전용 에지 · 35쪽](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p35)**  
Arc System Works · 제작자  
정면·측면으로 지정되지 않는 사선의 볼 경계.

**[P2 · 입꼬리 깊이와 두께 · 38–39쪽](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p38)**  
Arc System Works · 제작자  
한 점으로 봉합하지 않고 입꼬리의 깊이와 두께를 검토.

**[P3 · 눈꼬리 깊이 · 46쪽](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p46)**  
Arc System Works · 제작자  
눈 전체를 돌리는 대신 눈꼬리에 깊이를 주는 대안.



---

## 30. 작업 순서와 편집 가능한 리그

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[P4 · 정면 윤곽과 하악 분리 · 54–57쪽](https://www.docswell.com/s/ASW_Academy/5D2VY6-GG-Modeling#p54)**  
Arc System Works · 제작자  
정면·측면을 유지하면서 사선 너비를 조정하는 과정.

**[P5 · 앞머리부터 UV와 스키닝까지](https://area.autodesk.jp/column/tutorial/celllook-character-modeling/04-texture-rigging-skin-weight/)**  
亥と卯 · Autodesk AREA Japan  
앞머리 뿌리 두께와 옆방향 곡률, 고정 그림자 영역의 UV.

**[P6 · 원화·러프·상세·가중치 단계 자료](https://area.autodesk.jp/download/celllook-character-modeling/)**  
亥と卯 · Autodesk AREA Japan  
03/04 ZIP 구성 확인. 개인 학습용, 재배포 제한. Max 장면은 실행하지 않음.

**[P7 · 각도별 표정 연구 인터뷰](https://cgworld.jp/special-feature/202611-lasengle.html)**  
LASENGLE 제작진 · CGWORLD  
전용 원화와 각도별 보정을 준비하는 사례. 이번 기본형의 보정 수단은 아님.

**[R1 · Rain · v4 캐릭터 리그](https://studio.blender.org/characters/rain/v4/)**  
Blender Studio · Demeter Dzadik  
CC BY. 파일 열람, 메시 통계·변형 실험. Rain Rig (CC) Blender Foundation | studio.blender.org

**[R2 · Rain · 얼굴 리토폴로지](https://studio.blender.org/training/stylized-character-workflow/5e5407ec8faf011a381510d7/)**  
Blender Studio · 강좌  
강좌의 제작 순서와 공개 리그의 형상키를 구분한다. 전체 강의 수강 아님.

**[R3 · Rain · 머리 리토폴로지](https://studio.blender.org/training/stylized-character-workflow/live-hair-retopology/)**  
Blender Studio · 강좌  
머리 겉면 정리 과정의 참조 경로. 게임 헤어 단면은 아래 VRM에서 측정.



---

## 31. 실측 아바타와 명조 공개 모델

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[R4 · DeepSeek-chan · 작업기와 .blend](https://github.com/tegnike/deepseek-chan-vrm/tree/3aceb037df7a8b8126efea89d3a75664d1af868d)**  
ニケ · 溟月: 上善无形 / 메이드: ZipZipPipe  
CC BY-NC-SA 4.0. 생성 후 보정한 삼각형 메시·모프 구조. 파일 재배포 없음.

**[R5 · ChatVRM · AvatarSample_B.vrm](https://github.com/pixiv/ChatVRM/blob/b542aa00e19dccf9fc48ba340cf7eee011d2329a/public/AvatarSample_B.vrm)**  
pixiv · VRoid Project  
VRM 1.0 실파일 분석. 저장소 프로그램의 허용 범위와 아바타 이용 조건은 별개.

**[R6 · VRoidPreset A–Z · 이용 조건](https://vroid.pixiv.help/hc/en-us/articles/4402394424089-VRoidPreset-A-Z)**  
pixiv · 공식 FAQ  
CC0 아님. 샘플 모델·내장 이미지의 유료 재배포 제한. 원본 재사용 권한 추정 금지.

**[R7 · Seed-san · VRM 샘플](https://github.com/vrm-c/vrm-specification/tree/94e82dd346fa6cf0337c4421728640e5252dd38e/samples/Seed-san)**  
VirtualCast, Inc. · VRM Consortium  
VRM Public License 1.0 및 파일별 조건. 머리 단면과 재질 참조를 직접 판독.

**[W3 · 공식 캠페인 · 장리 PMX](https://www.bilibili.com/blackboard/activity-4CEFBOuMiR.html)**  
鸣潮 / 白泽 · Bilibili  
캠페인 ZIP의 파일과 사용문서 확인. 장리의 공개 MMD판만 기하 통계로 분석.

**[W4 · 공식 캠페인 · 카를로타 포함](https://www.bilibili.com/blackboard/era/KqVQ6ABJ5iHyAz2W.html)**  
鸣潮 / 白泽 · Bilibili  
파일 무결성·이름·사용 범위 확인. 용도 제한으로 메시 실측에서 제외.

**[W5 · 명조 MMD 목록](https://www.aplaybox.com/u/811099367/model)**  
鸣潮 · 模之屋  
모델별 로그인 및 별도 동의 가능. 목록 페이지가 개별 허가를 대신하지 않는다.

**[W6 · 음림 · 개별 배포 페이지](https://www.aplaybox.com/details/model/C27adfI9hnjA)**  
鸣潮 / 白泽 · 模之屋  
얼굴을 다시 만든 MMD판이라는 설명. 게임 원본과 동일하지 않다는 근거.



---

## 32. 명조·엔드필드의 제작 의도와 해석

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[W1 · 실시간 캐릭터 밝기 인터뷰](https://www.unrealengine.com/developer-interviews/exploring-the-post-apocalyptic-charm-of-asg-open-worlds-in-wuthering-waves?lang=en)**  
Solon Li · KURO GAMES / Epic Games  
배경 환경과 시간 변화에 따라 캐릭터 밝기를 통제하는 제작 의도.

**[W2 · Unreal Fest Tokyo · 간접광 예시](https://www.docswell.com/s/EpicGamesJapan/58W89L-UE_UFT2025_KUROGAMES#p40)**  
Xin Wang · KURO GAMES  
발표에서 공개한 장면 범위에 한함. 배포용 PMX의 재질 명세가 아니다.

**[W7 · 명조 팬 재현 코드 · HoyoToon](https://github.com/Hoyotoon/HoyoToon/tree/d9e5ca2f312bf16fba89dee67d32c08b482dcda4/Shaders/Wuthering%20Waves)**  
HoyoToon contributors · 코드  
독립 셰이더 구현. 주 보고서의 파일별 판독과 함께 사용. 원본 모델의 허가와 별개.

**[W8 · 방순이 모델링 분석](https://arca.live/b/wutheringwaves/100421893)**  
요청안받음 · 아카라이브  
한국어 비교 분석. 커뮤니티 해석은 개발사 발표나 작업 파일이 아니다.

**[W9 · 음림 MMD와 인게임 비교](https://www.youtube.com/watch?v=Y8GILGpXbNk)**  
미카 스튜디오 · YouTube  
제목·공개 설명으로 연구 범위를 확인. 프레임별 수치는 이 영상에서 가져오지 않았다.

**[E1 · 엔드필드 개발진 인터뷰](https://www.gcores.com/articles/192321)**  
Wing / 海猫·hyf · GCORES  
테스트판 발표 시점의 화풍·표현. 출시판 셰이더 내부의 증명이 아니다.

**[E2 · 실시간 렌더러 인터뷰](https://developer.apple.com/news/?id=cpt08xv8)**  
Will·Yayan · Apple Developer  
렌더러 기술의 개발사 발언. 개별 얼굴 맵 채널은 여기서 단정하지 않는다.

**[E3 · UE와 Blender의 재현 사례](https://sku11zz.github.io/AnimTA_ShuyuanJi/project-endfield-character-rendering.html)**  
Shuyuan Ji · 제작자  
얼굴·헤어·옷·홍채를 나눠 본 사례. 게임사의 자료가 아니다.



---

## 33. 엔드필드 재현과 프로젝트 이력

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[E4 · URP 재현 · 한국어 기술 정리](https://techartnomad.tistory.com/m/725)**  
TechArtNomad · 如风 원문 번역  
실험 가설의 출처. 주석·방법을 비교했으며 번역문은 2차 출처다.

**[E5 · URP 재현 · 원문](https://zhuanlan.zhihu.com/p/2010357453523530486)**  
如风 · Zhihu  
원문 직접 접근 불가. 번역과 데모로 추적했으므로 원저자 본문 확인으로 세지 않음.

**[E6 · URP 재현 데모](https://www.bilibili.com/video/BV1gpfvBhEFX/)**  
如风 · Bilibili  
시연 경로. 아래 Perlica 저장소와 서로 다른 제작자의 구현.

**[E10 · 캐릭터 재질 1.2.1 소개](https://www.bilibili.com/video/BV13nyyBXEUs/)**  
新杨 XIYAG · Bilibili  
이전 버전의 소개 경로. 5.3.1에서 같은 패키지를 실행한 것이 아님.

**[E11 · 노드 설명](https://www.bilibili.com/video/BV1Ra2cBVELS/)**  
新杨 XIYAG · Bilibili  
제작자 설명 경로. 파일 내 노드 구조는 공식 문서와 격리 시료로 별도 실험.

**[E12 · 재질 2.0 소개](https://www.bilibili.com/video/BV1cv6mBKEeX/)**  
新杨 XIYAG · Bilibili  
후속 자료 경로. 동영상의 2.0과 설치 도구 0.6.16은 서로 다른 버전명.

**[E13 · 관리자 캐릭터 배포 소개](https://www.bilibili.com/video/BV1fPzpBxEse/)**  
茶叶味香皂 · Bilibili  
커뮤니티 MMD 배포 경로. 실파일 취득이나 재배포 허가로 기록하지 않음.



---

## 34. 모델·재질과 개별 셰이더 입력

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[E7 · 셰이더·모델 배포의 분리](https://github.com/X-I-Y-A-G/character-material-bridge-blender/blob/4b9cd2a2424a896a5feffa39b6661ab28a66aa8c/README.md)**  
新杨 XIYAG · Character Material Bridge  
0.6.16 안내. 애드온·재질팩 42종·PMX는 별개. 소스 문서만 확인.

**[E8 · 재질 브리지 사용 설명](https://github.com/X-I-Y-A-G/character-material-bridge-blender/blob/4b9cd2a2424a896a5feffa39b6661ab28a66aa8c/docs/USER_GUIDE.md)**  
新杨 XIYAG · 매뉴얼  
Blender 5.3.0 이상과 재질 슬롯 대응 요구. 설치·실행·팩 재배포 없음.

**[E9 · 배포 제작자와 모델 목록](https://www.aplaybox.com/u/760844862/model)**  
茶叶味香皂 · 模之屋  
커뮤니티 제작자. 공식 배포 아님. 개별 동의·이용권 확인 전 보류.

**[C1 · 얼굴 · 방향·반전·명암](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/FaceToonShader.shader#L156-L178)**  
Morgana-lgtm · Unity URP  
검색한 시점의 소스 직접 판독. 머리 로컬축·거울 UV·역광 보정. 사용권 미확정, 코드 미전재.

**[C2 · 얼굴 · B 채널과 림](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/FaceToonShader.shader#L235-L245)**  
Morgana-lgtm · Unity URP  
SDF의 B를 방향 계산에 재사용. 다른 제작자의 범용 규칙이 아니다. 사용권 미확정, 코드 미전재.

**[C3 · 눈 · MatCap](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/EyeToonShader.shader#L133-L146)**  
Morgana-lgtm · Unity URP  
눈의 부위색 처리와 MatCap 질감 경로를 구분했다. 사용권 미확정, 코드 미전재.

**[C4 · 앞머리 투영](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/BangsShadowSimple.shader#L42-L65)**  
Morgana-lgtm · Unity URP  
월드 공간 변위와 광색·세기에 따른 알파 조절. 사용권 미확정, 코드 미전재.



---

## 35. 빛과 선을 제어하는 세 가지 방향

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[C5 · 헤어 하이라이트](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/HairToonShader.shader#L155-L187)**  
Morgana-lgtm · Unity URP  
방향성 하이라이트와 색상 조회표 처리. 사용권 미확정, 코드 미전재.

**[C6 · 외곽선](https://github.com/Morgana-lgtm/Arknights-Endfield-Inspired-Perlica-Character-Shader/blob/40c92292eb49ecadb3a2ad4159176f0ec47e436a/Assets/Shader/Outline%20shader.shader#L40-L79)**  
Morgana-lgtm · Unity URP  
두 번째 UV의 XY, TBN을 사용한 별도 팽창 벡터 복원. 사용권 미확정, 코드 미전재.

**[C7 · 다른 URP 외곽선 패스](https://github.com/congyuxiaoyoudao/Endfield_Character_Rendering/blob/2634c570011f0dd2c9199dc0e719136c69ca933e/Assets/Shaders/Library/EndfieldOutlinePass.hlsl#L7-L55)**  
TheOnlyProblem / congyuxiaoyoudao  
TEXCOORD7과 기하 노멀의 사용 경로 비교. 프로젝트 내 선언을 확인해야 한다.

**[C8 · 별도 Unreal 구현의 범위](https://github.com/blurfeng/arknights-endfield-npr/blob/c5be997dab13b6b404d2476fcec97ec7c7872a31/README.md)**  
blurfeng · 공개 프로젝트  
GPL-3.0 표기. README와 .uasset 명칭까지 확인했으며 엔진에서 열지 않음.

**[B9 · 형상 노멀의 수정](https://www.ggxrd.com/Motomura_Junya_GuiltyGearXrd.pdf#page=21)**  
Junya Motomura · Arc System Works  
의도적인 노멀 편집 선례. 기하 윤곽과 조명법선을 구분한다.

**[B10 · 머리 기준의 방향별 음영](https://media.gdcvault.com/gdc2024/Slides/GDC%2Bslide%2Bpresentations/Tanaka_Kosuke_3D_Toon_Rendering.pdf#page=124)**  
Kosuke Tanaka · Tango Gameworks  
각도별 얼굴 그림자 자료의 작성 사례. 명조나 엔드필드의 내부 사양이 아니다.

**[B1 · Eevee 5.3 변경점](https://developer.blender.org/docs/release_notes/5.3/eevee/)**  
Blender 개발진 · 1차 문서  
Material Lighting 지원. 프로그램 버전과 렌더 엔진을 함께 고정한다.



---

## 36. Blender 재현 환경의 기술 문서

제목을 누르면 자료로 연결된다. 2026.12.17 확인. 파일·본문·시연 링크의 구분은 각 항목에 표시했다.

**[B2 · Light Accumulation](https://docs.blender.org/manual/id/5.3/render/shader_nodes/shader/light_accumulation.html)**  
Blender Manual · 5.3  
광원별 계산 및 누적. 모든 광원 노드를 Light 입력부 안에 둔다.

**[B3 · Light Evaluation](https://docs.blender.org/manual/fi/5.3/render/shader_nodes/input/light_evaluation.html)**  
Blender Manual · 5.3  
방향 벡터와 마스크. 본 실험은 거리 감쇠 없는 Sun만 사용.

**[B4 · Light Info](https://docs.blender.org/manual/en/5.3/render/shader_nodes/input/light_info.html)**  
Blender Manual · 5.3  
Power의 단위와 색을 확인. 강도를 π로 다시 나누지 않았다.

**[B5 · Shadow Raycast](https://docs.blender.org/manual/sl/5.3/render/shader_nodes/input/shadow_raycast.html)**  
Blender Manual · 5.3  
흰색은 가리지 않음. 프로젝트 규칙에 따라 사용 강도를 따로 조절했다.

**[B6 · Armature Modifier](https://docs.blender.org/manual/en/5.0/modeling/modifiers/deform/armature.html)**  
Blender Manual · 5.0  
Preserve Volume의 설명을 참고하고 5.3.1에서 실제 두 방식 비교.

**[B7 · Normal Map](https://docs.blender.org/manual/ko/5.0/render/shader_nodes/displacement/normal_map.html)**  
Blender Manual · 5.0  
노멀은 Non-Color, 접선과 UV의 대응을 확인한 뒤 검수.

**[B8 · EEVEE 재질 설정](https://docs.blender.org/manual/en/5.0/render/eevee/material_settings.html)**  
Blender Manual · 5.0  
일반 설정 개념 참고. 반투명 정렬·실시간 성능·게임 엔진은 검증 밖.

