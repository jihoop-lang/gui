# gui 2.0.0

[사용 설명서](https://jihoop-lang.github.io/gui/ko/) · [English](README.md) · [위젯](docs/ko/widgets.md) · [카운터](examples/actions.jhp) · [파일 탐색기](examples/explorer.jhp)

Jihoop으로 Wayland 앱을 만듭니다. 행과 열, 목록과 대화상자로 화면을
구성하고 각 컨트롤에 고유한 ID를 지정하세요. 앱은 합 타입으로 정의한
동작을 받아 처리합니다. `gui.widgets.run`으로 창을 열거나 이미 그리는
프레임에 `Host`를 넣을 수 있습니다.

[테마와 스킨](docs/ko/themes.md)에서 앱별 배치와 컨트롤의 모양, 글꼴, 아이콘, 움직임을
설정할 수 있습니다. 공통 설정은 `GUI_THEME`으로, 앱마다 다른 설정은
`JEM_THEME`, `JTERM_THEME`, `JWC_THEME`으로 선택합니다.
`gui --check-theme`으로 설정을 검사하고 탐색기에서는 `--theme`으로 선택한 뒤
**Shift+F5**로 다시 읽습니다.

**2.0으로 이전하기** · `widgets.Theme` 필드를 직접 나열한 코드는 `widgets.dark()`나
`widgets.light()`로 초기화한 뒤 원하는 필드를 바꾸세요. [API 변경 사항](docs/ko/themes.md)을 확인하세요.

![폴더 목록과 미리보기를 함께 표시한 Jihoop Files](examples/explorer.png)

[라이트 테마](examples/explorer-light.png) · `gui --files --light`

**파일 탐색기 사용하기.** **Ctrl+L**로 경로를 편집하고 **Ctrl+F**로 폴더를
검색하세요. **Alt+←**나 **Alt+→**로 이전에 열었던 폴더로 돌아가면 검색어와
선택 항목도 복원됩니다. **F12**로 프레임을 검사하고 **F1**로 단축키를 확인합니다.
`gui --pick PATH`로 실행하면 선택한 파일의 경로를 표준 출력에 씁니다.

**기본 글꼴.** 위젯은 Jihoop Gori, 텍스트 미리보기는 Jihoop Gori Mono를
씁니다. 코드를 업데이트할 때 [assets 디렉터리](assets/) 전체를 함께
바꾸세요. `JIHOOP_GUI_ASSETS`를 직접 지정한 경우에도 마찬가지입니다.
버튼과 레이블, 목록에 [공통 아이콘](docs/ko/widgets.md#아이콘-추가)을
쓸 수 있습니다. 1.0에서 업데이트할 때 `widgets.Icon`의 각 경우를 직접 처리한다면
`widgets.Symbol(icon)`도 추가하세요.

## 실행

Git과 [Jihoop main](https://github.com/jihoop-lang/jihoop/tree/main)을 준비하세요.
실행에는 x86-64 또는 AArch64 Linux,
glibc 2.34 이상, Vulkan 1.1 드라이버가 필요합니다.
Mesa lavapipe 같은 소프트웨어 Vulkan 장치도 쓸 수 있습니다.
예제 실행에는 C 컴파일러, 셰이더 컴파일러, Vulkan SDK, 시스템 글꼴이 필요 없습니다.
키보드 배열을 반영하는 입력 기능과 해당 검사에는 `libxkbcommon.so.0`도 필요합니다.

파일 탐색기와 풍경 예제, 글꼴을 함께 설치합니다.

```sh
jihoop install gui
jihoop tool run gui
```

카탈로그로 설치하는 첫 명령은 `jihoop install https://github.com/jihoop-lang/gui.git --branch main`과 같습니다.
로컬 소스를 설치하려면 gui 저장소에서 `jihoop install .`을 실행하세요.

로컬에서 빌드할 때는 먼저 각 의존성의 `main` 브랜치를 가져온 뒤 오프라인으로 빌드합니다.
이웃 저장소가 있다면 첫 명령 대신
`jihoop fetch --local canvas ../canvas --local compress ../compress --local image ../image --local tui ../tui`를 실행해도 됩니다.

```sh
jihoop fetch
jihoop build --offline
out/gui
```

`out/gui --files --snapshot out/files.png examples`로 파일 탐색기를 화면 없이
그려 PNG로 저장합니다. 비트맵으로 저장하려면 `out/files.bmp`를 쓰세요. 두 형식
모두 프레임을 다 쓴 뒤에 기존 스냅샷을 교체합니다.
`out/gui --landscape`로 풍경을 연 뒤 버튼을 클릭하거나 Tab, Shift+Tab, 방향키로 포커스를 옮긴 다음
Space 또는 Enter를 누르세요. Esc로 창을 닫습니다.
**Next scene**으로 해안 열차, 등대, 송전탑을 차례로 봅니다. **Daylight**와
**Night**로 같은 장면의 [낮](examples/light.png)과 [밤](examples/hello.png)을
오갈 수 있습니다. 하늘과 바다, 건물, 종이 질감까지 모두
[그리기 코드](examples/landscape.jhp)로 만듭니다.
더 작은 [카운터 예제](examples/counter.jhp)는 저장소 루트에서
`jihoop run examples/counter.jhp`로 실행합니다.

- `jihoop build --list`로 파일 탐색기, 풍경, 카운터, 이미지 뷰어 대상 목록을 확인하세요.
  `jihoop ci --offline`은 두 최적화 수준에서 기본 검사를 실행합니다.
- 창을 열려면 Wayland 컴포지터가 필요합니다. `WAYLAND_DISPLAY`의 기본값은
  `wayland-0`입니다. 상대 경로는 `XDG_RUNTIME_DIR`에서 찾습니다.
  `JIHOOP_GUI_SHM=1`로 공유 메모리 출력을 강제할 수 있습니다.
- `out/hello --snapshot`은 디스플레이 없이 같은 Vulkan 파이프라인으로
  현재 디렉터리의 `out/dark.bmp`와 `out/light.bmp`를 만듭니다.
  설치한 명령을 쓸 때는 `mkdir -p out`을 실행한 뒤 `gui --snapshot`을 실행하세요.
  예제는 저장소의 `out/` 옆에 있는 `assets/`나 현재 디렉터리의 `./assets`에서
  글꼴을 찾습니다. 글꼴을 옮기면 `JIHOOP_GUI_ASSETS`로 위치를 알려 주세요.

## 경량 canvas 선택하기

글자와 이미지, 직접 그리기에는 `import gui as ui`를 씁니다.
배치와 컨트롤, 입력란이 필요하면 `import gui.widgets as widgets`를
추가하세요. 같은 창과 프레임을 공유합니다. jway 서버는 선택 사항입니다.

Vulkan과 Wayland만 필요하면
`jihoop add canvas git https://github.com/jihoop-lang/canvas.git branch main`으로
[canvas](https://github.com/jihoop-lang/canvas)를 추가하고
`import canvas as ui`를 쓰세요. 여러 패키지에서 canvas를 쓰면 같은 URL과 브랜치를
지정하세요. 이전에 `gui.vulkan`과 `gui.wayland`의 내부 모듈을 직접
가져왔다면 해당 경로의 첫 부분을 `canvas`로 바꾸세요.

GUI와 `main`의 Canvas는 모두 `ui.capture(&w, "frame.bmp")`를
제공합니다. 어느 쪽에서나 위에서 아래로 같은 BGRA 픽셀을 저장합니다. 알파를
곱하기 전의 색이 필요하면 GUI의 `ui.capture_png(&w, "frame.png")`를 쓰세요.

## 다른 패키지에서 사용하기

프로젝트에서 `jihoop add gui`를 실행하면 `main` 브랜치를 사용합니다.

`project.jhp`를 커밋하고 `import gui as ui`로
[모듈](mod.jhp)을 가져옵니다. 기본 제공 글꼴을 쓰면 프로그램의
`project.jhp`에 `pub fn resources() = [tree("@gui/assets", "assets")]`를 추가하세요.
`jihoop stage`와 `jihoop install`이 캐시된 gui 소스에서 글꼴을 복사합니다.
개발용 빌드에서는 프로젝트 디렉터리에서
`export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`를 실행하세요.

`zeroed(ui.Window)`로 만든 창을 한 스레드에서 같은 주소에 보관하세요.
창을 열 때는 `ui.open(&w, title, width, height, argv + argc + 1)`을,
화면 없이 그릴 때는 `ui.offscreen(&w, width, height)`를 호출합니다.

배경을 투명하게 만들려면 `ui.clear_alpha(&w, 0, 0.0)`로 프레임을 시작하세요.
배경에 색을 입히려면 일반 RGB 색과 0부터 1 사이의 불투명도를 넘깁니다.
글자와 도형은 각각의 불투명도를 유지합니다. `ui.read_pixels`는 알파를 미리 곱한
BGRA8을 반환합니다. `jihoop run --offline examples/transparency.jhp`로
[예제 창](examples/transparency.jhp)을 열어 다른 앱 위에 놓아 보세요.
클릭이나 Space로 다섯 단계를 순환하고 좌우 방향키로 한 단계씩 조정합니다.
Esc를 누르면 닫힙니다.

일부만 갱신하려면 `ui.clear` 뒤에 이전 위치와 새 위치 각각에 대해
`ui.damage(&w, box)`를 호출합니다. 장면 전체를 그리는 명령을 보낸 다음
프레임을 제출하세요. 변경 영역을 지정하지 않으면 전체를 갱신합니다.
제출이 성공하면 `ui.visible_damage(&w)`에서 앱의 변경 영역을 버퍼 픽셀로
확인할 수 있습니다. `ui.buffer_repair(&w)`에는 이번 버퍼가 놓친 이전 변경까지
포함됩니다. 새 버퍼는 작은 변경에도 전체를 그릴 수 있습니다. `ui.stats(&w)`는
렌더링한 픽셀 수, 업로드와 복사 바이트 수, 경과 시간(ns)을 알려 줍니다.

1. `ui.load_font(&w, path)`로 글꼴을 엽니다. 0으로 초기화한 `ui.Label`에
   `ui.prepare(&w, &label, face, 18, "안녕하세요")`로 글자를 준비합니다.
   교체에 실패하면 기존 글자를 그대로 쓸 수 있습니다. 배율이 바뀌면
   `ui.measure`를 호출한 뒤 너비, 높이, 기준선을 읽으세요.
   좁은 공간에 한 줄을 표시하려면 측정한 레이블을
   `ui.ellipsize(arena, &label, width)`에 넘기세요. 문자 묶음을 유지하면서
   폭에 맞게 줄이고 필요한 경우 끝에 말줄임표를 붙여 아레나에 저장합니다.
   말줄임표도 들어갈 공간이 없으면 빈 문자열을 반환합니다.
2. `ui.clear(&w, 0x171922)`로 프레임을 시작합니다. `ui.rect`, `fill`,
   `rounded`, `stroke`, `line`, `text`, `button`으로 그릴 순서를 정합니다.
   `import gui.design as d`와 `import gui.icons as icons`를 추가하면
   `icons.draw(&w, icons.Search, box, d.TEXT)`로 검색 아이콘을 그릴 수 있습니다.
   논리 픽셀 16칸 크기의 아이콘을 사각형 한가운데 놓고 경계에서 자릅니다.
   `paint`는 두 RGBA 색, 선 두께, 가장자리의 부드러움을 담은 `Paint`를
   받습니다. `ui.gradient`와 `ui.solid`가 기본값을 채웁니다. 선 두께가
   0이면 안을 채웁니다. 좌표는 왼쪽 위를 원점으로 하는 논리 픽셀입니다.
3. `clip`과 `round_clip`으로 영역을 제한하고 `present` 전에 같은 횟수만큼
   `unclip`을 호출합니다. 둥근 조상 영역 하나를 포함해 최대 31단계까지
   중첩할 수 있습니다. 클립, 텍스처와 원본 범위가 같은 연속된 도형은
   인스턴싱으로 한 번에 그립니다. `ui.capture`는 위에서 아래 순서로 BGRA 비트맵을 저장합니다.
   `ui.read_pixels`로 빌린 장치 픽셀은 다시 그리거나 크기를 바꾸거나 창을
   닫을 때까지 유효합니다.
4. 프레임 사이에 `ui.wait`로 기다립니다. 시간 제한이 필요하면
   `ui.poll(&w, milliseconds)`를 씁니다. `Redraw`가 오면 바뀐 크기를 읽습니다.
   `ui.input(&state, &bounds[0], n, event)`는 사각형 순서에 따라 0으로
   초기화한 `ui.Controls`를 갱신하고 실행한 컨트롤의 번호 또는 −1을 돌려줍니다.
   포커스 이동, 키 입력, 마우스가 올라온 상태와 같은 컨트롤에서 눌렀다
   떼는 동작을 처리합니다. 누르는 순간만 확인할 때는 `activated`를 씁니다.
   `Key`는 제어 키, `Scan`은 그 밖의 evdev 키 변화를 나타냅니다.
   `Scroll`의 단위는 1/256 픽셀입니다.
5. 불리언 반환값과 `Quit`, `Failed` 이벤트를 확인하세요. `ui.release`로
   레이블을 정리한 뒤 `ui.close(&w)`를 호출합니다. 글꼴, 아틀라스,
   GPU 메모리, 디스플레이 연결은 창이 관리합니다. 사용 중인 창이나
   레이블은 복사하지 마세요.

## 이미지 표시하기

저장소 루트에서 `jihoop run examples/image.jhp`를 실행하면 포함된 PNG가
열립니다. 다른 파일을 열려면 `jihoop run examples/image.jhp -- photo.jpg`로
경로를 넘기세요. 스페이스로 전체 보기와 가운데를 잘라 창에 채우기를
전환하고 Esc로 닫습니다.

독립 [image 패키지](https://github.com/jihoop-lang/image)가 PNG, JPEG, BMP,
QOI, GIF와 무손실 WebP를 Jihoop으로 읽습니다. 시스템 이미지 코덱을 설치할
필요가 없습니다. 뷰어는 움직이는 GIF를 프레임당 최소 10밀리초 간격으로
재생합니다. `jihoop run examples/image.jhp -- tests/data/first.gif`로 확인하세요.
**Enter**로 일시 정지하거나 재생을 이어 가세요. **오른쪽 방향키**를 누르면
한 프레임 앞으로 이동한 뒤 멈춥니다. 같은 프레임을 보면서 화면 채우기 모드를
전환하거나 창 크기를 바꿀 수 있습니다.

Jihoop Files와 이미지 뷰어는 JPEG, PNG, 무손실 WebP의 EXIF 방향을 먼저
적용한 뒤 사진을 창에 맞추거나 자릅니다. 예를 들어 가로로 저장한 사진에
90도 회전 정보가 있으면 세로로 표시합니다.

`ui.load_image`는 저장된 방향 그대로 첫 프레임만 반환합니다.
창을 연 뒤 이미지를 한 번 읽고 다시 그릴 때마다 같은 핸들을 사용하세요.

```jihoop
let img = ui.load_image(&w, "photo.png")
if img.width == 0 { return 1 }
let ok = ui.clear(&w, 0x171922) &&
         ui.image(&w, img, ui.rect(20, 20, 400, 300)) && ui.present(&w)
ui.free_image(&w, img)
if !ok { return 2 }
```

- `ui.image_rgba(&w, width, height, data, bytes)`는 왼쪽 위부터 행 단위로
  빈틈없이 저장한 RGBA8 데이터를 복사합니다. RGB에 알파를 미리 곱하지
  마세요. `bytes`는 최소 `width * height * 4`입니다. 코덱 없이 쓸 수 있습니다.
- 두 로더 모두 원본 픽셀 크기를 담은 `ui.Image`를 반환합니다. 실패하면
  너비와 높이가 0입니다. 파일은 최대 64 MiB, 각 변은 장치 한도 안에서
  1~8192픽셀까지 지원합니다.
- `ui.image`는 논리 픽셀로 지정한 대상 사각형에 맞춰 이미지를 늘리거나 줄입니다.
  `ui.image_region(&w, img, src, dst)`는 **원본 픽셀** 단위로 지정한
  `src`만 잘라 `dst`에 그립니다. 원본 범위 안의 비어 있지 않은 사각형을
  지정하세요. 선형 보간할 때도 그 안쪽 픽셀만 사용합니다.
- `ui.image_cover(&w, img, dst)`는 비율을 유지하며 대상 영역을 가득 채웁니다.
  원본 픽셀보다 작은 단위까지 계산해 중심을 기준으로 양쪽을 고르게 자릅니다.
  썸네일이나 뷰어의 화면 채우기에 쓰세요. 세 함수 모두 그리는 순서와
  `clip`, `round_clip`을 따릅니다.
- 핸들은 이미지를 만든 창에서만 유효합니다. `ui.free_image`로 해제하면
  복사본도 무효가 됩니다. 이미 그리도록 등록한 내용은 다음 `clear`까지
  유지됩니다. 창을 닫으면 남은 이미지를 모두 해제합니다.

`ui.fit_image(width, height, box)`는 비율을 유지하면서
이미지를 영역 가운데에 맞춥니다. 재생 방법은 [뷰어](examples/image.jhp)를
참고하세요. 0으로 초기화한 `ui.Playback`의 `sequence`에
`image.open_oriented(path, max_pixels)`나
`image.open_bytes_oriented(data, bytes, max_pixels)`의 결과를 넣으면 재생기가
시퀀스를 소유합니다. 기본 픽셀 한도는 `image.MAX_PIXELS`입니다.
저장된 방향을 유지하려면 `image.open(path)`나
`image.open_bytes(data, bytes, max_pixels)`를 사용하세요. `player.current`를 그리기 전에 단조 시계의 밀리초 값으로
`ui.play_frame(&w, &player, now)`를 호출합니다. `ui.frame_wait(&player, now)`는
다음 프레임까지 남은 밀리초를 반환합니다. 바로 그릴 때는 0, 정지 이미지는
−1입니다. 숨겨진 동안에는 호출을 건너뛰어도 됩니다. 다음 프레임을 표시하지
못하면 `ui.play_frame`은 false를 반환하며 재생을 멈춥니다. 마지막으로 표시한
이미지는 `player.current`로 다시 그릴 수 있습니다. 뷰어는 경고를 출력한 뒤에도
마지막 이미지를 보여 줍니다. 자르기와 크기 변경을 계속할 수 있고, 창을 닫으면
종료 코드 3을 반환합니다. 창을 닫기 전에
`ui.free_playback(&w, &player)`로 정리하세요. `jihoop test images/player`로
화면 없이 프레임 시간과 텍스처 재사용을 확인할 수 있습니다.

## BGRA 프레임 갱신하기

canvas와 gui에서 모두 `var img = zeroed(ui.Image)`로 시작합니다.
`ui.upload_bgra(&w, &img, width, height, data, bytes)`에는 위에서 아래로
빈칸 없이 저장한 BGRA8을 넘기세요. 각 색상 채널에는 이미 알파를 곱한
상태여야 합니다. 호출이 끝나면 입력을 재사용할 수 있습니다.

크기가 같으면 텍스처를 갱신하고, 크기가 바뀌면 새 이미지로 교체합니다.
이전 핸들, 다른 창의 핸들, 아직 프레임에 쓰이는 핸들은 거부합니다.
`ui.clear` 다음에 갱신하고 그 뒤에 그리세요. `ui.blit(&w, img, dst)`는
정수 배율로 축소할 때 왼쪽 위 픽셀부터 샘플링합니다. 예를 들어 너비를
절반으로 줄이면 0, 2, 4번째 열을 읽습니다. `ui.free_image(&w, img)`로 해제하세요.

## 키보드, 클립보드와 고정 폭 글자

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
  [셀 렌더링 검사](tests/cells.jhp)에서 사용 예를 볼 수 있습니다.

## 한 프레임이 화면에 나오기까지

- [Vulkan](https://github.com/jihoop-lang/canvas/blob/main/vulkan/mod.jhp) 코드가 그래픽 장치를 고르고 이미지, 버퍼와
  디스크립터를 할당한 뒤 프레임마다 명령을 기록하고 펜스로 완료를 확인합니다.
  [Jihoop 셰이더 코드](https://github.com/jihoop-lang/canvas/blob/main/vulkan/shaders.jhp)가 인스턴스별 삼각형 스트립과
  둥근 사각형의 거리 함수로 가장자리를 부드럽게 그리는 SPIR-V를 생성합니다.
  흰색 글자 마스크와 컬러 이모지는 알파를 미리 곱한 BGRA 아틀라스에서 읽습니다.
- [TrueType](font/mod.jhp) 코드는 `glyf` 윤곽선, 단순 및 합성 글리프,
  cmap 4와 12, 글자 폭과 기본 커닝 쌍을 읽습니다. cmap 14에서 VS15에 대응하는
  윤곽선을 찾아 `✅︎` 안의 체크 표시처럼 단색으로도 구분할 부분을 살립니다. 2차 곡선을 선분으로
  나누고 한 픽셀 높이마다 여덟 줄에서 감김 수가 0이 아닌 부분의 면적을
  구합니다. 2048×2048 아틀라스에 글꼴, 크기, 글리프별로 결과를 보관합니다.
  가득 차면 다음 프레임에 초기화하고 레이블은 사용 시 다시 배치합니다.
  셀에 임시 표시가 나올 수 있고 공간이 부족하면 레이블 준비가 실패할 수 있습니다.
  레이블과 셀은 현대 한글 자모와 라틴 문자에 붙은 악센트를 조합합니다.
  두 경우 모두 GSUB으로 이모지 조합 전체를 찾고 첫 번째 CPAL 팔레트로
  COLR v0 레이어를 그립니다. 장치 픽셀 기준 32픽셀 이하의 이모지는
  두 배 크기로 레이어를 합친 뒤 원래 크기로 줄입니다.
  복잡한 문자 조형, 양방향 조판, 힌팅,
  CFF는 이 버전의 지원 범위 밖입니다.
- [Wayland](https://github.com/jihoop-lang/canvas/blob/main/wayland/mod.jhp) 코드는 소켓으로 xdg-shell, 선택적 창 장식,
  소수 배율, 버퍼 반환을 처리합니다. 지원하는 환경에서는 드라이버가 정한
  행 간격으로 선형 XR24 DMA-BUF에 직접 그립니다. 선형 이미지에 직접
  그릴 수 없으면 GPU가 행 간격을 256바이트 단위로 맞춘 버퍼에 복사합니다.
  컴포지터가 돌려주는 버퍼 두 개를 번갈아 씁니다. 가져오기나 할당이
  실패하면 매핑한 메모리로 결과를 읽어 `wl_shm`으로 전달합니다.
  Vulkan WSI 스왑체인 없이 버퍼를 컴포지터에 직접 제출합니다.
  현재 GPU 완료를 동기적으로 기다리며 크기는 장치 한도 안에서
  최대 8192×8192 장치 픽셀입니다.

앱에 포함된 [Jihoop Gori](https://github.com/jihoop-lang/fonts) 본문 글꼴 여섯 종과 이모지 글꼴은
[SIL Open Font License 1.1](assets/OFL.txt)을 따릅니다.

## 검증

[기본 검사](tests/main.jhp)와 [선택 검사](tests/optional.jhp)에 등록된 검사와 파일 위치는 `jihoop test --list`로 확인합니다.
`jihoop test --show unit/focus`로 준비 과정과 기대 결과를 읽은 뒤
`jihoop test unit/focus`로 한 항목을, `jihoop test unit`로 묶음을 실행하세요.

| 명령 | 검사하는 내용 |
| --- | --- |
| `jihoop test` | 배치, 입력 전달, 편집, 파일 불러오기, 기본 제공 글꼴, 패키지 가져오기와 두 Linux 빌드. 디스플레이와 GPU 없이 실행됩니다. |
| `jihoop test smoke/bgra widgets apps` | BGRA 갱신과 위젯 픽셀, 전용 jway 세션에서의 앱 조작 검사. |
| `jihoop test smoke/typography smoke/arrow` | 배율 100%, 125%, 200%에서 한글과 영문 혼용, 연산자 합자와 커서 위치 검사. |
| `jihoop -C ../canvas test input/raw input/wake wayland/keyboard wayland/strokes wayland/clipboard` | 로컬 소켓을 이용한 키맵, 키 반복, 파일 디스크립터와 클립보드 파이프 검사. |
| `jihoop -C ../canvas test queue/text wayland/text` | UTF-8 보관 기간과 글자 조합, 포커스, 입력 용도 및 커서 갱신 검사. |
| `jihoop -C ../canvas test wayland/stride` | DMA-BUF 요청의 표시 너비와 행 간격 검사. |
| `jihoop test dmabuf/image dmabuf/alpha` | 한 선형 할당에 렌더링하고 두 번째 Vulkan 장치에서 XR24와 AR24로 읽어 봅니다. 호환 GPU가 필요합니다. |
| `jihoop test dmabuf/device` | `JIHOOP_GUI_DRM_NODE`(기본값 `/dev/dri/renderD128`)에 연결된 Vulkan GPU를 선택하고 fd를 닫은 뒤 렌더링합니다. |
| `jihoop test headless/shm` | 전용 jway 화면에서 실제 창을 두 스냅샷과 비교하고 포인터, 키보드, 이동과 크기 변경을 검사합니다. Vulkan과 이웃한 jway 저장소가 필요합니다. |
| `jihoop test headless/alpha` | 전용 jway 화면에서 카운터 위에 불투명도 예제를 띄워 키보드와 포인터 입력, 크기 변경에 따라 합성한 픽셀을 비교합니다. |
| `jihoop test headless/dma` | jway의 선택적 EGL 빌드로 같은 동작을 확인하고 크기를 바꾼 뒤에도 DMA-BUF를 쓰는지 검사합니다. |
| `jihoop test dmabuf/stride` | 창 크기를 바꿔 가며 이웃한 jway 저장소의 EGL 코드로 가져온 모든 픽셀 비교. EGL, GLES 2와 선형 DMA-BUF를 지원하는 GPU가 필요합니다. |
| `jihoop test selection/utf8` | 전용 jway 화면의 두 Wayland 창에서 한글과 256 KiB 선택 영역을 서로 복사합니다. Vulkan과 이웃한 jway 저장소가 필요합니다. |
| `jihoop -C ../image test decoder/invalid codecs` | 이웃 image 저장소에서 파일 및 메모리 디코딩 확인. |
| `jihoop test images` | Vulkan으로 RGBA, 크기 조절, 자르기, 수명과 파일 픽셀 검사. |
| `jihoop test viewer/playback` | jway에서 자르기와 창 크기를 바꾸며 GIF 프레임을 비교합니다. Vulkan과 이웃한 jway 저장소가 필요합니다. |
| `jihoop test viewer/inspect viewer/late_error` | jway에서 GIF 일시 정지와 한 프레임 이동을 검사하고 디코딩 오류 뒤에도 마지막 이미지가 유지되는지 확인합니다. |
| `jihoop test viewer/resize` | jway에서 PNG를 열고 창 크기와 자르기 모드를 바꿔 검사합니다. Vulkan과 이웃한 jway 저장소가 필요합니다. |
| `jihoop test smoke` | 화면 없이 Vulkan으로 그린 픽셀, 일괄 그리기, 150% 배율과 픽셀 읽기. |
| `jihoop test theme skins effects` | 설정 검사, 하위 트리 스킨, 변형, 드래그와 비트맵 검사. |
| `jihoop test appearance` | Vulkan에서 그리기 규칙, 테마 교체와 리소스 수명 검사. |
| `jihoop test apps/theme_reload` | 전용 jway 세션에서 탐색기의 테마 교체와 오류 복구 검사. |
| `jihoop test snapshots` | 두 테마의 재현성, PNG와 BMP 픽셀 일치, 투명도와 파일 교체를 확인합니다. |
| `jihoop test display/wayland` | Wayland 연결. 공유 메모리는 `display/shm`으로 검사합니다. |
| `jihoop -C ../canvas test shaders` | SPIRV-Tools의 `spirv-val`로 두 모듈 검사. |
| `jihoop -C ../canvas test abi` | 설치된 C 헤더와 Vulkan 크기, 정렬, 필드 오프셋 비교. 이 검사에만 `cc`와 Vulkan 헤더가 필요합니다. |

Khronos 검증 레이어를 설치하고 `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation`을
설정하면 `jihoop test smoke`에서 Vulkan 호출을 검사할 수 있습니다.
드라이버를 지정하려면 `VK_DRIVER_FILES`에 ICD JSON 파일 경로를 넣으세요.
