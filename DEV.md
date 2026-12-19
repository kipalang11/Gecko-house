# 게코 하우스 개발 메모

새 대화에서 이 저장소를 열고 이어서 작업할 때 읽는 문서예요.

## 폴더 구조

| 경로 | 내용 |
|---|---|
| `index.html` | **배포되는 웹판** (GitHub Pages). 직접 고치지 않고 `tools/mkweb.py`로 만든다 |
| `src/index.html` | **원본 게임** (Claude 아티팩트용 단일 HTML). 모든 수정은 여기서 한다 |
| `img/` | 그림 파일 (원본·웹판 공용) |
| `tools/mkweb.py` | 원본 → 웹판 변환 (아이디+비밀번호 입장, Firebase 저장, 30분 자동 나가기) |
| `tools/cut_*.py`, `tools/mk_star.py` | 제미나이 시트 그림 자르기·배경 지우기 |
| `tests/t*.py` | Playwright 회귀 테스트 (경로는 예전 작업 폴더 기준이라 고쳐서 써야 함) |

## 작업 순서 (아빠 확인 절차)

1. `src/index.html` 수정
2. Claude **작업용** 아티팩트에 올려서 확인 받기 (작업용 배지를 붙여서 올림)
3. 확인 받으면
   - Claude **아이용** 아티팩트에 반영
   - `python3 tools/mkweb.py` → `index.html` 갱신 → 커밋·푸시 → 1~3분 뒤 Pages 반영

## 주소·설정

- 웹판: https://kipalang11.github.io/Gecko-house/
- Claude 아이용 아티팩트 slug: `1eeeaae8-6181-4069-8b6c-e7b04e4f03e8`
- Claude 작업용 아티팩트 slug: `86586c49-82a9-49df-a941-0496fff12cfb`
- Firebase 프로젝트: `gecko-house-a59b6` (Firestore `(default)`, asia-northeast3, 컬렉션 `saves`)
  - 문서 ID = SHA-256(`geckohouse|아이디|비밀번호`), 필드 `s`(게임 상태 JSON), `t`(저장 시각)
  - 보안 규칙: get/create/update만 허용, list/delete 금지
  - apiKey는 공개 식별자라 코드에 들어 있어도 괜찮다 (보안은 규칙이 담당)

## 게임 핵심 메모

- 7일 체험(튜토리얼) → 수료 → 브리더. 게코 하루 = 실제 1시간(낮 20분·밤 40분), 밤 11시~아침 7시 잠금
- 사육장: 하나에 4마리, 어른 수컷은 사육장마다 1마리(칸막이 eq.div 있으면 2마리, 양쪽에 나눠 살고 밤에 자기 쪽에서만 움직임), 최대 6개
- 모프 20종 + 상상 모프 4종(별빛·무지개·구름·하트, "진짜 게코에는 없어요" 표시)
- 부스터: 산수·귀뚜라미 잡기·짝 맞추기 성공 시 하루 5개까지
- 디버그: 주소 끝 `#fast`(60배), `#h=시각`, `window.__gh`

## 배포 시 자동으로 되는 것 (12.12 추가)

- `tools/mkweb.py`를 돌리면 `version.json`(빌드 시각)도 같이 만들어진다. 웹판은 열 때와 다시 돌아올 때 이 파일을 확인해서, 버전이 다르면 자동으로 새로고침하거나 "새 버전이 나왔어요" 버튼을 띄운다 (홈 화면 앱 대응).
- 랭킹: Firestore `board` 컬렉션(문서 ID = SHA-256(저장ID+'|board')). 필드 n·d·k·g·tk·b·t. 입장할 때와 저장할 때 갱신.
- 미리보기: `preview/index.html`(이미지 경로 `../img/`)에 먼저 올려 확인 → 승인 후 루트 `index.html` 반영.

## 12.12 추가
- 오늘의 미션(하루 3개, +5/보너스 +10·도장), 효과음(🔊 토글)
- 웹 전용: 비밀번호 바꾸기(옛 문서는 {"moved":1}), 👀 관리자(아빠) 현황, 🎁 선물하기(gifts 컬렉션), 플레이 시간 pd/pm
- 공부 퀴즈: 한글·수학, 단계 S.lv(7/1/2/3), 5문제 중 4개 → 부스터. 귀뚜라미·짝 맞추기는 미션용 놀이
- Firestore 규칙에 board pd/pm, gifts, moved 잠금 필요 (대화에서 안내한 규칙)
- 사육장 이름 바꾸기(TS(i).name), 부화기 넓히기(B.incUp 0~3, 알 4→10, 60/100/150코인)
- 크리스마스 이벤트(12월: 장식·눈, 계정당 선물 알 1개, 루돌프·산타·트리·캔디케인 모프), 배고픈 얼굴 *_hungry(28종), 기분 좋은 얼굴 *_pet(먹을 때 1.7초·스담스담)
- 크리스마스 게코 부모면 다른 크리스마스 모프 합계 10%, 입양 센터에 숨은 인자 2개짜리 게코 8종(SHOPP)

## 보안 (2026-12-13, Firebase 로그인)
- 아이디+PIN → Firebase Auth 이메일/비밀번호(이메일은 무작위, 비밀번호 'gh-PIN-gecko'). 이름표 u_names/{sha('geckohouse|name|'+이름)} = {u,e,n}
- 새 컬렉션: u_saves/{uid}, u_board/{uid}, u_gifts(f=보낸 uid), u_glog(관리자만 읽기), u_meta/hidden(관리자만 쓰기)
- 예전 saves/board/gifts는 읽기 전용, 첫 입장 때 자동 이전(옛 저장은 {"moved":1})
- 관리자 = u_names의 "아빠" 이름표 주인. 규칙: tools/firestore.rules
- 테스트: tests/t72.py (fbmock.py로 Auth·규칙 흉내). t54/t63/t65/t69는 예전 방식이라 더 이상 안 맞음

## 구조 (2026-12-13)
- 원본은 src/parts/ 조각들이에요 (00_page.html, 10_core.js … 99_tail.html). 이름 순서대로 이어 붙이면 게임 파일 하나가 돼요.
- 고친 뒤: `python3 tools/build.py` → src/index.html(웹용 재료)과 작업용 파일을 만들어요. `--check`는 같은지만 확인.
- 웹 빌드: `python3 tools/mkweb.py` (src/index.html → index.html, version.json)
- 테스트: `python3 tests/run_all.py` (전부) 또는 `python3 tests/run_all.py t68 t72`. 예전 테스트는 tests/old/.

## 12.17 수정
- 품평회: 1초마다 다시 그려져도 고른 게코가 그대로 남음(CSEL, 선택 중엔 다시 그리지 않음).
- 동네 대회: 상대 점수 M:50, sg:.7로 낮춤. 레어 게코도 가끔, 에픽은 자주 입상.
- 도감: 헷 안내 문구에 유전자 검사 추가.
- 작업용 = src + 작업용 표시(밤 잠금 해제·제목·배지), 웹판 = tools/mkweb.py(src). 원본은 src/parts 하나.

## 12.16 추가
- 먹이 시간 줄서기: 핀셋을 들면 게코들이 간격을 두고 바닥에 줄을 서요(3마리 이상은 앞뒤 줄 번갈아). 배부른 게코는 흐리게 보이고 핀셋에 안 잡혀요. 핀셋은 가장 가까운 배고픈 게코에게 가요 (37_roam.js feedLine, 30_breeder.js setupFeed).
- 사육장별 가치: 사육장 목록 줄마다 게코 가치(코인), 사육장 제목에 가치 합계.
- 유전자 검사·품평회·기념관을 웹판 루트에도 반영.
- 주의: tools/build.py는 /home/claude/gecko-house/index.html에도 쓰므로, 저장소를 그 경로에 클론했으면 build.py 대신 parts를 이어 붙여 src/index.html만 만들고 mkweb.py를 돌린다.

## 12.18 (웹판 반영됨)
- 허물 주기: 다음 허물 아기·청소년 20~28 게코일, 어른 50~70 게코일. 첫 허물 10~30일(newG·shedDue). 한 번만 도는 shedSync(B.shv=2)가 분무 중이 아닌 게코의 허물을 10~30일 뒤로 흩음.
- 반짝 상태: 허물 끝나면 g.glow=gnow()+GDAY. glowing(g) 동안 vparts gl=1.1(분양가·대회 점수 +10%), 칩 '✨ 반짝', 사육장 그림·상세 그림 선명, 돌보기에 안내 줄.
- 버그: 휴대폰(<860px) 아래 탭 줄을 sticky → fixed로(아이폰에서 화면 중간에 뜨던 문제). 대회 고르는 칸 한 줄 전체·글자 16px(잘못된 font 선언 고침), 상금 줄 keep-all.

## 12.18 현황 점수
- 현황 목록 줄마다 주황 발색(주황 막대)·하이포(초록 막대) 점수. 380px 이하에선 두 줄(lq, 30_breeder.js·00_page.html).

## 12.19 수정
- 유전자 검사: 결과를 "새로 찾았어요 / 이미 알던 헷 / 헷일 수도 있었는데 아니었어요"로 나눔. 버튼 안내 "이미 아는 헷 말고 다른 숨은 유전자를 찾아요."
- 헷일 수도: 알·아기에 g.mh={a:.5} (mhCalc, 부모 기록으로 계산, 20% 미만은 안 씀). 상세 점선 칩, 부화 창, 현황 줄(.lhet). 검사하면 지움. 옛 저장은 mh 없음.
- 휴대폰(859px 이하): 사육장 그림(.bl)을 모든 탭 위쪽 sticky. 폭 가득, 아래 받침대 12% 가림, 높이 최대 58dvh.
- 12.19 오후: 깜박임(고정 사육장 높이 dvh→svh, 그대로인 사육장 그림은 다시 안 그림: .bl._scn 비교), 데려오기(adoptWhy: 수컷 혼자 살 사육장·코인·자리 이유 표시, 버튼 끔).
- 12.19 오후: 휴대폰 사육장 위쪽 고정은 사육장 탭에서만(.blay.rm .bl).

## 12.19 칸막이
- 가게 설비 "칸막이"(ITEMS.div, 40코인, img/item_divider.svg). 칸막이 있는 사육장은 어른 수컷 2마리(mcap). gside(g): 수컷 2마리를 양쪽에, 나머지는 적은 쪽에. 그림·밤 산책(rmBand)·먹이 줄(feedLine)이 자기 쪽만 씀.
- 데려오기 안 될 때 maleWhy(): 칸막이 없는 사육장에 수컷 1마리·빈자리 있으면 "칸막이를 사면 2마리" 안내.
