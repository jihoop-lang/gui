# 이미지 불러오기와 GIF 재생

저장소 루트에서 `jihoop run examples/image.jhp`를 실행하면 포함된 PNG가
열립니다. 다른 파일을 열려면 `jihoop run examples/image.jhp -- photo.jpg`로
경로를 넘기세요. 스페이스로 전체 보기와 가운데를 잘라 창에 채우기를
전환하고 Esc로 닫습니다.

독립 [image 패키지](https://jihoop-lang.github.io/image/ko/)가 PNG, JPEG, BMP,
QOI, GIF와 무손실 WebP를 Jihoop으로 읽습니다. 시스템 이미지 코덱을 설치할
필요가 없습니다. 뷰어는 움직이는 GIF를 프레임당 최소 10밀리초 간격으로
재생합니다. `jihoop run examples/image.jhp -- tests/data/first.gif`로 확인하세요.
**Enter**로 일시 정지하거나 재생을 이어 가세요. **오른쪽 방향키**를 누르면
한 프레임 앞으로 이동한 뒤 멈춥니다. 같은 프레임을 보면서 화면 채우기 모드를
전환하거나 창 크기를 바꿀 수 있습니다.

Jihoop Files와 이미지 뷰어는 JPEG, PNG, 무손실 WebP의 EXIF 방향을 먼저
적용한 뒤 사진을 창에 맞추거나 자릅니다. 예를 들어 가로로 저장한 사진에
90도 회전 정보가 있으면 세로로 표시합니다.

`ui.load_image`는 저장된 방향 그대로 첫 프레임만 반환합니다.
창을 연 뒤 이미지를 한 번 읽고 다시 그릴 때마다 같은 핸들을 사용하세요.

## 정지 이미지 그리기

```jihoop
let img = ui.load_image(&w, "photo.png")
if img.width == 0 { return 1 }
let ok = ui.clear(&w, 0x191918) &&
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
  지정하세요. 선형 보간할 때도 그 안쪽 픽셀만 사용합니다.
- `ui.image_cover(&w, img, dst)`는 비율을 유지하며 대상 영역을 가득 채웁니다.
  원본 픽셀보다 작은 단위까지 계산해 중심을 기준으로 양쪽을 고르게 자릅니다.
  썸네일이나 뷰어의 화면 채우기에 쓰세요. 세 함수 모두 그리는 순서와
  `clip`, `round_clip`을 따릅니다.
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

## RGBA8 변환하기

Jihoop 0.30.0 이상에서 `upload_bgra`를 호출하기 전에 압축하지 않은 프레임을
변환할 수 있습니다. 입력은 헤더나 행 사이의 빈칸 없이 저장한 RGBA8이며
색상에 알파를 곱하지 않은 상태여야 합니다. 변환 후에도 너비와 높이는
그대로 쓰세요. 바이트 수와 행 순서는 유지됩니다.

```sh
jihoop build --offline checked_bgra
out/checked-bgra frame.rgba > frame.bgra
jihoop test --offline -O3 checked
```

[변환 모듈](../../pixels.jihoop)의 `convert(frame : &mut Bytes) : Bool ! State`는
버퍼가 비었거나 마지막 픽셀이 온전하지 않으면 버퍼를 수정하지 않고
거짓을 반환합니다. 올바른 입력은 그 자리에서 변환합니다. 명령은 온전한
프레임만 표준 출력으로 보냅니다. 테스트는 65,536가지 색상과 알파 조합을
정수 나눗셈 결과와 대조합니다. Vulkan 장치가 있으면
`jihoop test --offline snapshots/checked`로 합성된 픽셀까지 검사할 수 있습니다.

프레임 변환기와 Canvas는 같은 채널 계산 함수를 사용합니다. GUI는 색상
글꼴을 그릴 때 이 함수로 글리프의 픽셀 마스크와 팔레트 불투명도를 결합합니다.
[글리프 합성기](../../font/layers.jihoop)는 색상 채널을 두 개씩 묶어서 연산하고
테스트는 두 결과를 개별 정수 나눗셈과 비교합니다.

독립 검증기로 프레임의 픽셀 위치와 글리프 합성의 반올림 증명을 확인하세요.

```sh
jihoop check --offline --cubical-proof out/pixels.jcube pixels.jihoop
jihoop check --offline --cubical-goals out/pixels.jgoals pixels.jihoop
jproof out/pixels.jcube out/pixels.jgoals
jihoop test --offline fonts/layers
jihoop check --offline --cubical-proof out/layers.jcube tests/layers.jihoop
jihoop check --offline --cubical-goals out/layers.jgoals tests/layers.jihoop
jproof out/layers.jcube out/layers.jgoals
```

### CPU 글리프 합성 시간 재기

Jihoop 0.30.0에서 `jihoop run --offline -O3 testing/layers.jhp`를 실행하세요.
한 번에 2,097,152픽셀로 된 레이어 네 개를 팔레트 불투명도 243으로 합성합니다.
두 연산의 실행 순서를 번갈아 바꾸고 매번 출력의 모든 바이트를 비교합니다.
공유 x86-64 리눅스 환경에서 11회 측정한 중앙값은 채널별 나눗셈이
141.9 ms, 검증한 채널 쌍 연산이 81.1 ms였습니다. 글꼴 읽기, 윤곽선을
픽셀로 바꾸기, 완성한 아틀라스를 화면에 그리는 시간은 제외했습니다.

## 선형 DMA-BUF 공유하기

출력에 연결된 GPU를 우선하려면 0으로 초기화한 창에 `ui.open` 또는
`ui.offscreen`을 호출하기 전에 `ui.prefer_drm(&w, fd)`를 호출하세요.
DRM 카드, 리스 또는 렌더 노드의 디스크립터를 넘기면 장치 번호를
기록합니다. 디스크립터는 호출자가 계속 소유합니다. 참을 반환하면 노드를
식별한 것입니다. 렌더러는 [Vulkan DRM 장치 속성](https://docs.vulkan.org/refpages/latest/refpages/source/VkPhysicalDeviceDrmPropertiesEXT.html)을
확인하고 일치하는 GPU가 없으면 기본 우선순위를 따릅니다. 창을 연 뒤
`ui.device(&w)`로 실제 장치를 확인하세요.

canvas와 gui는 지원하는 Vulkan 드라이버에서 선형 XRGB8888과 미리 알파를
곱한 ARGB8888 단일 평면을 사용할 수 있습니다. `ui.can_import_dmabuf(&w)`를
확인하고 `ui.DmaBuf`에 `fd`, `width`, `height`, 바이트 단위 `stride`와
`offset`, `alpha`를 지정하세요. XRGB라면 `alpha=false`입니다.
`ui.import_dmabuf(&w, plane)`은 실패하면 크기가 0인 이미지를 반환합니다.
fd는 호출자가 소유합니다. Linux의 `DMA_BUF_IOCTL_EXPORT_SYNC_FILE` 지원이 필요합니다.

`ui.blit`이나 `ui.image`로 그리면 Vulkan이 매번 쓰기 완료를 확인하고
같은 할당에서 직접 읽습니다. 출력과 다시 그리기가 끝날 때까지 버퍼 내용을
유지한 뒤 `ui.free_image`로 해제하세요. 원본의 연속된 BGRA 복사본은
`ui.read_dmabuf(&w, img, dst, bytes)`로 명시적으로 요청할 때만 만듭니다.
가져온 이미지를 `ui.upload_bgra`로 덮어쓸 수는 없습니다.

오프스크린 창에서 `ui.export_dmabuf(&w, slot)`으로 0번과 1번 슬롯에
직접 그릴 XR24 출력 버퍼를 만듭니다. fd가 음수면 실패입니다. 반환된 fd와
행 간격을 출력 장치에 전달하고 가져오기가 끝나면 자신의 fd를 닫으세요.
`ui.clear`로 프레임을 시작하고 그린 뒤 `ui.present_dmabuf(&w, slot)`을
호출합니다. 성공하면 GPU 작업이 끝난 상태입니다. 출력 장치가 슬롯을
반환한 뒤 재사용하세요. 크기를 바꾸면 두 슬롯을 다시 내보내세요.
장치가 선형 이미지에 직접 그릴 수 없으면 이 호출은 실패합니다.

## 크기 조절과 재생

`ui.fit_image(width, height, box)`는 비율을 유지하면서
이미지를 영역 가운데에 맞춥니다. 재생 방법은 [뷰어](../../examples/image.jhp)를
참고하세요. 0으로 초기화한 `ui.Playback`의 `sequence`에
`image.open_oriented(path, max_pixels)`나
`image.open_bytes_oriented(data, bytes, max_pixels)`의 결과를 넣으면 재생기가
시퀀스를 소유합니다. 기본 픽셀 한도는 `image.MAX_PIXELS`입니다.
저장된 방향을 유지하려면 `image.open(path)`나
`image.open_bytes(data, bytes, max_pixels)`를 사용하세요. `player.current`를 그리기 전에 단조 시계의 밀리초 값으로
`ui.play_frame(&w, &player, now)`를 호출합니다. `ui.frame_wait(&player, now)`는
다음 프레임까지 남은 밀리초를 반환합니다. 바로 그릴 때는 0, 정지 이미지는
−1입니다. 숨겨진 동안에는 호출을 건너뛰어도 됩니다. 다음 프레임을 표시하지
못하면 `ui.play_frame`은 false를 반환하며 재생을 멈춥니다. 마지막으로 표시한
이미지는 `player.current`로 다시 그릴 수 있습니다. 뷰어는 경고를 출력한 뒤에도
마지막 이미지를 보여 줍니다. 자르기와 크기 변경을 계속할 수 있고, 창을 닫으면
종료 코드 3을 반환합니다. 창을 닫기 전에
`ui.free_playback(&w, &player)`로 정리하세요. `jihoop test images/player`로
화면 없이 프레임 시간과 텍스처 재사용을 확인할 수 있습니다.
