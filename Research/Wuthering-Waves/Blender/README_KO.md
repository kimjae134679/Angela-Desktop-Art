# 06–07 · Blender 5.3.1 Eevee 네이티브 조명 실험
실제 모델에 연결하지 않은 기술 시험편이다. 기성 게임 모델·텍스처·애드온을 사용하지 않았다. 얼굴의 작은 표식이 있는 높이를 별도의 매끈한 곡면으로, 앞쪽 머리 다발은 공중에 띄운 다각형 한 장의 두께로 치환했다. 사람 얼굴이나 머리카락의 최종 조형이 아니다.

**바로 보기** Native_left.webp와 Guard_left.webp를 번갈아 본다. 왼쪽은 단색, 가운데는 2단 면 음영, 오른쪽은 중앙과 같은 재질에 앞쪽의 판이 만든 그림자를 더했다. 오른쪽의 그림자 처리만 두 파일에서 다르다. Native_two_full 프레임는 의도적 과노출, Native_two_half 프레임는 두 광원의 합을 고정한 예다.

**열기** 06_NativeLight_Lab.blend와 07_EyeBand_Lab.blend를 Blender 5.3.1에서 순서대로 열고 F12. 두 파일 모두 Eevee가 기본이며 사용자가 Cycles로 변경하면 단색으로 대체된다. Cycles가 Eevee 전용 조명을 실행한 것은 아니다. 외부 텍스처나 스크립트 실행 불필요. C_relief의 재질을 고르고 Shader Editor에서 Home 키로 전체 보기.

## 06 | 하나의 광원에 대한 반응
- 단색의 기준은 선형 RGB (0.862, 0.561, 0.409), 어두운 색은 (0.449, 0.202, 0.211)이다. 고정된 어두운 색에, 밝은 색과의 차이만 가산한다.
- Light Evaluation 방향 L과 기하 노멀 N을 내적해 0.36보다 크면 1로 읽는다. Light Info의 Power 출력이 이미 π로 나뉘므로 다시 나누지 않는다. 가림은 Shadow Raycast 출력, 광량과 색은 이 출력 및 Cutoff Mask와 곱한 뒤 Light Accumulation으로 합산한다. Sun만 시험했다. 점광원·면광원의 거리 감쇠를 대체하지 않는다.
- 그림자 06과 07은 **서로 다른 파일**이다. 각 파일의 좌 A / 중 B / 우 C와 구분한다. 광원을 단색·색띠 버전에 같은 기준으로 비교했다.
- 메모의 R/G/B는 Standard 표시의 8비트 코드값이다. 물리적 휘도가 아니다. 두 광원을 모두 π로 놓으면 중앙값 R=255로 잘리므로 각각 π/2부터 검사한다. 실제 조명에서는 광색·방향·알베도에 따라 별도 조절한다.

## 07 | 표식 높이를 덜 가리는 제어
- 가림 = (1−Shadow Raycast) × 0.62 × smoothstep(0.49, 0.68, Generated.z). Generated.z는 정규화된 로컬 높이다. 이 간단한 가설을 얼굴 전체에 복사하면 턱이나 입 주변까지 투영 그림자가 지워지는 문제가 생긴다.
- 실제로 적용할 때는 필요 구역만 칠한 별도 Non-Color 보호 마스크나 UV 기준 범위, 머리 로컬 축을 쓴다. 앞머리 그림자만 따로 구분하거나 차광 대상이 달라질 때 다시 검증해야 한다. 여기서는 가림 물체가 앞판 하나라는 통제 조건이다.
- 강한 가림이 줄어도 경계가 퍼져 날카로운 그림맛이 약해진다. 현재 적용 판단은 **후보**, 본 모델은 단색+외곽선까지 우선이다.

## 판독
각 384px 패널에서 같은 좌표를 비교한다. 정면 프레임의 가운데 G−오른쪽 G가 18을 넘으면 눈에 띄는 차이로 세는 내부 기준이다. 192×33=6,336px의 표식 띠는 x=[96,288), y=[192,225)다. 앞판 바로 아래 비교 띠는 x=[96,288), y=[125,190)다. 최초 y=[190,225)에는 Cycles 단색 비교에서도 맨 윗줄 단 한 픽셀에 19 차이가 나서 안쪽 2px를 제외했다. 원래 창은 metrics.json의 mark_original에 함께 기록했다. 카메라를 옆으로 돌린 turn에서는 패널별 좌표가 이동하므로 픽셀 집계에서 제외하고 눈으로만 비교한다.

| 조건 | 06 표식 | 07 표식 | 06 바로 아래 | 07 바로 아래 |
|---|---:|---:|---:|---:|
| 정면 | 1,447 | 248 | 5,106 | 4,951 |
| 왼쪽 37° | 1,806 | 395 | 4,865 | 4,737 |
| 오른쪽 37° | 2,345 | 341 | 5,454 | 5,325 |
| 왼쪽 그림자 꺼짐 | 0 | 0 | 0 | 0 |
| 두 등 각각 절반 | 3,493 | 192 | 5,642 | 4,795 |

자체 시안의 우열을 정한 기준이지 게임사의 내부 방식이나 목표 수치가 아니다. 여섯 번째·일곱 번째 모형은 Blender 5.3.1의 Eevee 렌더를 실제 실행했다. 클라우드 소프트웨어 렌더링 환경으로, Windows GPU 실시간 성능 검증이 아니다.

## 선택 재현
스크립트는 별도 프로세스로 실행한다. 검수 전용 작업 폴더의 같은 이름 파일을 바꾸므로 작업 중인 에디터 텍스트 창에서 실행하지 않는다. Python 판독에는 Pillow, NumPy가 필요하다.
~~~text
blender -b --factory-startup --offline-mode -Y -t 2 --python-exit-code 1 -P native.py -- render
blender -b --factory-startup --offline-mode -Y -t 2 --python-exit-code 1 -P guard.py -- render
python measure.py
~~~
공식 문서: [5.3 변경점](https://developer.blender.org/docs/release_notes/5.3/eevee/) · [Light Accumulation](https://docs.blender.org/manual/id/5.3/render/shader_nodes/shader/light_accumulation.html) · [Light Evaluation](https://docs.blender.org/manual/fi/5.3/render/shader_nodes/input/light_evaluation.html) · [Light Info](https://docs.blender.org/manual/en/5.3/render/shader_nodes/input/light_info.html) · [Shadow Raycast](https://docs.blender.org/manual/sl/5.3/render/shader_nodes/input/shadow_raycast.html).
사례: [XIYAG의 엔드필드 재현용 애드온 기술 설명](https://github.com/X-I-Y-A-G/character-material-bridge-blender/blob/4b9cd2a2424a896a5feffa39b6661ab28a66aa8c/README.md). 네이티브 노드 사용 가능성의 참고다. 재질팩·PMX를 사용하지 않았고, 애드온 자체나 원작 동작의 재현을 증명하지 않는다.
