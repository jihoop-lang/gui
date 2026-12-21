# gui 0.2.0

[English](README.md) · [카운터 예제](examples/counter.jhp) · [풍경 예제](examples/hello.jhp)

Jihoop 0.11.0으로 만든 Linux 창과 2D 그리기 라이브러리입니다.
예제는 Wayland 또는 X11 창을 열고 Vulkan으로 그림을 그립니다.
배포본에 포함된 한글 TrueType 글꼴도 직접 읽어 배치하고 래스터화합니다.
프레임워크가 `std.ffi`로 여는 라이브러리는 `libvulkan.so.1`입니다.
SDL, Pango, Cairo, FreeType, libwayland, Xlib 바인딩은 쓰지 않습니다.

![Jihoop의 Vulkan 파이프라인으로 그린 어두운 테마](examples/hello.png)

## 실행

x86-64 또는 AArch64 Linux에서 같은 버전의 Jihoop 컴파일러와 표준
라이브러리, glibc 2.34 이상, Vulkan 1.1 드라이버를 준비하세요.
Mesa lavapipe 같은 소프트웨어 Vulkan 장치도 쓸 수 있습니다.
예제 실행에는 C 컴파일러, 셰이더 컴파일러, Vulkan SDK, 시스템 글꼴이 필요 없습니다.

빌드와 테스트에 [jbuild](https://github.com/jihoop-lang/jbuild)를 사용합니다.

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
  예제는 저장소의 `out/` 옆에 있는 `assets/`나 현재 디렉터리의 `./assets`에서
  글꼴을 찾습니다. 글꼴을 옮기면 `JIHOOP_GUI_ASSETS`로 위치를 알려 주세요.

## 다른 패키지에서 사용하기

이웃 패키지에서 `jihoop add gui path ../gui`를 실행하고 `import gui as ui`로
가져오세요. 예제는 같은 [진입점](mod.jhp)을 상대 경로로 가져옵니다.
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

## 한 프레임이 화면에 나오기까지

- [Vulkan](vulkan/mod.jhp) 코드가 그래픽 장치를 고르고 이미지, 버퍼와
  디스크립터를 할당한 뒤 프레임마다 명령을 기록하고 펜스로 완료를 확인합니다.
  [Jihoop 셰이더 코드](vulkan/shaders.jhp)가 인스턴스별 삼각형 스트립과
  둥근 사각형의 거리 함수로 가장자리를 부드럽게 그리는 SPIR-V를 생성합니다.
  글자 모양은 R8 아틀라스에서 읽습니다.
- [TrueType](font/mod.jhp) 코드는 `glyf` 윤곽선, 단순 및 합성 글리프,
  cmap 4와 12, 글자 폭과 기본 커닝 쌍을 읽습니다. 2차 곡선을 선분으로
  나누고 한 픽셀 높이마다 여덟 줄에서 감김 수가 0이 아닌 부분의 면적을
  구합니다. 2048×2048 아틀라스에는 창이 살아 있는 동안 글꼴, 크기,
  글리프별로 결과를 보관합니다. 가득 차면 새 글자 준비가 실패합니다.
  현대 한글 자모를 조합합니다. 복잡한 문자 조형, 양방향 조판, 힌팅,
  CFF, 입력기 조합과 텍스트 편집은 이 버전의 지원 범위 밖입니다.
- [Wayland](wayland/mod.jhp) 코드는 소켓으로 xdg-shell, 선택적 창 장식,
  소수 배율, 버퍼 반환을 처리합니다. 지원하는 환경에서는 Vulkan으로
  색 이미지를 선형 XR24 DMA-BUF에 복사합니다. 컴포지터가 돌려주는
  버퍼 두 개를 번갈아 씁니다. 가져오기나 할당이 실패하면 매핑한 메모리로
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
| `jbuild test smoke` | 화면 없이 Vulkan으로 그린 픽셀, 일괄 그리기, 150% 배율과 픽셀 읽기. |
| `jbuild test snapshots` | 두 최적화 수준에서 두 테마의 이미지 재현성 비교. |
| `jbuild test display/wayland` | Wayland 연결. 공유 메모리는 `display/shm`, X11은 `display/x11`로 검사합니다. |
| `jbuild test shaders` | SPIRV-Tools의 `spirv-val`로 두 모듈 검사. |
| `jbuild test abi` | 설치된 C 헤더와 Vulkan 크기, 정렬, 필드 오프셋 비교. 이 검사에만 `cc`와 Vulkan 헤더가 필요합니다. |
| `jbuild test x11` | MIT-SHM을 켜고 끈 별도 Xvfb 서버에서 입력, 크기 변경과 화면 비교. Xvfb, xdotool, xwd, ImageMagick을 씁니다. |

Khronos 검증 레이어를 설치하고 `VK_INSTANCE_LAYERS=VK_LAYER_KHRONOS_validation`을
설정하면 `jbuild test smoke`에서 Vulkan 호출을 검사할 수 있습니다.
드라이버를 지정하려면 `VK_DRIVER_FILES`에 ICD JSON 파일 경로를 넣으세요.
