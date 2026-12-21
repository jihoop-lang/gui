# gui 0.1.0

[English](README.md) · [예제 코드](examples/hello.jhp)

Jihoop으로 만든 리눅스용 단일 창 GUI 라이브러리입니다. SDL3를 통해 Vulkan
장치를 요청하고 선택된 드라이버를 확인합니다. SDL GPU 렌더러가 사각형과
텍스처를 그립니다. Pango와 Cairo가 CPU에서 UTF-8 텍스트의 글자 모양과 위치를
결정해 한 번 그려 놓으면 GPU에 올라간 레이블 텍스처를 계속 재사용합니다.

![어두운 테마의 한글 인사말](examples/hello.png)

## 실행

Jihoop 0.10.0과 같은 버전의 표준 라이브러리, glibc 2.34 이상, SDL 3.4 이상,
PangoCairo, Vulkan 드라이버, Wayland 또는 X11 화면이 필요합니다. 예제의
한글 글꼴은 Noto Sans CJK KR입니다. C 빌드 도구는 필요 없습니다.
`./dev`는 이웃 저장소의 컴파일러나 PATH에 있는 명령을 사용합니다.
다른 빌드를 쓰려면 `JIHOOP`에 절대 경로를 지정하세요.

```sh
./dev
out/hello
```

버튼을 클릭하거나 Space를 누르면 테마가 바뀝니다. 창 크기를 바꾸면 내용이
다시 가운데에 놓입니다. Esc를 누르거나 창을 닫으면 종료합니다.

## 다른 프로젝트에서 사용하기

이웃 프로젝트에서 `jihoop add gui path ../gui`를 실행하고 `import gui`로
가져옵니다. 예제에서는 같은 [패키지 진입점](mod.jhp)을 상대 경로로 가져옵니다.

- `gui.Window`를 0으로 초기화한 뒤 `gui.open(&w, title, width, height, false)`로
  창을 엽니다. 메인 스레드에서 창 하나를 고정된 주소에 유지하세요.
  마지막 인자를 true로 바꾸면 테스트용으로 창을 숨깁니다.
- 0으로 초기화한 `gui.Label`에 `gui.prepare(&w, &label, font, text)`로 텍스트를
  준비합니다. 글꼴은 `Noto Sans CJK KR Bold 24px` 같은 Pango 형식입니다.
  레이블 교체에 실패하면 기존 텍스처를 유지합니다.
- `clear`, `fill`, `rounded`, `clip`, `unclip`, `text`로 그리고 `present`로 표시합니다.
  색은 불투명한 0xRRGGBB 값입니다. 좌표는 왼쪽 위 기준의 정수 픽셀입니다.
  `contains`는 오른쪽과 아래쪽 경계를 포함하지 않습니다.
- `gui.button`으로 그린 `gui.Button`을 `gui.activated`로 검사합니다. 영역 안에서
  왼쪽 클릭을 하면 동작합니다. 앱이 포커스를 지정하면 Space와 Enter에도 반응합니다.
- `gui.wait(&w)`는 다시 그리기 요청, 키 입력, 왼쪽 클릭, 종료, 오류 중 하나가
  발생할 때까지 대기합니다. 다시 그릴 때 창 크기를 읽고 단축키는 앱에서 처리합니다.
- 각 호출의 성공 여부를 확인하세요. `gui.close(&w)` 전에 레이블마다
  `gui.release(&label)`을 한 번 호출하세요. 사용 중인 핸들을 복사하지 마세요.

현재 키 입력을 처리하며 IME 조합, 위젯 트리, 자동 레이아웃, 글리프 아틀라스는
지원하지 않습니다. 스왑체인과 셰이더는 SDL이 관리합니다.

## 검증

`./dev test`는 화면 없이 두 최적화 수준에서 검사하고 AArch64로 교차 빌드합니다.
`./dev smoke`에는 화면과 Vulkan이 필요합니다. 숨겨진 창에서 크기 변경과 SDL
입력 이벤트를 재현하고 `out/dark.bmp`와 `out/light.bmp`에 화면을 저장합니다.
