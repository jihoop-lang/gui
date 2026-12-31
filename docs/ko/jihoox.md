# Jihoox 창에 그리기

포그라운드 앱은 화면에 직접 그립니다. 같은 실행 파일을 JWC 안에서
창으로도 열 수 있습니다. 두 경우 모두 CPU 이미지와 고리 글꼴, Jihoox
입력을 사용합니다. Wayland와 Vulkan, 호스트 글꼴은 필요 없습니다.

## 시스템 정보 빌드하기

Jihoop 0.30.0 이상과 [Jihoox](https://github.com/jihoop-lang/jihoox)를
준비하세요. SDK에 `window.direct`가 포함된 버전이 필요합니다.
GUI와 Jihoox를 같은 상위 디렉터리에 두고 GUI에서 실행하세요.

```sh
jihoop fetch --locked
jihoop test --offline cpu info
jihoop -C ../jihoox build sdk --offline
JIHOOP_LIB="$PWD/../jihoox/out/sdk/lib" jihoop build info --offline -O3
```

`info` 대상은 `--static-safety`로 인덱스를 검사하고 `out/info`를 만듭니다.
게스트 이미지에서 프로그램을 `/bin/info`에, 글꼴과 라이선스 `OFL.txt`를
`/assets/gui`에 넣으세요. 필수 글꼴은 `JihoopGori-Regular.ttf`,
`JihoopGori-Bold.ttf`, `JihoopGoriMono-Regular.ttf`입니다.
고정 폭 굵은 글꼴도 쓰려면 `JihoopGoriMono-Bold.ttf`를 함께 넣으세요.

`jihoox>` 프롬프트에서 `jihoox.launch("/bin/info", ["--ko"])`를 입력하면
한국어로, `jihoox.run("/bin/info")`를 입력하면 영어로 시작합니다.
앱은 1초마다 현재 상태를 읽습니다. 관리 메모리는 커널 할당기가 관리하는
페이지를 합산하므로 전체 용량이 설치 메모리보다 작을 수 있습니다.

| 동작 | 키보드 | 마우스 |
| --- | --- | --- |
| 개요와 장치 전환 | Tab, ←, → | 탭 선택 |
| 작은 창에서 스크롤 | ↑, ↓, Page Up, Page Down, Home, End | 휠 |
| 측정 일시정지 및 재개 | Space | 상태 선택 |
| 일시정지 중에도 한 번 새로 고침 | R | |
| 언어와 창 제목 변경 | L | 언어 선택 |
| 닫기 | Esc | JWC 닫기 버튼 |

## 글자 그리기

프로젝트 의존성에 `gui`를 추가하고 다음 예제를 `hello.jhp`로 저장하세요.
위 SDK 경로로 `JIHOOP_LIB`를 지정한 뒤
`jihoop build --offline --target jihoox -O3 hello.jhp -o out/hello`를 실행하세요.

```jihoop
import gui.jihoox as g

fn main() -> i64 {
    var w = zeroed(g.Window)
    if !g.open(&w, "Hello") { return 1 }
    defer g.close(&w)
    var f = zeroed(g.Fonts)
    if !g.load(&f, "/assets/gui") { return 2 }
    defer g.unload(&f)
    var redraw = true
    while true {
        if redraw {
            let s = &w.surface
            if !g.clear(s, 0x101921) ||
                !g.text(s, &f, g.BOLD, 22, 20, 18, 0x82e6c4, "안녕하세요, Jihoox!") ||
                !g.present(&w) { return 3 }
        }
        var e = zeroed(g.Event)
        if g.next(&w, &e, -1) < 0 { return 4 }
        if e.kind == g.CLOSE || (e.kind == g.KEY && e.key == g.ESCAPE) { return 0 }
        redraw = e.kind == g.RESIZE
    }
    0
}
```

창과 글꼴은 한 스레드에서 계속 유지하세요. `RESIZE`를 받으면 픽셀
저장소가 바뀝니다. `w.surface`에서 새 크기를 읽으세요. `FOCUS`는
`e.key`로 활성 상태를 알립니다. `KEY`는 단축키용 키 코드와 조합 키를
담습니다. 입력 문자가 있으면 별도의 유니코드 스칼라 값도 전달합니다.
`POINTER`는 좌표와 버튼, 휠 이동량을 제공합니다.

## 배치와 그리기 공유하기

호스트에서 미리 보거나 컴포지터를 만들려면 `gui.cpu`를 가져오세요.
대상 SDK 없이 같은 `Surface`와 글꼴 함수를 사용합니다.
`offscreen(&s, width, height)`로 버퍼를 만들고 `defer release(&s)`를
등록하세요. 이미 쓸 수 있는 워드 배열이 있다면 `init`으로 빌릴 수
있습니다. 행 간격은 픽셀 단위입니다.

한 줄을 그릴 때는 `REGULAR`, `BOLD`, `MONO`, `MONO_BOLD` 중 하나와
1~128픽셀 사이의 크기를 고르세요. `text`는 행의 왼쪽 위 좌표를 받습니다.
`measure`, `line_height`, `baseline`은 픽셀 단위 거리를 반환합니다.
`caret`은 UTF-8 바이트 위치가 글자 묶음 안에 있으면 묶음의 시작점에
커서를 놓습니다. `hit`은 행 시작점에서 잰 x 좌표를 바이트 경계로
바꿉니다. 탭은 공백 네 칸마다 정렬되며 한글 음절은 고정 폭 두 칸을 씁니다.

새 프레임은 `clear`로 시작하세요. 장면 전체를 그린 뒤 `present` 직전에
바뀐 사각형마다 `damage`를 호출합니다. 생략하면 화면 전체를 보냅니다.
시스템 정보는 수치가 바뀐 막대나 카드만 보냅니다. 첫 프레임과 크기를
조절한 직후에는 항상 전체를 보냅니다.
