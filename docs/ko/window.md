# 빈 창에서 첫 프레임까지

![버튼 두 개가 있는 밝은 풍경](@/light.png)

## 경량 canvas 선택하기

컴포지터처럼 창, 도형, 텍스처만 필요한 프로그램은 현재 소스의
[canvas](../../canvas/mod.jhp) 디렉터리만 가져와 쓸 수 있습니다.
`jihoop add canvas path ../gui/canvas`를 실행하고
`import canvas as ui`로 불러오세요. 다른 Jihoop 패키지나 리소스가 필요 없습니다.
글꼴 캐시를 만들지 않고 단색 그리기에 흰 픽셀 하나만 씁니다.

글자, 이모지, 버튼, 이미지 파일과 GIF 재생은 전체 gui에서 지원합니다.
같은 import를 유지하려면 경로만 `../gui`로 바꾸고 `jihoop fetch`를 실행하세요.
기존 `import gui as ui`도 그대로 지원합니다. 독립 `canvas` 패키지는
`v0.5.0`부터 제공합니다.

## 풍경 예제 실행

[Jihoop main 브랜치](https://github.com/jihoop-lang/jihoop/tree/main)에서 빌드한 컴파일러와
Git을 준비하세요. 카탈로그와 프로젝트 작업은 `v0.19.0` 태그 이후에 추가됐습니다.
실행에는 x86-64 또는 AArch64 Linux,
glibc 2.34 이상, Vulkan 1.1 드라이버가 필요합니다.
Mesa lavapipe 같은 소프트웨어 Vulkan 장치도 쓸 수 있습니다.
예제 실행에는 C 컴파일러, 셰이더 컴파일러, Vulkan SDK, 시스템 글꼴이 필요 없습니다.
키보드 배열을 반영하는 입력 기능과 해당 검사에는 `libxkbcommon.so.0`도 필요합니다.

다음 명령으로 풍경 예제와 글꼴을 설치하고 Wayland에서 실행하세요.

```sh
jihoop install gui
jihoop tool run gui
```

카탈로그로 설치하는 첫 명령은 `jihoop install https://github.com/jihoop-lang/gui.git --branch main`과 같습니다.
로컬 소스를 설치하려면 gui 저장소에서 `jihoop install .`을 실행하세요.

로컬에서 빌드할 때는 먼저 잠금 파일에 기록된 의존성을 가져온 뒤 오프라인으로 빌드합니다.
이웃 저장소가 있다면 첫 명령 대신
`jihoop fetch --local compress ../compress --local image ../image`를 실행해도 됩니다.

```sh
jihoop fetch
jihoop build --offline
out/hello
```

버튼을 클릭하거나 Tab, Shift+Tab, 방향키로 포커스를 옮긴 다음
Space 또는 Enter를 누르세요. Esc로 창을 닫습니다.
[밝은 테마](../../examples/light.png)와 세 가지 풍경 색상도 같은 그리기 함수로
만듭니다. 더 작은 [카운터 예제](../../examples/counter.jhp)는 저장소 루트에서
`jihoop run examples/counter.jhp`로 실행합니다.

- `jihoop build --list`로 풍경, 카운터, 이미지 뷰어 대상 목록을 확인하세요.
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
출시된 `v0.5.1` 태그를 쓰려면 대신 다음 명령을 실행하세요.

```sh
jihoop add gui git https://github.com/jihoop-lang/gui.git tag v0.5.1
```

`project.jhp`과 `jihoop.lock`을 함께 커밋하고 `import gui as ui`로
[모듈](../../mod.jhp)을 가져옵니다. `ui.bundled_font`를 쓰면 프로그램의
`project.jhp`에 `pub fn resources() = [tree("@gui/assets", "assets")]`를 추가하세요.
`jihoop stage`와 `jihoop install`이 고정된 gui 커밋에서 글꼴을 복사합니다.
개발용 빌드에서는 프로젝트 디렉터리에서
`export JIHOOP_GUI_ASSETS="$(jihoop path gui)/assets"`를 실행하세요.

## 프레임 처리 순서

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
5. 불리언 반환값을 확인하세요. `Quit`은 창을 닫아 달라는 요청입니다.
   저장하지 않은 편집 내용을 어떻게 할지 묻고 사용자가 취소하면
   계속 그릴 수 있습니다. `Failed`는 디스플레이 오류를 뜻합니다.
   작업을 마치면 `ui.release`로
   레이블을 정리한 뒤 `ui.close(&w)`를 호출합니다. 글꼴, 아틀라스,
   GPU 메모리, 디스플레이 연결은 창이 관리합니다. 사용 중인 창이나
   레이블은 복사하지 마세요.
