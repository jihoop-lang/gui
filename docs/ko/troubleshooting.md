# 문제 해결

## 스냅샷만 성공할 때

데스크톱 세션에서 `WAYLAND_DISPLAY`를 확인하세요. 상대 소켓 경로는 `XDG_RUNTIME_DIR` 기준입니다. `JIHOOP_GUI_SHM=1 out/hello`로 공유 메모리 출력을 시험하세요.

## 프로그램 이동 후 글꼴이 사라질 때

`JIHOOP_GUI_ASSETS`를 gui의 `assets` 디렉터리 절대 경로로 설정하세요. 번들 글꼴을 쓰는 앱은 `project.jhp`에 `pub fn resources() = [tree("@gui/assets", "assets")]`를 넣으세요.

[화면 없이 풍경 그리기](start.md) · [참고 문서](https://github.com/jihoop-lang/gui/blob/main/README.ko.md)
