# gui

Jihoop으로 Wayland 창을 열고 Vulkan으로 도형과 한글, 이미지를 그리세요.

- [풍경 그리기](start.md)
- [예제 보기](#예제)

## 가이드

- [첫 프레임](window.md) ![](@/jihoop/board.svg) 창을 열고 순서대로 도형을 그립니다. 화면 없이 비트맵으로 저장할 수도 있습니다.
- [컨트롤과 입력](input.md) ![](@/jihoop/typewriter.svg) Tab으로 포커스를 옮기고 한글 조합과 클립보드 이벤트를 처리합니다.
- [이미지 뷰어](images.md) ![](@/jihoop/picture.svg) 이미지 비율을 유지하며 창에 맞추고 다음 GIF 프레임을 표시할 때를 정합니다.

## 예제

같은 풍경을 두 가지 테마로 비교하고, 작은 카운터 예제로 입력을 받아 보세요.

### 어두운 풍경

![gui로 그린 어두운 테마의 풍경](@/hello.png)

스냅샷 명령으로 이 화면을 `out/dark.bmp`에 저장합니다. [시작하기 →](start.md)

### 밝은 풍경

![밝은 테마와 버튼 두 개](@/light.png)

포커스한 버튼으로 테마를 바꾸거나 `out/light.bmp`를 확인합니다. [첫 프레임 →](window.md)

### 카운터

```sh
jihoop fetch
jbuild run examples/counter.jhp
```

Wayland 세션에서 gui 저장소로 이동해 실행합니다. [컨트롤과 입력 →](input.md)

## 참고 자료

- [문제 해결](troubleshooting.md) 화면 소켓, 공유 메모리와 글꼴 경로를 확인합니다.
- [image](https://jihoop-lang.github.io/image/ko/) 정지 이미지와 GIF를 메모리에서 읽습니다.
- [jway](https://jihoop-lang.github.io/jway/ko/) 전용 화면에서 창 동작을 검사합니다.
- [GitHub ↗](https://github.com/jihoop-lang/gui) gui 소스 코드와 예제, 테스트 계획을 살펴보세요.
