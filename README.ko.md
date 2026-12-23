# gui 0.1.0

[English](README.md) · [카운터 예제](examples/counter.jhp) · [풍경 예제](examples/hello.jhp)

Jihoop으로 만든 Linux 창과 2D 그리기 라이브러리입니다.
예제는 Wayland 또는 X11 창을 열고 Vulkan으로 그림을 그립니다.
배포본에 포함된 한글 TrueType 글꼴도 직접 읽어 배치하고 래스터화합니다.
프레임워크는 `std.ffi`로 `libvulkan.so.1`을 엽니다.
SDL, Pango, Cairo, FreeType, libwayland, Xlib 바인딩은 쓰지 않습니다.

![Jihoop의 Vulkan 파이프라인으로 그린 어두운 테마](examples/hello.png)

## 실행

`std.socket_stream`, `socket.receive_fds`와 `os_write_pipe`를 포함하는 작업 공간의 Jihoop
컴파일러와 라이브러리를 사용하세요. 실행에는 x86-64 또는 AArch64 Linux,
glibc 2.34 이상, Vulkan 1.1 드라이버가 필요합니다.
Mesa lavapipe 같은 소프트웨어 Vulkan 장치도 쓸 수 있습니다.
예제 실행에는 C 컴파일러, 셰이더 컴파일러, Vulkan SDK, 시스템 글꼴이 필요 없습니다.
키보드 배열을 반영하는 입력 기능과 해당 검사에는 `libxkbcommon.so.0`도 필요합니다.

`jpm install gui`로 풍경 예제와 글꼴을 설치하고 `gui`로 실행할 수 있습니다.
저장소에서 빌드와 테스트를 할 때는 [jbuild](https://github.com/jihoop-lang/jbuild)를 사용합니다.

```sh
jbuild build
out/hello
```

버튼을 클릭하거나 Tab, Shift+Tab, 방향키로 포커스를 옮긴 다음
Space 또는 Enter를 누르세요. Esc로 창을 닫습니다.
[밝은 테마](examples/light.png)와 세 가지 풍경 색상도 같은 그리기 함수로
만듭니다. 더 작은 [카운터 예제](examples/counter.jhp)는 저장소 루트에서
`jbuild run examples/counter.jhp`로 실행합니다.

- jbuild는 `../jihoop/out/jihoop`을 먼저 찾고 없으면 PATH에서 찾습니다.
  다른 컴파일러는 `JIHOOP` 환경 변수에 절대 경로로 지정하세요.
- 기본 설정은 Wayland를 먼저 시도합니다. `JIHOOP_GUI_BACKEND=wayland`
  또는 `JIHOOP_GUI_BACKEND=x11`로 선택할 수 있습니다.
  `JIHOOP_GUI_SHM=1`은 Wayland에서 공유 메모리를 사용합니다.
- `out/hello --snapshot`은 디스플레이 없이 같은 Vulkan 파이프라인으로
  현재 디렉터리의 `out/dark.bmp`와 `out/light.bmp`를 만듭니다.
  설치한 명령을 쓸 때는 `mkdir -p out`을 실행한 뒤 `gui --snapshot`을 실행하세요.
  예제는 저장소의 `out/` 옆에 있는 `assets/`나 현재 디렉터리의 `./assets`에서
  글꼴을 찾습니다. 글꼴을 옮기면 `JIHOOP_GUI_ASSETS`로 위치를 알려 주세요.

## 다른 패키지에서 사용하기

프로젝트에서 `jpm deps add gui`를 실행하거나 Jihoop으로 직접 추가하세요.

```sh
jihoop add gui git https://github.com/jihoop-lang/gui.git branch main
```

`jihoop.jihoop`과 `jihoop.lock`을 함께 커밋하고 `import gui as ui`로
[모듈](mod.jhp)을 가져옵니다. `ui.bundled_font`를 쓰면 프로그램의
`release.jbuild`에 `tree "@gui/assets" "assets"`를 추가하세요.
jbuild가 GitHub 릴리스와 jpm 소스 설치에 고정된 gui 커밋의 글꼴을 포함합니다.
개발용 빌드에서는 프로젝트 디렉터리에서
`export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`를 실행하세요.

`zeroed(ui.Window)`로 만든 창을 한 스레드에서 같은 주소에 보관하세요.
창을 열 때는 `ui.open(&w, title, width, height, argv + argc + 1)`을,
화면 없이 그릴 때는 `ui.offscreen(&w, width, height)`를 호출합니다.

1. `ui.load_font(&w, path)`로 글꼴을 엽니다. 0으로 초기화한 `ui.Label`에
   `ui.prepare(&w, &label, face, 18, "안녕하세요")`로 글자를 준비합니다.
   교체에 실패하면 기존 글자를 그대로 쓸 수 있습니다. 배율이 바뀌면
   `ui.measure`를 호출한 뒤 너비, 높이, 기준선을 읽으세요.
2. `ui.clear(&w, 0x11131f)`로 프레임을 시작합니다. `ui.rect`, `fill`,
   `rounded`, `stroke`, `line`, `text`, `button`으로 그릴 순서를 정합니다.
   `paint`는 두 RGBA 색, 선 두께, 가장자리의 부드러움을 담은 `Paint`를
   받습니다. `ui.gradient`와 `ui.solid`가 기본값을 채웁니다. 선 두께가
   0이면 안을 채웁니다. 좌표는 왼쪽 위를 원점으로 하는 논리 픽셀입니다.
3. `clip`과 `round_clip`으로 영역을 제한하고 `present` 전에 같은 횟수만큼
   `unclip`을 호출합니다. 둥근 조상 영역 하나를 포함해 최대 31단계까지
   중첩할 수 있습니다. 같은 영역의 연속된 도형은 인스턴싱으로 한 번에
   그립니다. `ui.capture`는 위에서 아래 순서로 BGRA 비트맵을 저장합니다.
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

## 키보드, 클립보드와 고정 폭 글자

- 창을 연 다음 `ui.enable_keyboard(&w)`를 호출하면 기본 `Key`, `Scan`
  이벤트 대신 키를 누르거나 반복할 때 `Stroke(code, mods)`를 받습니다.
  Wayland에서는 컴포지터의 XKB 키맵과 반복 속도를, X11에서는 서버의
  키 심볼을 사용합니다. 표시할 수 있는 문자는 유니코드 스칼라입니다.
  Backspace, Tab, Return, Escape는 8, 9, 13, 27을 사용합니다.
  이동 키와 `HANGUL`, `F1`부터 `F12`까지는 유니코드 범위보다 큰 값입니다.
  `mods`의 `SHIFT`, `CTRL`, `ALT`, `SUPER` 비트로 보조 키를 검사합니다.
- 데스크톱 입력기를 쓰려면 키보드를 활성화한 뒤 `ui.open`에 넘긴 환경으로
  `ui.enable_text_input(&w, entries, ui.PlainText)`를 호출합니다. 터미널은
  `ui.TerminalText`를 씁니다. 같은 창에서 텍스트와 터미널 사이에 포커스를
  옮길 때는 이 함수를 다시 호출해 입력 용도를 바꿀 수 있습니다.
  `ui.text_cursor(&w, ui.rect(x, y, width, height))`로
  커서 위치를 논리 픽셀 단위로 알립니다. Wayland는 `text-input-v3`를 씁니다.
  X11은 `XMODIFIERS`, GTK와 Qt 입력기 설정, X 서버에 등록된 입력기 순으로
  확인하고 Fcitx 5의 `libFcitx5GClient.so.2` 또는 IBus의 `libibus-1.0.so.5`를
  불러옵니다. 언어 전환은 데스크톱이 담당합니다. 입력기가 사용하지 않은
  키는 `Stroke`로 처리합니다. 입력기 연결에 실패한 경우도 마찬가지입니다.
- `Commit(data, bytes)`의 UTF-8은 한 번만 입력합니다.
  `Preedit(data, bytes, begin, end)`는 커서 위치에 임시로 표시합니다.
  커서와 선택 영역의 단위는 바이트입니다. 두 값이 모두 −1이면 커서를 숨기고
  문자열 길이가 0이면 조합 표시를 지웁니다. 다음 프레임에서도 사용할 문자열은
  다음 이벤트를 읽기 전에 복사합니다. 앱의 본문은 입력기에 보내지 않습니다.
- 왼쪽 버튼은 `Click`과 `Release`, 가운데와 오른쪽 버튼은 번호 2와 3으로
  `MouseButton(button, down, x, y)`를 보냅니다. `ui.modifiers(&w)`로
  현재 보조 키 상태를 읽습니다.
- `ui.copy_text(&w, data, bytes)`는 UTF-8을 창이 소유한 메모리에 복사합니다.
  Wayland에서는 입력 이벤트의 일련번호가 필요합니다. `ui.request_paste(&w)`로
  한 번에 한 건씩 붙여넣기를 요청합니다. 다음 요청 전에 `Clipboard(data, bytes)`를
  처리하세요. 데이터가 비어 있거나 받을 수 없으면 길이가 0일 수 있습니다.
  두 호출의 성공 여부를 확인하세요. 크기 제한은 `ui.CLIPBOARD_LIMIT`
  (262,016바이트)이고 X 서버의 요청 크기 제한도 적용됩니다.
- `ui.poll_with_fds(&w, milliseconds, &watches[0], n)`는 창 이벤트와
  `poll_fd`로 만든 `libjihoop.linux.PollFd` 항목을 최대 32개까지 함께
  기다립니다. `Wake(index, mask)`는 준비된 첫 항목의 인덱스와 Linux poll
  플래그를 전달합니다. 읽기, 쓰기, 연결 종료와 닫기는 호출자가 처리합니다.
- `ui.bundled_font(&w, entries, bold)`로 에셋 디렉터리에서 나눔고딕을 찾습니다.
  자주 바뀌는 글자 격자는 `ui.CellFont`의 `face`, 최대 두 개의 `fallback`,
  `pixels`를 설정하고 프레임 안에서 글자마다
  `ui.cell_text(&w, style, rect, data, bytes, rgb)`를 호출합니다.
  셀 경계를 넘어가는 부분은 자르고 입력 데이터는 보관하지 않습니다.
  [셀 렌더링 검사](tests/cells.jhp)에서 사용 예를 볼 수 있습니다.

## 한 프레임이 화면에 나오기까지

- [Vulkan](vulkan/mod.jhp) 코드가 그래픽 장치를 고르고 이미지, 버퍼와
  디스크립터를 할당한 뒤 프레임마다 명령을 기록하고 펜스로 완료를 확인합니다.
  [Jihoop 셰이더 코드](vulkan/shaders.jhp)가 인스턴스별 삼각형 스트립과
  둥근 사각형의 거리 함수로 가장자리를 부드럽게 그리는 SPIR-V를 생성합니다.
  글자 모양은 R8 아틀라스에서 읽습니다.
- [TrueType](font/mod.jhp) 코드는 `glyf` 윤곽선, 단순 및 합성 글리프,
  cmap 4와 12, 글자 폭과 기본 커닝 쌍을 읽습니다. 2차 곡선을 선분으로
  나누고 한 픽셀 높이마다 여덟 줄에서 감김 수가 0이 아닌 부분의 면적을
  구합니다. 2048×2048 아틀라스에 글꼴, 크기, 글리프별로 결과를 보관합니다.
  가득 차면 다음 프레임에 초기화하고 레이블은 사용 시 다시 배치합니다.
  셀에 임시 표시가 나올 수 있고 공간이 부족하면 레이블 준비가 실패할 수 있습니다.
  현대 한글 자모를 조합합니다. 복잡한 문자 조형, 양방향 조판, 힌팅,
  CFF와 텍스트 편집은 이 버전의 지원 범위 밖입니다.
- [Wayland](wayland/mod.jhp) 코드는 소켓으로 xdg-shell, 선택적 창 장식,
  소수 배율, 버퍼 반환을 처리합니다. 지원하는 환경에서는 Vulkan으로
  색 이미지를 선형 XR24 DMA-BUF에 복사합니다. Vulkan과 컴포지터가 한 행의
  간격을 똑같이 256바이트 배수로 올리고 화면에 표시할 너비는 그대로 유지합니다.
  컴포지터가 돌려주는 버퍼 두 개를 번갈아 씁니다. 가져오기나 할당이
  실패하면 매핑한 메모리로
  결과를 읽어 `wl_shm`으로 전달합니다.
- [X11](x11/mod.jhp) 코드는 로컬 유닉스 디스플레이에서 32비트 리틀 엔디언
  픽셀에 담긴 24비트 TrueColor를 지원합니다. Xauthority에서 인증 쿠키를
  읽고 MIT-SHM 1.2를 제공하는 서버에서는 이를 사용합니다. 그 외에는
  PutImage로 픽스맵에 행을 전송합니다. 양쪽 모두 창에 결과를 전달하는
  과정까지 직접 처리하며 Vulkan WSI 스왑체인은 사용하지 않습니다.
  현재 GPU 완료를 동기적으로 기다리며 크기는 장치 한도 안에서
  최대 8192×8192 장치 픽셀입니다.

나눔고딕 Regular와 Bold 원본은 [Google Fonts](https://github.com/google/fonts/tree/main/ofl/nanumgothic)에서
받았습니다. 저작권자는 NHN Corporation이며 [SIL Open Font License](assets/OFL.txt)를 따릅니다.

## 검증

[테스트 계획](build.jbuild)에 등록된 검사와 파일 위치는 `jbuild test --list`로 확인합니다.
`jbuild test --show unit/focus`로 준비 과정과 기대 결과를 읽은 뒤
`jbuild test unit/focus`로 한 항목을, `jbuild test unit`로 묶음을 실행하세요.

| 명령 | 검사하는 내용 |
| --- | --- |
| `jbuild test` | 입력 패킷, 포커스, 두 글꼴 읽기, 셰이더 재현성, 패키지 가져오기와 두 Linux 빌드. 디스플레이와 GPU 없이 실행됩니다. |
| `jbuild test input/strokes input/wake wayland/keyboard wayland/clipboard` | 로컬 소켓을 이용한 키맵, 키 반복, 파일 디스크립터와 클립보드 파이프 검사. |
| `jbuild test unit/text wayland/text input/purpose` | UTF-8 보관 기간과 글자 조합, 포커스, 입력 용도 및 커서 갱신 검사. |
| `jbuild test wayland/stride` | DMA-BUF 요청의 표시 너비와 행 간격 검사. |
| `jbuild test headless/shm` | 전용 jway 화면에서 실제 창을 두 스냅샷과 비교하고 포인터, 키보드, 이동과 크기 변경을 검사합니다. Vulkan, Jihoop Script와 이웃한 jway 저장소가 필요합니다. |
| `jbuild test headless/dma` | jway의 선택적 EGL 빌드로 같은 동작을 확인하고 크기를 바꾼 뒤에도 DMA-BUF를 쓰는지 검사합니다. |
| `jbuild test dmabuf/stride` | 창 크기를 바꿔 가며 이웃한 jway 저장소의 EGL 코드로 가져온 모든 픽셀 비교. 작업 공간의 Jihoop Script, EGL, GLES 2와 선형 DMA-BUF를 지원하는 GPU가 필요합니다. |
| `jbuild test selection/utf8` | jway 안에서 전용 Xwayland 서버를 띄워 두 X11 클라이언트와 클립보드 크기 제한을 검사합니다. |
| `jbuild test smoke` | 화면 없이 Vulkan으로 그린 픽셀, 일괄 그리기, 150% 배율과 픽셀 읽기. |
| `jbuild test snapshots` | 두 최적화 수준에서 두 테마의 이미지 재현성 비교. |
| `jbuild test display/wayland` | Wayland 연결. 공유 메모리는 `display/shm`, X11은 `display/x11`로 검사합니다. |
| `jbuild test shaders` | SPIRV-Tools의 `spirv-val`로 두 모듈 검사. |
| `jbuild test abi` | 설치된 C 헤더와 Vulkan 크기, 정렬, 필드 오프셋 비교. 이 검사에만 `cc`와 Vulkan 헤더가 필요합니다. |
| `jbuild test x11` | Xwayland에서 MIT-SHM을 켜고 끈 상태로 동일한 입력과 화면을 확인합니다. Script가 소켓 상대의 PID를 자식 프로세스와 대조하고 임시 Xauthority 파일을 씁니다. |

Khronos 검증 레이어를 설치하고 `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation`을
설정하면 `jbuild test smoke`에서 Vulkan 호출을 검사할 수 있습니다.
드라이버를 지정하려면 `VK_DRIVER_FILES`에 ICD JSON 파일 경로를 넣으세요.
