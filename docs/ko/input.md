# 포커스, 키보드와 클립보드

gui 저장소에서 `jihoop run examples/counter.jhp`를 실행하세요. Enter로 **Add**를 누르면 0이 1이 됩니다. Tab으로 **Subtract**로 이동하고 Enter를 누르면 다시 0이 됩니다. Esc로 창을 닫습니다.

## 버튼 처리

프레임이 바뀌어도 처음에 0으로 초기화한 `ui.Controls`를 유지하세요. 사각형 배열 순서가 Tab 이동 순서입니다. 그리기와 입력에 같은 사각형을 씁니다. [카운터](../../examples/counter.jhp)에서 다음과 같이 처리합니다.

```jihoop
let choice = ui.input(&state, &bounds[0], 2, event)
if choice == 0 { n -= 1 }
if choice == 1 { n += 1 }
```

## 입력 받기와 글자 그리기

- 다른 Wayland 클라이언트로 물리 키를 전달하려면 창을 연 직후
  `ui.enable_raw_keyboard(&w)`를 호출하세요. 제어 키도 누를 때와 뗄 때
  모두 `Scan(code, down)`으로 옵니다. `ui.enable_keyboard`와 동시에
  사용할 수 없습니다.
- 창을 연 다음 `ui.enable_keyboard(&w)`를 호출하면 기본 `Key`, `Scan`
  이벤트 대신 키를 누르거나 반복할 때 `Stroke(code, mods)`를 받습니다.
  Wayland 컴포지터가 XKB 키맵과 반복 속도를 제공합니다.
  표시할 수 있는 문자는 유니코드 스칼라입니다.
  Backspace, Tab, Return, Escape는 8, 9, 13, 27을 사용합니다.
  이동 키와 `HANGUL`, `F1`부터 `F12`까지는 유니코드 범위보다 큰 값입니다.
  `mods`의 `SHIFT`, `CTRL`, `ALT`, `SUPER` 비트로 보조 키를 검사합니다.
- 키보드를 활성화한 뒤 `ui.enable_text_input(&w, ui.PlainText)`를 호출하면
  컴포지터의 `text-input-v3`로 데스크톱 입력기를 사용합니다. 터미널은
  `ui.TerminalText`를 씁니다. 같은 창에서 텍스트와 터미널 사이에 포커스를
  옮길 때는 이 함수를 다시 호출해 입력 용도를 바꾸세요.
  `ui.text_cursor(&w, ui.rect(x, y, width, height))`로 커서 위치를 논리 픽셀
  단위로 알립니다. 언어 전환은 데스크톱이 담당합니다. 입력기가 사용하지 않은
  키는 `Stroke`로 처리합니다. 입력기 연결에 실패한 경우도 마찬가지입니다.
- `Commit(data, bytes)`의 UTF-8은 한 번만 입력합니다.
  `Preedit(data, bytes, begin, end)`는 커서 위치에 임시로 표시합니다.
  커서와 선택 영역의 단위는 바이트입니다. 두 값이 모두 −1이면 커서를 숨기고
  문자열 길이가 0이면 조합 표시를 지웁니다. 다음 프레임에서도 사용할 문자열은
  다음 이벤트를 읽기 전에 복사합니다. 앱의 본문은 입력기에 보내지 않습니다.

## 마우스와 클립보드

- 왼쪽 버튼은 `Click`과 `Release`, 가운데와 오른쪽 버튼은 번호 2와 3으로
  `MouseButton(button, down, x, y)`를 보냅니다. `ui.modifiers(&w)`로
  현재 보조 키 상태를 읽습니다.
- Ctrl+휠로 확대·축소하려면 창 영역마다 0으로 초기화한 `ui.ZoomScroll`을
  두세요. 키보드를 활성화한 뒤 일반 스크롤을 처리하기 전에
  `ui.zoom_scroll(&w, &zoom, event)`를 호출합니다. 참을 반환하면
  `zoom.steps`만큼 배율을 바꾸고 해당 이벤트 처리를 마칩니다. 위로
  굴리면 양수, 아래로 굴리면 음수입니다. 작은 움직임을 모으는 동안은
  0일 수 있습니다. 논리 픽셀 10개가 한 단계이며 한 번에 최대 여덟 단계까지
  바뀝니다. `Leave`와 `Focus(false)`도 전달하면 남은 움직임을 지웁니다.
- `ui.copy_text(&w, data, bytes)`는 UTF-8을 창이 소유한 메모리에 복사합니다.
  Wayland에서는 입력 이벤트의 일련번호가 필요합니다. `ui.request_paste(&w)`로
  한 번에 한 건씩 붙여넣기를 요청합니다. 다음 요청 전에 `Clipboard(data, bytes)`를
  처리하세요. 데이터가 비어 있거나 받을 수 없으면 길이가 0일 수 있습니다.
  두 호출의 성공 여부를 확인하세요. 크기 제한은 `ui.CLIPBOARD_LIMIT`
  (256 KiB)입니다.

## 대기와 셀 렌더링

- `ui.poll_with_fds(&w, milliseconds, &watches[0], n)`는 창 이벤트와
  `poll_fd`로 만든 `libjihoop.linux.PollFd` 항목을 최대 32개까지 함께
  기다립니다. `Wake(index, mask)`는 준비된 첫 항목의 인덱스와 Linux poll
  플래그를 전달합니다. 읽기, 쓰기, 연결 종료와 닫기는 호출자가 처리합니다.
- `ui.interface_font(&w, entries, bold)`는 Jihoop Gori Regular 또는 Bold를
  불러옵니다. `ui.bundled_font`도 같은 글꼴을 돌려줍니다. `ui.mono_font(&w,
  entries, bold, italic)`는 Jihoop Gori Mono 네 가지 중 하나를 불러옵니다.
  모두 한글과 라틴 문자를 담았습니다. 같은 창에서는 `ui.close`를 호출할
  때까지 글꼴을 공유합니다. 해당 파일이 없으면 `null`을 반환합니다.
- 모노체의 한글 한 글자는 영문 두 칸을 차지합니다. 레이블에서 `!=`, `->`,
  `<-`, `<=`, `==`, `=>`, `>=`, `|>`는 이어 그리며 글자 사이에도 커서를
  놓을 수 있습니다. 두 글자의 전체 폭을 유지하는 단순한 OpenType 합자를
  지원합니다. 셀마다 따로 그릴 때는 이웃한 글자를 합치지 않습니다.
- 자주 바뀌는 글자 격자는 `ui.CellFont`의 `face`, 최대 두 개의 `fallback`,
  `pixels`를 설정하고 프레임 안에서 글자마다
  `ui.cell_text(&w, style, rect, data, bytes, rgb)`를 호출합니다.
  셀 경계를 넘어가는 부분은 자르고 입력 데이터는 보관하지 않습니다.
- `ui.emoji_fallback(&w)`를 한 번 호출하면 셀과 레이블, 입력란에서
  Gori Emoji를 사용합니다. 기본 반환값은 `null`입니다. 👩🏽‍🔬 같은 조합형
  이모지는 Gori Mono에서 영문 두 칸을 차지하며 커서가 한 번에 지나갑니다.
  텍스트 선택자(VS15)를 붙이면 본문 글꼴을 먼저 사용합니다.
  `☀️`처럼 이모지 선택자(VS16)를 붙이면 컬러로 표시합니다.
  사용자 설정을 반영하려면 처음에
  `style.fallback[1] = ui.enable_emoji(&w, entries)`를 사용하세요.
  더 많은 이모지가 필요하면 `JIHOOP_GUI_EMOJI_FONT`에 TrueType 윤곽선 글꼴
  경로를 지정하거나 `JIHOOP_GUI_SYSTEM_EMOJI=1`로 PangoCairo를 켤 수 있습니다.
  `jihoop test emoji/clusters emoji/labels`로 셀과 레이블의 표시 결과를 확인하세요.
  [셀 렌더링 검사](../../tests/cells.jhp)에서 사용 예를 볼 수 있습니다.
