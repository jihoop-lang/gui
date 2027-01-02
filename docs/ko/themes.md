# 테마와 스킨

`gui.theme`은 창마다 테마를 불러옵니다. 공통 설정을 공유하면서도 각 앱에서 배치와 그리기 규칙을 따로 정할 수 있습니다. 테마 파일은 JSON 데이터만 읽습니다. 직접 작성한 그리기 함수는 앱에 둡니다.

## 선택과 다시 읽기

가장 먼저 지정된 항목을 사용합니다. 설정 디렉터리는 `XDG_CONFIG_HOME`이 절대 경로이면 그 경로이고, 그 밖에는 `~/.config`입니다.

1. 앱이 명시적으로 전달한 이름이나 경로
2. 앱별 환경 변수 `JEM_THEME`, `JTERM_THEME`, `JWC_THEME`
3. 설정 디렉터리의 `APP/theme.json`
4. 공통 환경 변수 `GUI_THEME`
5. 설정 디렉터리의 `gui/theme.json`
6. 기본값 `iris`

`APP`에는 앱 ID를 씁니다. `gui`는 2단계와 3단계를 건너뜁니다. 내장 이름은 `iris`와 `light`입니다. `/`가 들어 있거나 `.json`으로 끝나면 파일 경로로 읽습니다. 나머지 이름은 설정 디렉터리의 `gui/themes/NAME/theme.json`을 가리킵니다. 파일에 `theme` 키 하나만 두어 내장 이름이나 설치된 이름을 선택할 수도 있습니다. 다른 선택 파일로 연이어 연결할 수는 없습니다.

`--check-theme NAME|FILE.json`은 디스플레이 없이 공통 필드와 파일, 실행한 앱의 설정을 검사합니다. 여러 앱에서 같은 파일을 쓸 때는 각 앱에서 검사하세요. 다시 읽기에 실패하면 현재 화면을 유지합니다.

| 앱 | 앱이 결정하는 항목 | 다시 읽기 |
| --- | --- | --- |
| 파일 탐색기 | 위젯, 글꼴, 아이콘. `--theme` 옵션으로 선택 | Shift+F5. F5는 폴더 새로 고침 |
| [Jem](https://github.com/jihoop-lang/jem/blob/main/docs/ko/appearance.md) | 탭, 도구 모음, 본문 너비, 구문 색상, 터미널 분할 | Alt+X → `reload-theme` |
| [jterm](https://github.com/jihoop-lang/jterm/blob/main/docs/ko/themes.md) | 도구 모음의 위치와 순서, 검색, 스크롤바, 커서, ANSI 색상 | Ctrl+Shift+R |
| [JWC 셸](https://github.com/jihoop-lang/jwc/blob/main/docs/themes.ko.md) | 표시줄, 독, 실행기, 바탕화면 위젯과 변형 | Super+,로 설정을 열고 F5 |

## 테마 파일

크기 제한은 128 KiB입니다. 상대 경로는 테마 파일이 있는 디렉터리에서 시작합니다. 기본 팔레트는 `overrides.APP.base`, `base`, `iris` 순서로 선택합니다. 그 위에 공통 값을 적용하고 앱별 값으로 덮어씁니다. 아이콘은 이름별로 합치고 같은 이름의 구성 요소는 정의 전체를 교체합니다. `apps.APP`은 해당 앱이 해석하는 설정 객체입니다.

| 공통 키 | 값 |
| --- | --- |
| `base` | 기본 팔레트 `iris` 또는 `light` |
| `controls` | 아래의 컨트롤별 그리기 옵션 |
| `name`, `light` | 1~128바이트 표시 이름, 밝은 테마 여부를 나타내는 불리언 |
| `colors` | 아래 색상 역할별 `#RGB` 또는 `#RRGGBB` |
| `gradients` | `background`, `surface`, `raised`, `accent`, `selected`, `hover` 각각에 대한 위쪽과 아래쪽 색상 쌍 |
| `metrics` | 논리 픽셀 단위로 `radius` 0~512, `pad`와 `gap` 0~256, `font_size` 6~96, `row_height` 12~512, `border_width`와 `ring_width` 0~16, `depth` 0~32 |
| `curve`, `metrics.motion_ms` | `linear`, `smooth`, `ease-out`, `spring`과 0~5000밀리초. 0이면 즉시 전환합니다. |
| `font`, `mono_font` | 인터페이스와 고정폭 글꼴 파일 경로 |
| `icons` | [아이콘 이름](https://github.com/jihoop-lang/gui/blob/main/icons.jhp)별 이미지 경로. 한 장에 최대 262,144픽셀이며 생략한 아이콘은 기본 벡터를 사용합니다. |

컨트롤 색상 역할은 `background`, `surface`, `raised`, `hover`, `selected`, `text`, `muted`, `edge`, `accent`, `on_accent`, `outline`, `ring`, `shadow`입니다. `colors`에서는 앱용 `quiet`, `red`, `green`, `yellow`, `blue`, `violet`, `cyan`도 지정할 수 있습니다.

## 컨트롤별 옵션

`controls.field`는 입력란 테두리를 `outline`(기본), `underline`(밑줄), `plate`(버튼과 같은 모양) 중에서 고릅니다. 나머지 옵션은 독립적으로 켜고 끄며 기본값은 모두 `false`입니다.

| `controls` 키 | 켰을 때의 효과 |
| --- | --- |
| `underline` | 버튼형 표면의 아래쪽에 `metrics.border_width` 두께의 선을 그립니다. |
| `flat_panels` | 패널의 깊이와 안쪽 테두리를 없애고 `edge` 색으로 외곽선을 그립니다. |
| `raised_tabs` | 각 탭을 버튼처럼 그리고 탭 줄의 구분선을 생략합니다. |
| `accent_thumb` | 스크롤바 손잡이에 강조색을 씁니다. |
| `highlight` | 별도 그라데이션이 없는 컨트롤의 윗부분을 밝게 그립니다. `surface`는 그대로 둡니다. |

## 구성 요소별 그리기

`parts`와 `overrides.APP.parts`에는 각각 이름을 최대 128개 지정합니다. 이름은 1~128바이트이고 `/`를 쓸 수 없습니다. [위젯](widgets.md)의 기본 이름은 `gui.button`, `gui.tab`, `gui.row`, `gui.cell`, `gui.node`, `gui.field`, `gui.panel`, `gui.label`, `gui.picture`, `gui.divider`, `gui.thumb`입니다. 앱은 `ui.role`로 개별 위젯에 별도 이름을 붙일 수 있습니다. 컨트롤 ID와 클릭 영역은 유지됩니다.

- `layers`는 순서대로 그릴 레이어 0~32개를 담는 필수 배열입니다. 빈 배열은 배경을 투명하게 둡니다. 이름에 해당하는 규칙이 없으면 기본 그리기를 사용합니다.
- `inset`은 내용의 왼쪽, 위, 오른쪽, 아래 여백입니다. 각 값은 0~4096 논리 픽셀입니다.
- `ink`는 글자와 아이콘 색상 또는 상태별 색상 객체입니다. 우선순위는 낮은 쪽부터 `normal`, `accent`, `focused`, `selected`, `hover`, `pressed`, `disabled`입니다. 색상에는 16진수나 컨트롤 색상 역할을 씁니다.

| 레이어 키 | 동작 |
| --- | --- |
| `fill` | 필수입니다. 한 색상 또는 위와 아래의 두 색상을 지정합니다. |
| `when` | `normal`을 제외한 상태 한 가지를 지정합니다. 앞에 `!`를 붙이면 해당 상태가 아닐 때 그립니다. 생략하면 항상 그립니다. |
| `inset`, `edge`, `size` | 레이어 자체의 여백을 적용한 뒤 `top`, `right`, `bottom`, `left` 중 한 변에 붙일 수 있습니다. `edge`와 두께 `size` 1~4096은 함께 지정합니다. |
| `radius`, `stroke`, `opacity` | 모서리 반경 0~4096, 선 굵기 0~128, 불투명도 0~100%. 선 굵기 0은 내부를 채웁니다. |
| `path` | 레이어 내부를 가로세로 각각 0~1000으로 환산한 좌표 쌍 2~32개를 잇습니다. 단색, 양수인 선 굵기, 반경 0, 불투명도 100%를 사용합니다. |

## 앱 API

- `gui.widgets`의 `ui.run`은 `gui`를, `ui.run_app`은 지정한 앱 ID를 사용합니다. 앱이 처리하지 않은 F5는 테마를 다시 읽습니다. 이미 만든 호스트에서는 프레임 사이에 `ui.load_theme`을 호출합니다.
- 앱 전용 설정이 있으면 새 아레나에서 `th.load`로 프로필을 읽고 `profile.options`와 리소스를 검증한 뒤 `ui.apply_profile`을 호출합니다. 빈 문자열이 성공을 뜻합니다. 프로필의 문자열과 JSON을 참조하는 동안 아레나를 유지하세요.
- 창에 직접 그리는 앱은 `th.prepare_icons`로 아이콘과 그리기 규칙을 준비하고 `th.apply_icons`로 함께 적용합니다. 취소할 때는 `th.release_icons`를 호출합니다. `th.part(w, name, box, style, flags)`에는 `th.HOVER`, `th.PRESSED`, `th.SELECTED`, `th.FOCUSED`, `th.DISABLED`, `th.ACCENT`를 비트 OR로 조합해 전달합니다. `ok`가 거짓이면 그리기를 중단합니다. `styled`가 참이면 `content` 영역에 내용을 그리고 `ink`가 음수이면 앱의 원래 전경색을 씁니다.
- `ui.themed`는 하위 트리에 스타일을 적용합니다. `ui.skinned`와 `ui.WidgetSkin`은 `measure`, `draw`, `icon` 함수와 앱 데이터 `data`를 받습니다. `draw`는 `ui.DefaultPaint`로 규칙과 기본 그리기에 위임하거나 `ui.DrawContent`로 내용만 맡깁니다. 직접 완료하면 `ui.Painted`, 실패하면 `ui.PaintFailed`를 반환합니다.
- `ui.stack`과 `ui.at`으로 배치하고 `ui.drag`로 이동하거나 크기를 조절합니다. `ui.pose`로 적용한 회전, 기울기, 원근 변형은 포인터 판정에도 쓰입니다. 각 하위 트리에서 변형 레이어를 중첩하지 말고 여러 연산은 `gui.effects`의 `compose`로 합쳐 `ui.transform`에 전달하세요. `ui.screen_bounds`와 `ui.screen_clip`은 화면 좌표를 반환합니다.
- `gui.effects`는 `path`, `cubic`, `shadow`, `glow`를 창에 그립니다. `bitmap`으로 만든 이미지에 `polygon`, `mask`, `blur`를 적용하고 `upload`로 올릴 수 있습니다. 원본은 `free`로, 텍스처는 `gui.free_image`로 해제합니다.

기존 코드에서 `ui.Theme` 필드를 모두 나열했다면 `ui.dark()`로 초기화하고 필요한 필드만 바꾸세요. `canvas.vulkan.Batch`를 직접 구성할 때는 변형을 사용하지 않아도 `projection`을 영 값으로 초기화하세요.
