# 빈 창에서 첫 프레임까지

![버튼 두 개가 있는 밝은 풍경](@/light.png)

## 경량 canvas 선택하기

글자와 이미지, 직접 그리기에는 `import gui as ui`를 씁니다.
배치와 컨트롤, 입력란이 필요하면 `import gui.widgets as widgets`를
추가하세요. 같은 창과 프레임을 공유합니다. jway 서버는 선택 사항입니다.

Vulkan과 Wayland만 필요하면
`jihoop add canvas git https://github.com/jihoop-lang/canvas.git branch main`으로
[canvas](https://github.com/jihoop-lang/canvas)를 추가하고
`import canvas as ui`를 쓰세요. 여러 패키지에서 canvas를 쓰면 같은 커밋으로
고정합니다. 이전에 `gui.vulkan`과 `gui.wayland`의 내부 모듈을 직접
가져왔다면 해당 경로의 첫 부분을 `canvas`로 바꾸세요.

## 풍경 예제 실행

Git과 [Jihoop 0.26.0](https://jihoop-lang.github.io/jihoop/#install) 이상을 준비하세요.
실행에는 x86-64 또는 AArch64 Linux,
glibc 2.34 이상, Vulkan 1.1 드라이버가 필요합니다.
Mesa lavapipe 같은 소프트웨어 Vulkan 장치도 쓸 수 있습니다.
예제 실행에는 C 컴파일러, 셰이더 컴파일러, Vulkan SDK, 시스템 글꼴이 필요 없습니다.
키보드 배열을 반영하는 입력 기능과 해당 검사에는 `libxkbcommon.so.0`도 필요합니다.

파일 탐색기와 풍경 예제, 글꼴을 함께 설치합니다.

```sh
jihoop install gui
gui --landscape
```

카탈로그로 설치하는 첫 명령은 `jihoop install https://github.com/jihoop-lang/gui.git --branch main`과 같습니다.
로컬 소스를 설치하려면 gui 저장소에서 `jihoop install .`을 실행하세요.

로컬에서 빌드할 때는 먼저 잠금 파일에 기록된 의존성을 가져온 뒤 오프라인으로 빌드합니다.
이웃 저장소가 있다면 첫 명령 대신
`jihoop fetch --locked --local canvas ../canvas --local compress ../compress --local image ../image --local tui ../tui`를 실행해도 됩니다.

```sh
jihoop fetch --locked
jihoop build --offline
out/hello
```

버튼을 클릭하거나 Tab, Shift+Tab, 방향키로 포커스를 옮긴 다음
Space 또는 Enter를 누르세요. Esc로 창을 닫습니다.
**Next scene**으로 해안 열차, 등대, 송전탑을 차례로 봅니다. **Daylight**와
**Night**로 같은 장면의 [낮](../../examples/light.png)과 [밤](../../examples/hello.png)을
오갈 수 있습니다. 하늘과 바다, 건물, 종이 질감까지 모두
[그리기 코드](../../examples/landscape.jhp)로 만듭니다.
더 작은 [카운터 예제](../../examples/counter.jhp)는 저장소 루트에서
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

## 내 프로젝트에서 그리기

프로젝트에서 `jihoop add gui`를 실행하면 `main` 브랜치의 커밋을 고정합니다.

`project.jhp`과 `jihoop.lock`을 함께 커밋하고 `import gui as ui`로
[모듈](../../mod.jhp)을 가져옵니다. 기본 제공 글꼴을 쓰면 프로그램의
`project.jhp`에 `pub fn resources() = [tree("@gui/assets", "assets")]`를 추가하세요.
`jihoop stage`와 `jihoop install`이 고정된 gui 커밋에서 글꼴을 복사합니다.
개발용 빌드에서는 프로젝트 디렉터리에서
`export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`를 실행하세요.

## 프레임 처리 순서

`zeroed(ui.Window)`로 만든 창을 한 스레드에서 같은 주소에 보관하세요.
창을 열 때는 `ui.open(&w, title, width, height, argv + argc + 1)`을,
화면 없이 그릴 때는 `ui.offscreen(&w, width, height)`를 호출합니다.

앱 실행기나 창 배치 규칙이 앱을 구별해야 한다면
`ui.open_app(&w, "org.example.notes", "메모", width, height, argv + argc + 1)`을
쓰세요. 데스크톱 파일 이름에서 `.desktop`을 뺀 값을 ID로 쓰면 첫 프레임부터
앱을 구별할 수 있습니다. 파일 탐색기는 `io.github.jihoop-lang.files`,
풍경 예제는 `io.github.jihoop-lang.gui.landscape`, 이미지 뷰어는
`io.github.jihoop-lang.image`를 사용합니다.

문서가 바뀌면 ID를 유지한 채 `ui.set_title(&w, "메모 — 여행")`으로
창 제목을 바꾸세요. 새 프레임을 그릴 필요는 없습니다. `ui.open`으로 연
창에서도 `ui.set_app_id(&w, id)`를 쓸 수 있습니다. 두 함수는 닫힌 창이나
화면 없이 그리는 창에서 `false`를 반환합니다. 문자열은 NUL을 포함하지 않는
4,000바이트 이내의 UTF-8이어야 하며, ID는 비워 둘 수 없습니다.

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
2. `ui.clear(&w, 0x191918)`로 프레임을 시작합니다. `ui.rect`, `fill`,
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
   인스턴싱으로 한 번에 그립니다. `ui.capture(&w, "frame.bmp")`는 위에서
   아래 순서로 BGRA 비트맵을 저장합니다. Canvas 단독 빌드와 같은 함수를
   사용합니다. `ui.capture_png(&w, "frame.png")`는
   알파를 미리 곱한 색을 원래 채널 값으로 환산해 같은 장치 해상도의 PNG를
   저장합니다. 두 함수 모두 확장자에 관계없이 지정한 형식을 사용합니다.
   캡처나 쓰기에 실패하거나 PNG가 64 MiB를 넘으면 `false`를 반환합니다.
   파일을 다 쓴 뒤에만 기존 파일을 교체합니다.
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
5. 불리언 반환값을 확인하세요. `Quit`은 창을 닫아 달라는 요청입니다.
   저장하지 않은 편집 내용을 어떻게 할지 묻고 사용자가 취소하면
   계속 그릴 수 있습니다. `Failed`는 디스플레이 오류를 뜻합니다.
   작업을 마치면 `ui.release`로
   레이블을 정리한 뒤 `ui.close(&w)`를 호출합니다. 글꼴, 아틀라스,
   GPU 메모리, 디스플레이 연결은 창이 관리합니다. 사용 중인 창이나
   레이블은 복사하지 마세요.
