# 화면 없이 풍경 그리기

gui 저장소에서 Jihoop, jbuild, glibc 2.34 이상과 Vulkan 1.1 드라이버를 준비하세요. Mesa lavapipe로 소프트웨어 렌더링도 가능합니다.

```sh
jihoop fetch
jbuild build
out/hello --snapshot
```

`out/dark.bmp`와 `out/light.bmp`를 확인하세요. Wayland 세션에서 `out/hello`를 실행하고 Tab으로 이동한 뒤 Enter를 누르세요. 작은 예제는 `jbuild run examples/counter.jhp`로 실행합니다.

[문제 해결](troubleshooting.md)
