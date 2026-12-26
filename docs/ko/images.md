# 이미지 불러오기와 GIF 재생

저장소 루트에서 `jbuild run examples/image.jhp`를 실행하면 포함된 PNG가
열립니다. 다른 파일을 열려면 `jbuild run examples/image.jhp -- photo.jpg`로
경로를 넘기세요. 스페이스로 전체 보기와 가운데를 잘라 창에 채우기를
전환하고 Esc로 닫습니다.

독립 [image 패키지](https://jihoop-lang.github.io/image/ko/)가 PNG, JPEG, BMP,
QOI, GIF와 무손실 WebP를 Jihoop으로 읽습니다. 시스템 이미지 코덱을 설치할
필요가 없습니다. 뷰어는 움직이는 GIF를 프레임당 최소 10밀리초 간격으로
재생합니다. `jbuild run examples/image.jhp -- tests/data/first.gif`로 확인하세요.
`ui.load_image`는 첫 프레임만 반환합니다.
창을 연 뒤 이미지를 한 번 읽고 다시 그릴 때마다 같은 핸들을 사용하세요.

## 정지 이미지 그리기

```jihoop
let img = ui.load_image(&w, "photo.png")
if img.width == 0 { return 1 }
let ok = ui.clear(&w, 0x11131f) &&
         ui.image(&w, img, ui.rect(20, 20, 400, 300)) && ui.present(&w)
ui.free_image(&w, img)
if !ok { return 2 }
```

- `ui.image_rgba(&w, width, height, data, bytes)`는 왼쪽 위부터 행 단위로
  빈틈없이 저장한 RGBA8 데이터를 복사합니다. RGB에 알파를 미리 곱하지
  마세요. `bytes`는 최소 `width * height * 4`입니다. 코덱 없이 쓸 수 있습니다.
- 두 로더 모두 원본 픽셀 크기를 담은 `ui.Image`를 반환합니다. 실패하면
  너비와 높이가 0입니다. 파일은 최대 64 MiB, 각 변은 장치 한도 안에서
  1~8192픽셀까지 지원합니다.
- `ui.image`는 논리 픽셀로 지정한 대상 사각형에 맞춰 이미지를 늘리거나 줄입니다.
  `ui.image_region(&w, img, src, dst)`는 **원본 픽셀** 단위로 지정한
  `src`만 잘라 `dst`에 그립니다. 원본 범위 안의 비어 있지 않은 사각형을
  지정하세요. 선형 보간할 때도 그 안쪽 픽셀만 사용합니다. 두 함수 모두
  그리는 순서와 `clip`, `round_clip`을 따릅니다.
- 핸들은 이미지를 만든 창에서만 유효합니다. `ui.free_image`로 해제하면
  복사본도 무효가 됩니다. 이미 그리도록 등록한 내용은 다음 `clear`까지
  유지됩니다. 창을 닫으면 남은 이미지를 모두 해제합니다.

## BGRA 프레임 갱신하기

canvas와 gui에서 모두 `var img = zeroed(ui.Image)`로 시작합니다.
`ui.upload_bgra(&w, &img, width, height, data, bytes)`에는 위에서 아래로
빈칸 없이 저장한 BGRA8을 넘기세요. 각 색상 채널에는 이미 알파를 곱한
상태여야 합니다. 호출이 끝나면 입력을 재사용할 수 있습니다.

크기가 같으면 텍스처를 갱신하고, 크기가 바뀌면 새 이미지로 교체합니다.
이전 핸들, 다른 창의 핸들, 아직 프레임에 쓰이는 핸들은 거부합니다.
`ui.clear` 다음에 갱신하고 그 뒤에 그리세요. `ui.blit(&w, img, dst)`는
정수 배율로 축소할 때 왼쪽 위 픽셀부터 샘플링합니다. 예를 들어 너비를
절반으로 줄이면 0, 2, 4번째 열을 읽습니다. `ui.free_image(&w, img)`로 해제하세요.

## 크기 조절과 재생

`ui.fit_image(width, height, box)`는 비율을 유지하면서
이미지를 영역 가운데에 맞춥니다. 재생 방법은 [뷰어](../../examples/image.jhp)를
참고하세요. 0으로 초기화한 `ui.Playback`의 `sequence`에 `image.open(path)`
또는 `image.open_bytes(data, bytes, max_pixels)`의 결과를 넣으면 재생기가
시퀀스를 소유합니다. `player.current`를 그리기 전에 단조 시계의 밀리초 값으로
`ui.play_frame(&w, &player, now)`를 호출합니다. `ui.frame_wait(&player, now)`는
다음 프레임까지 남은 밀리초를 반환합니다. 바로 그릴 때는 0, 정지 이미지는
−1입니다. 숨겨진 동안에는 호출을 건너뛰어도 됩니다. 재생 중 오류가 나면
마지막으로 그린 이미지를 유지하고 재생을 멈춥니다. 창을 닫기 전에
`ui.free_playback(&w, &player)`로 정리하세요. `jbuild test images/player`로
화면 없이 프레임 시간과 텍스처 재사용을 확인할 수 있습니다.
