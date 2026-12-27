# 화면 없이 풍경 그리기

[Jihoop main 브랜치](https://github.com/jihoop-lang/jihoop/tree/main)에서 빌드한 컴파일러와
Git을 준비하세요. 프로젝트 작업은 `v0.19.0` 태그 이후에 추가됐습니다. gui 저장소에서
glibc 2.34 이상과 Vulkan 1.1 드라이버를 사용하세요. Mesa lavapipe로 소프트웨어 렌더링도 가능합니다.
`jihoop install gui`로 예제를 설치하려면 [풍경 예제 실행](window.md#풍경-예제-실행)을 참고하세요.

## 두 비트맵 비교

```sh
jihoop fetch
jihoop build --offline
out/hello --snapshot
```

`out/dark.bmp`와 `out/light.bmp`를 확인하세요. Wayland 세션에서 `out/hello`를 실행하고 Tab으로 이동한 뒤 Enter를 누르세요. 작은 예제는 `jihoop run examples/counter.jhp`로 실행합니다.

![화면 없이 렌더링한 어두운 테마의 풍경](@/hello.png)

[풍경 소스](@/hello.jhp) · [카운터 소스](@/counter.jhp) · [문제 해결](troubleshooting.md)
