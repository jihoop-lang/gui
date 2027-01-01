# 화면 없이 풍경 그리기

Git과 [Jihoop 0.26.0](https://jihoop-lang.github.io/jihoop/#install) 이상을 준비하세요.
gui 저장소의 예제에는 glibc 2.34 이상과 Vulkan 1.1 드라이버가 필요합니다.
Mesa lavapipe로 소프트웨어 렌더링도 가능합니다.
`jihoop install gui`로 예제를 설치하려면 [풍경 예제 실행](window.md#풍경-예제-실행)을 참고하세요.

## 두 비트맵 비교

```sh
jihoop fetch
jihoop build --offline
out/hello --snapshot
```

`out/dark.bmp`와 `out/light.bmp`를 열어 빛에 따라 해안 열차의 풍경이 어떻게
달라지는지 비교합니다. Wayland 세션에서 `out/hello`를 실행하고 Tab으로
**Next scene**에 포커스를 옮긴 뒤 Enter를 누르면 등대가 보입니다. 창 크기를
바꿔 구도가 달라지는 모습도 확인해 보세요. 작은 예제는
`jihoop run examples/counter.jhp`로 실행합니다.

![화면 없이 렌더링한 어두운 테마의 풍경](@/hello.png)

[풍경 소스](@/landscape.jhp) · [창 소스](@/hello.jhp) · [카운터 소스](@/counter.jhp) · [문제 해결](troubleshooting.md)
