# 위젯과 레이아웃

`gui`를 실행해 현재 디렉터리를 열어 보세요. 파일 이름의 일부를 입력하고
화살표로 검색 결과를 고릅니다. Enter를 누르면 폴더가 열리거나 파일의
미리보기가 커집니다. 패널 사이의 구분선을 끌면 너비를 조절할 수 있습니다.

![폴더 트리와 파일 목록, 해안 열차 그림 미리보기를 표시하는 Jihoop Files](@/explorer.png)

[Iris 라이트 테마](@/explorer-light.png)

## 파일 탐색기 실행하기

[gui 설치](window.md)를 마치면 폴더나 파일 경로를 인수로 넘길 수 있습니다.
파일 경로를 주면 그 파일이 든 폴더가 열리고 해당 항목이 선택됩니다.

```sh
gui .
gui --pick .
gui --files --snapshot files.bmp .
gui --files --snapshot files.png .
gui --files --light --snapshot files-light.png .
```

기본 Iris 테마는 다크 테마입니다. `--light`로 라이트 테마를 선택하며
화면 없는 스냅샷에도 적용됩니다. `--theme` 옵션으로 [내장 테마나 테마 팩](themes.md)을
고를 수 있습니다. Shift+F5로 선택한 파일을 다시 읽습니다.

탐색기는 파일을 읽기만 합니다. `--pick`으로 실행해 일반 파일을 고르면
절대 경로와 줄바꿈을 표준 출력에 쓴 뒤 종료합니다. 선택 없이 닫으면 아무것도
출력하지 않습니다. 스냅샷 명령은 화면 없이 Vulkan으로 그립니다. 파일 이름이
대소문자 구분 없이 `.png`로 끝나면 PNG로, 그 외에는 BMP로 저장합니다.
기존 파일을 교체할 수 있으므로 저장할 경로를 확인하세요. 미리보기를 다 읽은
뒤에 프레임을 저장합니다.

| 동작 | 조작 |
| --- | --- |
| 현재 폴더에서 검색 | Ctrl+F |
| 경로 편집 후 이동 | Ctrl+L을 누르고 입력한 뒤 Enter |
| 뒤로 또는 앞으로 이동 | Alt+← 또는 Alt+→, Up 옆의 화살표 버튼 |
| 상위 폴더로 이동 또는 새로 고침 | Alt+Up 또는 F5 |
| 숨김 파일 표시 | Ctrl+H 또는 View 메뉴 |
| 정렬 | Name, Size 또는 Recent |
| 폴더 열기 또는 파일 확대 | Enter 또는 더블클릭 |
| 선택한 항목의 경로 복사 | Copy path 또는 선택한 텍스트가 없을 때 Ctrl+C |
| 테마 변경 | View에서 Light theme 또는 Dark theme 선택 |
| 팝업 닫기, 경로 편집 종료, 검색어 지우기 또는 앱 종료 | Escape |
| 단축키 보기 | F1 |

Back과 Forward로 이전에 열었던 폴더로 돌아가면 검색어와 선택 항목이
복원됩니다. 창마다 현재 폴더를 포함해 최근 방문 32건을 기억합니다.
[방문 기록](../../examples/history.jhp)은 메모리에만 남습니다. 새로 고침을 해도
앞으로 이동할 수 있습니다. 뒤로 이동한 뒤 다른 폴더를 열면 앞으로 갈 수 있는
기록이 새 경로로 바뀝니다. 폴더를 열 수 없을 때는 현재 폴더에서 다시 시도할 수 있습니다.

[파일 탐색기](../../examples/explorer.jhp)는 디렉터리 읽기와 미리보기를
[백그라운드 작업](../../examples/files.jhp)으로 처리합니다. 대기 중인 요청을
새 요청으로 교체하므로 오래된 결과가 현재 선택을 덮어쓰지 않습니다. 이벤트
루프는 Wayland와 작업 완료 파이프를 함께 기다립니다. 이미지 업로드는 창을
관리하는 스레드에서만 합니다.

한 디렉터리에서 최대 10만 개의 항목을 읽습니다. 텍스트 미리보기는 처음
8 KiB에서 최대 120줄을 표시합니다. 코드의 열이 가지런히 맞도록 고정폭 글꼴인
Jihoop Gori Mono를 씁니다. 이미지는 입력 16 MiB, 디코딩 결과
1,200만 픽셀까지 처리합니다. JPEG, PNG, 무손실 WebP는 EXIF 방향을
반영하고, 움직이는 이미지는 첫 프레임을 보여 줍니다.
목록에 있는 심볼릭 링크와 특수 파일은 열지 않습니다.

## 카운터부터 만들기

[첫 프레임](window.md)의 설명에 따라 프로젝트에 gui와 기본 글꼴을
추가하세요. 직접 만든 프로젝트에서는 `import gui.widgets as ui`를 씁니다.
저장소의 [카운터 예제](../../examples/actions.jhp)는 상대 경로로 모듈을
가져옵니다. `jihoop run examples/actions.jhp`로 실행하세요.

```jihoop
import gui.widgets as ui

type Action = Add | Reset

fn counter(h: *ui.Host(Action), n: *i64) -> *ui.View {
    ui.shortcut(h, '0', 0, Reset)
    let value = ui.heading(h, format(h.frame, *n))
    let buttons = ui.row(h, [
        ui.button(h, 1, "초기화", Reset),
        ui.accent(ui.button(h, 2, "더하기", Add)),
    ])
    ui.center(h, ui.column(h, [ui.center(h, value), buttons]))
}

fn update(n: *i64, action: Action) {
    match action {
        Add => { *n += 1 }
        Reset => { *n = 0 }
    }
}

fn main(argc: i64, argv: **u8) -> i64 {
    var n = 0
    ui.run("Counter", 420, 280, argv + argc + 1, &n, counter, update)
}
```

`ui.run`이 창과 글꼴을 준비하고 입력을 기다리다가 앱에 명령을 전달합니다.
Tab과 Shift+Tab으로 포커스를 옮기고 Enter와 Space로 버튼을 누릅니다.
초기화 버튼과 숫자 0 키는 같은 `Reset` 명령을 보냅니다. 앱에서 따로 처리하지
않은 Escape는 창을 닫습니다.

앱 ID를 지정하려면 마지막 호출을
`ui.run_app("org.example.counter", "Counter", 420, 280, argv + argc + 1, &n, counter, update)`로
바꾸세요. 표시 언어나 창 제목이 바뀌어도 첫 번째 인수에는 같은 ID를 씁니다.

## 화면 구성하기

매 프레임 새 뷰 트리를 만듭니다. 입력받는 컨트롤, 스크롤 영역과 팝업에는
각각 고유한 양의 정수 ID를 지정하세요. 위치가 달라져도 같은 컨트롤의 ID는
유지합니다. 같은 뷰를 한 트리에 두 번 넣거나 두 컨트롤에 같은 ID를 주면
`layout`이 실패합니다.

- `row`와 `column`은 자식의 크기를 먼저 측정한 뒤 공간을 나눕니다.
  `size`는 원하는 너비와 높이를 지정합니다. 0은 내용에 맞추라는 뜻입니다.
  `minimum`은 최소 크기를, `grow`는 남는 공간을 나눌 때의 비율을 정합니다.
  부모가 너무 작으면 자식이 최소 크기보다 작아질 수 있습니다.
- `spacing`으로 자식 사이 간격을, `padding`으로 안쪽 여백을 정합니다.
  `space`는 남는 공간을 차지합니다. `center`는 자식을 원하는 크기로 가운데
  놓습니다. `grid`는 같은 크기의 칸을 만들고 `stack`은 순서대로 겹쳐 그립니다.
- `panel`은 배경을 그립니다. `split`은 구분선 위치를 논리 픽셀 단위로
  기억합니다. 구분선을 끌거나 포커스를 두고 좌우 화살표를 누르세요.
  `scroll`은 넘치는 내용을 자르고 휠과 스크롤 막대로 이동합니다.
- `button`, `shortcut`, `menu`, `dialog`는 같은 명령 타입을 씁니다.
  메뉴는 기준 컨트롤의 ID로 위치를 잡고 대화상자는 뒤를 어둡게 한 뒤 본문을
  가운데 놓습니다. 호스트마다 팝업 하나를 열 수 있습니다. 팝업 안에서 포커스가
  이동하고 앱이 팝업을 닫고 화면을 다시 구성하면 이전 포커스로 돌아갑니다.
- `ui.role`로 개별 컨트롤에 그리기 규칙을 연결합니다.
  한 부분만 꾸밀 때는 `ui.themed`, [직접 그릴 때](themes.md)는 `ui.skinned`를 씁니다.
- `ui.dark()`와 `ui.light()`는 보라색 포인트의 Iris 테마를 반환하며 값을
  바꿀 수 있습니다. 직접 그릴 때는 `gui.design`의 다크 색상과 `LIGHT_*`
  상수를 사용하세요. 기본 버튼과 패널 모서리는 10 논리 픽셀로 둥글고,
  행의 선택 영역은 조금 더 작은 반경을 씁니다. `theme.radius`를 0으로
  지정하면 각진 모서리를 쓸 수 있습니다. 뷰를 만들기
  전에 `h.theme`을 설정하세요. `font`, `accent`, `muted`와 `disabled`는
  개별 컨트롤에 적용합니다.

레이블이나 버튼에 다른 글꼴을 쓰려면 창마다 한 번 글꼴을 불러온 뒤
`ui.with_face(ui.label(h, line), mono)`처럼 지정하세요. 파일 탐색기는
`g.mono_font(w, envp, false, false)`로 `mono`를 불러옵니다. 긴 줄 끝에
말줄임표가 붙어도 같은 글꼴로 크기를 재고 그립니다. 글자 크기는
`ui.font`로 조절합니다. `with_face`에 `null`을 넘기면 호스트의 기본
글꼴이나 굵은 글꼴로 돌아갑니다.

## 아이콘 추가

`gui.widgets as ui`와 함께 `gui.icons as icons`를 가져옵니다.
`ui.with_icon(ui.button(h, 3, "Add", Add), icons.Add)`로 버튼에 아이콘을
붙이거나 레이블에 `with_icon`을 적용할 수 있습니다. 레이아웃은 아이콘과
간격을 고려합니다. 좁은 버튼에는 아이콘만 남습니다.
[카운터](../../examples/actions.jhp)에서 버튼의 글자가 보이는지와 무관하게
같은 명령을 실행할 수 있습니다.

목록이나 표의 한 행에는 `item.icon = ui.Symbol(icons.Terminal)`처럼
적용합니다. 기본 제공하는 `Folder`, `Document`, `Photo`도 같은 코드로 그립니다.
열이 좁아지면 행의 텍스트를 문자 묶음 단위로 줄입니다.
1.0에서 `ui.Icon`의 각 경우를 `match`로 처리했다면 업데이트할 때
`ui.Symbol(icon)`도 추가하세요.

## 검색 결과 고르기

앱이 필터와 행의 순서, 선택한 ID를 관리합니다. 호스트는 항목이 바뀌어도
입력 포커스와 스크롤 위치, 포인터로 누른 항목을 기억합니다. 누른 채로
목록이 정렬되어 다른 행 위에서 포인터를 놓아도 그 행이 열리지 않습니다.

```jihoop
import gui.widgets as ui

type Action = Filter | Select(i64) | Open(i64)

fn choose(id: i64) -> Action { Select(id) }
fn open(id: i64) -> Action { Open(id) }

fn picker(h: *ui.Host(Action), query: *ui.Field,
          rows: []ui.Item, selected: i64) -> *ui.View {
    let field = ui.text_field(h, 10, query, "검색", Filter)
    let list = ui.list(h, 11, rows, selected, choose)
    ui.results(field, list)
    ui.on_open(h, list, open)
    ui.column(h, [field, ui.grow(list, 1)])
}
```

`ui.field(arena, 512)`로 입력란을 한 번 만듭니다. 한도는 UTF-8 바이트
단위입니다. `Filter`를 받으면 `ui.value(query)`를 읽어 검색 결과를 갱신합니다.
`ui.results`를 쓰면 포커스를 입력란에 두고 위아래 화살표로 결과를 고를 수
있습니다. Enter나 더블클릭은 `Open(id)`를 보냅니다. 사이드바에서 클릭 한 번에
열려면 `ui.single_click`을 쓰세요. 경로 입력란처럼 자체 Enter 동작이 있으면
`ui.submit`으로 연결합니다.

글자를 조합하는 동안에는 Enter를 눌러도 제출되지 않습니다. Escape는 조합만
취소합니다. 대화상자를 닫으려면 Escape를 한 번 더 누르세요. Ctrl+U로 입력란을
비우거나 `ui.set_value`로 값을 바꾸면 조합을 취소하고 뒤늦게 도착한 확정
문자도 무시합니다.

단어를 두 번 클릭해 선택한 뒤 그대로 드래그하면 단어 단위로 선택이 늘어납니다.
세 번 클릭하면 입력란 전체가 선택됩니다. `chapter-초안.txt`에서 `초안`을 두 번
클릭하면 하이픈과 확장자는 선택되지 않습니다. 밑줄은 단어에 포함됩니다.

Ctrl+←로 단어의 시작으로, Ctrl+→로 단어의 끝으로 이동합니다. Shift를 함께
누르면 선택 범위가 늘어납니다. Ctrl+Backspace와 Ctrl+Delete로 같은 경계까지
지웁니다. 선택한 부분이 있으면 그 부분만 지웁니다. 조합된 글자와 이어진 이모지는
중간에서 나뉘지 않습니다.

Shift와 화살표 키로 글자를 선택하세요. Ctrl+C 또는 Ctrl+Insert로 복사하고,
Ctrl+X 또는 Shift+Delete로 잘라냅니다. 클립보드에서 복사 요청을 받지 않으면
원문과 선택 범위가 그대로 유지됩니다.

Ctrl+V나 Shift+Insert로 붙여넣기를 요청하면 클립보드 응답을 기다리는 동안에는
Enter를 눌러도 제출되지 않습니다. 붙여넣은 글자가 보이면 Enter를 다시 누르세요.
커서를 옮기거나 선택 범위를 바꾸거나 글을 편집하거나 한글 조합을 시작하면
붙여넣기가 취소됩니다. 입력란이 늦게 도착한 응답을 버릴 수 있도록 이벤트를 계속
전달하세요.

Ctrl+Z로 이전 글과 선택 범위를 복원합니다. Ctrl+Shift+Z 또는 Ctrl+Y를 누르면
다시 실행합니다. 커서를 옮기지 않고 1초 이내의 간격으로 연달아 입력한 글자는
한 번에 취소됩니다. 글자 조합 확정, 잘라내기, 붙여넣기와 Ctrl+U는 각각 한
단계입니다. 취소하거나 다시 실행할 때 클립보드에 재요청하지 않습니다.
붙여넣기 응답을 기다리는 동안 Ctrl+Z를 처음 누르면 그 요청만 취소합니다.
글자 조합 중에는 실행 취소와 다시 실행 모두 동작하지 않습니다.

메뉴 명령으로 연결할 때는 `ui.can_undo(field)`나 `ui.can_redo(field)`로
가능한지 확인한 뒤 `ui.undo(field)`나 `ui.redo(field)`를 호출하세요.
`Changed`일 때 모델을 갱신하세요. 붙여넣기 요청을 취소하면 `Handled`,
실행할 수 없으면 `Unhandled`를 돌려줍니다. 입력란마다 최대 32단계까지
저장합니다. 저장할 수 있는 글의 크기는 입력란 바이트 한도의 두 배와
4096바이트 중 더 큰 값입니다. `ui.set_value`에 성공하면 기록을 초기화합니다.

`ui.item(id, title)`로 행을 만듭니다. 한 목록 안에서 겹치지 않는 양의 ID를
쓰고, 선택된 행이 없으면 선택 ID로 0을 씁니다. `list`, `table`, `tree`와
`tabs`는 같은 항목 타입을 받습니다. 필요에 따라 `detail`, `trailing`과 `icon`을
채우세요. 트리에는 `level`과 `branch`도 씁니다. 목록과 표는 보이는 행만
그립니다. `ui.visible(view)`가 돌려주는 범위는 끝 인덱스를 제외합니다.
두 줄짜리 목록을 만들 때는 `ui.row_height`로 행 높이를 늘리세요.

**빌린 데이터의 수명에 주의하세요.** 행과 문자열은 다음 `ui.begin`까지 유효해야
합니다. 짧은 배열 리터럴은 `ui.items(h, [...])`로 현재 프레임에 행을 복사하세요.
탭은 자동으로 복사합니다. 임시 레이블은 `format(h.frame, ...)`으로 만들면
편리합니다. 붙여넣기 응답이 늦게 올 수 있으므로 호스트를 해제할 때까지 입력란을
유지합니다. 입력값을 다른 스레드에 보내거나 편집 뒤에도 쓰려면 먼저 복사하세요.

## 기존 이벤트 루프에 넣기

`gui.widgets as ui`와 함께 `gui as g`를 가져옵니다. [첫 프레임](window.md)처럼
창과 글꼴을 준비하고 [컨트롤과 입력](input.md)을 참고해 키보드와 텍스트 입력을
켭니다. `ui.host(Action, w, regular, bold, ui.dark())`로 호스트를 한 번 만드세요.

1. 단조 시계에서 읽은 밀리초 값으로 `ui.begin(h, now_ms)`를 호출한 뒤 트리를
   만듭니다. 뷰를 만들 때는 `ui.request_focus(h, id)`로, 배치한 뒤에는
   `ui.focus(h, id)`로 포커스를 옮길 수 있습니다.
2. 캔버스를 지우고 논리 좌표 `g.Rect`를 `ui.layout(h, root, bounds)`에 넘깁니다.
   성공 여부를 확인하세요. `ui.lookup(h, id)`로 다음 프레임 전까지 각 뷰의
   `bounds`와 `clip`을 읽을 수 있습니다.
3. 그리는 중인 프레임 안에서 `ui.paint(h)`를 호출합니다. 호출자 쪽 클립은
   유지됩니다. 앱이 직접 그릴 때는 `ui.custom(h, id, data, draw)`와
   `fn(*T, *g.Window, g.Rect) -> bool` 형식의 함수를 쓰세요. 그리는 동안
   `data`가 유효해야 합니다. `ui.picture`는 주어진 영역에 맞춰 이미지를 그립니다.
4. 모든 레이어를 그린 뒤 한 번만 표시합니다. 각 레이어에서 변경 영역을 보고할
   수 있다면 표시 전에 `ui.report_damage(h)`를 호출하고 다른 레이어의 변경도
   `g.damage`로 알리세요. 아무 영역도 지정하지 않으면 전체를 다시 그립니다.
   그림과 사용자 정의 뷰는 매번 바뀐 것으로 간주합니다. 픽셀이 바뀔 때마다 다른
   값을 넘길 수 있다면 `ui.version(view, token)`으로 불필요한 갱신을 줄입니다.
5. `ui.wait_ms(h)`와 다른 작업의 기한을 함께 확인합니다. 음수면 타이머가
   필요 없습니다. `ui.event(h, e)`가 `ui.Emit(action)`을 돌려주면 모델을
   갱신하고, `ui.Used`면 전달을 멈추고, `ui.Ignored`면 기존 처리를 이어 갑니다.
   `h.redraw`가 켜지거나 타이머, 창 크기, 앱 상태가 바뀌면 새로 그립니다.
   창 닫기와 화면 연결 오류는 호출자가 처리합니다.
6. 창을 닫기 전에 `ui.release(h)`를 호출하세요. 글꼴, 이미지, 입력란과 모델의
   수명은 앱이 관리합니다.

검색란 하나만 올릴 때는 `ui.edit(field, w, event)`와
`ui.draw_field(w, field, box, face, pixels, hint, focused, theme)`를 바로
사용하세요. 기존 배경 위에 그릴 때는 `theme.transparent`를 켭니다.
`Changed`는 확정된 입력값이 바뀌었다는 뜻입니다. 한글 조합 중에는 미리보기만
바뀝니다. 독립 검색란을 숨길 때 `ui.retire(field)`를 호출합니다. 이후 이벤트는
다른 입력 대상에 보내기 전에 `ui.late_input(field, event)`에 전달하세요.
참을 돌려주면 취소한 붙여넣기나 미완성 조합의 늦은 응답이므로 전달을 멈춥니다.
새 조합, 키 입력, 클릭 또는 포커스 복귀 후에는 새 입력을 받습니다. 호스트 안에서
컨트롤 사이를 이동할 때는 자동으로 처리됩니다. `h.last_edit` 또는 독립 입력란의
반환값을 확인해 잘못된 문자와 길이 제한을 안내할 수 있습니다.

화면 없이 입력란을 그리고 부모 프로세스가 클립보드를 관리한다면
`ui.edit_with_clipboard(field, event, send)`를 사용하세요. `comptime` 콜백으로
이름이 있는 함수나 인라인 람다를 넘깁니다. 콜백은
`ui.ClipboardRequest`를 받아 참이나 거짓을 돌려줍니다. 클립보드 단축키를
눌렀을 때만 호출됩니다. 콜백 안에서 입력란을 편집하거나 응답을 전달하지 마세요.

- `ui.CopyText(text)`를 받으면 선택한 UTF-8 바이트를 저장한 뒤 참을 돌려줍니다.
  입력란이 소유한 데이터이므로 잘라낼 때는 즉시 삭제될 수 있습니다.
- `ui.RequestPaste`를 받으면 나중에 `g.Clipboard(data, bytes)` 이벤트를 한 번
  보낼 수 있을 때만 참을 돌려줍니다. 요청을 받은 뒤 실패했다면
  `g.Clipboard(null, 0)`을 보내세요. 포커스나 선택 범위가 바뀌어도 응답은 전달해야 합니다.
- 요청을 거부하려면 거짓을 돌려주세요. 입력란은 원문을 유지하며
  `ui.PasteUnavailable`을 반환합니다.

클릭이나 단축키로 결과를 실행하기 전에 `ui.can_submit(field)`를 확인하세요.
글자를 조합하거나 붙여넣기 응답을 기다려 검색어가 바뀔 수 있으면 거짓을
돌려줍니다. 콜백과 지연 응답 예제는 [입력란 테스트](../../tests/field.jhp)를 참고하세요.

텍스트를 직접 그릴 때는 한 줄짜리 레이블을 측정한 뒤 `g.caret_x(&label, byte)`에
UTF-8 바이트 위치를 넘겨 논리 좌표의 x 값을 구합니다. 조합된 글리프 중간의 바이트는
다음 글리프 위치로 이동합니다. 아주 긴 줄은 원점을 캔버스 안에 두고
`g.text_scrolled(w, &label, x, y, offset, ink)`에 가로 스크롤 값을 따로 넘기세요.
`g.atlas_full(w)`가 참이면 다음에 캔버스를 지울 때 글리프 아틀라스를 새로 만듭니다.
위젯 호스트는 해당 프레임과 다음 프레임 전체를 갱신해 바뀌지 않은 뷰의 누락된
글리프도 다시 표시합니다.

## 프레임 살펴보기

F12를 누르면 포인터 아래 뷰의 테두리와 ID, 항목, 위치, 포커스를 확인할 수
있습니다. 주황색은 검사기를 열기 직전 프레임의 화면 변경 영역이고 보라색은
버퍼를 복구한 영역입니다. 시간과 바이트 수도 같은 프레임에서 가져옵니다.
민트색은 현재 위젯의 변경 영역입니다. 검사기를 열지 않아도 `ui.inspect(h, x, y)`와
`ui.changes(h)`로 뷰 정보와 논리 좌표의 변경 영역을 확인할 수 있습니다.

`ui.start`로 `ui.Tween`을 시작하고 뷰를 만들 때 `ui.animate(h, &tween)`으로
값을 읽습니다. `Linear`, `Smooth`, `EaseOut`과 `Spring` 중 하나를 선택하세요.
`ui.request_frame(h, delay_ms)`로 다음 갱신을 예약할 수 있습니다. 검사기를
연 채로 F11을 누르면 이 시계가 멈추고 F10을 누를 때마다 16 ms씩 진행합니다.
합성기가 자체 시계를 사용한다면 그 시각을 `ui.sample`과 `ui.retarget`에 넘깁니다.

`jihoop test routing/reorder changes/rows`는 화면 없이 실행됩니다.
`jihoop test widgets/pixels`는 Vulkan으로 부분 갱신과 전체 갱신 결과를 비교합니다.
`jihoop test apps/explorer apps/pointer`는 이웃한 jway 저장소에서 전용
헤드리스 화면을 띄워 실제 입력을 확인합니다.
