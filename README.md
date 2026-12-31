# 블룸러쉬 Bloom Rush

https://leskhe0520.github.io/bloomrush/

화사한 꽃을 이어 꽃잎을 날리는 퍼즐. 브라우저에서 바로 놀고, 한 번 열면 인터넷 없이도 됩니다.

- 모험 2000단계: 100단계씩 스무 권, 다섯 정원이 번갈아 나옵니다. 서리와 바위와 덩굴과 꽃병과 가시, 열 단계마다 겨루기
- 구간 선물: 10단계마다 선물, 50, 100, 500, 1000단계에는 더 큰 선물과 내 방 특별 소품, 백 단계마다 기념 유리돔
- 내 방: 10단계에 집 열쇠를 받으면 정원의 집 안을 꾸밉니다(소품 22가지)
- 60초 러쉬, 클래식(이어 하기), 쉬엄쉬엄, 날마다 모두에게 같은 판이 나오는 오늘의 도전
- 특수 꽃 셋(바람꽃, 폭죽꽃, 무지개꽃)과 합치기 여섯 가지. 연쇄가 터지는 중에도 멈춰 있는 꽃은 움직일 수 있습니다.
- 겨루기: 표정이 다른 상대 일곱(셋까지 한꺼번에), 특수 꽃을 만들면 덩굴로 방해
- 둘이서: 한 기기에서 동시에. 세우면 마주 보고, 눕히면 나란히
- 멀리서 함께: 주소만 보내 8명까지, 두 편으로 나누기, 컴퓨터 끼우기. 새로 고쳐도 이어지고 방장이 나가면 다음 사람이 맡습니다.
- 나의 정원(별로 소품 18가지 놓기), 꽃말 도감, 꽃다발 그림 카드, 날마다 선물
- 한 판 보상: 이어하기 1번, 섞기 2번, 부스터 2번(꽃바람, 꽃폭탄, 꽃물결)
- 직접 밀어 보는 강의 12강, 문제집 120문제
- 도구, 코인, 배경과 테두리, 배지 34가지, 기록 옮기기. 돈으로 사는 것은 없습니다.
- 한국어, English, 日本語, 简体中文, 繁體中文, Español. 기기 언어를 따르고 설정에서 바꿉니다.

## 구성

- `docs/index.html`: 완성본. 그림, 글꼴까지 한 파일입니다. GitHub Pages에서 `docs` 폴더를 고르면 됩니다.
- `web/engine.js`: 규칙과 진행, 컴퓨터. 화면과 상관없이 1/60초씩 나아가서 같은 씨앗이면 결과가 같습니다.
- `web/view.js`, `web/gl.js`: WebGL2로 판과 빛 그리기(안 되는 기기는 2D로). `web/audio.js`: 소리와 음악도 그 자리에서 만듭니다.
- `web/game.js`: 손놀림, 숫자판, 놀이 방법. `web/app.js`: 첫 화면과 지도. `web/meta.js`: 기록, 상점, 설정
- `web/learn.js`, `web/puzzles.json`(`tools/mine.mjs`): 강의와 문제
- `web/online.js`, `web/net.js`: 멀리서 함께. 공개망(MQTT, Nostr)에서 서로를 찾고 WebRTC로 바로 잇습니다. 직접 잇지 못하면 공개망을 거칩니다. 내용은 방 이름으로 만든 열쇠로 잠급니다.
- `web/levels.json`: `node tools/levels.mjs`가 단계마다 컴퓨터로 수십 판씩 두어 움직임 수와 별 기준을 정합니다. 번호를 붙이면 그 단계만 다시 정합니다.
- `art/bloom.js`, `art/draw.py`: 꽃과 방해물을 일러스트로 그립니다. `art/gardens.py`: 그 꽃을 심어 만든 다섯 정원. `art/pack.py`: 묶기와 아이콘. 1.x의 보석(`art/gems.c`)과 2.0의 사실적인 꽃은 깃 기록에 있습니다.
- `npm install` 뒤 `python3 build.py`: 합치기 (Python의 fonttools, brotli, opencc-python-reimplemented 필요)

글은 `tools/lang/text.txt`(한국어¦영어¦일본어¦중국어 간체¦스페인어)에 있습니다. 번체는 간체에서 옮깁니다. 빠진 글이 있으면 빌드가 멈춥니다.

## 정원 그림

`art/kit3d.py`, `yard3d.py`, `items3d.py`가 Blender(`pip install bpy`)로 정원과 소품 18가지를 세 모양씩 지어 굽고, `art/yardpack.py`가 `web/yard/`로 묶습니다. 화면에서는 `web/yard.js`가 그 위에 물, 빛, 바람, 해 질 녘과 밤을 더합니다.

    python art/yard3d.py 폴더 1 48 bed:0 swing:0 swing.seat:0 …    # 소품:모양
    python art/yard3d.py 폴더 1 80 base && python3 art/yardpack.py 폴더

## 앱으로 만들 때

- `docs/`를 통째로 Capacitor의 `webDir`로 쓰면 됩니다. 앱 안에서는 서비스 워커를 켜지 않고, 초대 주소는 공개 주소를 씁니다(`base.js`의 `app()`).
- 앱에서 새로 이어야 하는 것: 그림 저장과 공유(Share, Filesystem), 아이폰 진동(Haptics), 기록 보관(Preferences), 광고(`reward-ads.js`).

## 긴 여행을 짠 근거 (`web/journey.js`)

- 다음 선물까지 남은 단계를 늘 보여 줍니다: 목표가 가까울수록 힘을 냅니다(Kivetz 외 2006).
- 처음 깬 단계에서 가끔 깜짝 선물, 열두 번 안에 꼭 한 번: 기대보다 큰 보상에 도파민이 반응합니다(Schultz 2016).
- 열 단계마다 쉬움과 어려움이 물결치고, 세 번 막히면 3수, 여섯 번 막히면 5수를 보탭니다: 실력에 맞는 어려움이 몰입을 부릅니다(Larche, Dixon 2020).
- 스스로 고르는 꾸미기, 느는 실력, 함께하기: 자율, 유능, 관계(Ryan, Rigby, Przybylski 2006).
- 일부러 뺀 것: 돈으로 돌리는 뽑기, 빠지면 잃는 연속 출석, 아깝게 지도록 꾸미기. 40분 놀면 쉬어 가자고 한 번 말합니다(설정에서 끄기).

101~2000단계는 `node tools/more.mjs`가 짓습니다. 컴퓨터가 단계마다 여러 판을 두어 깰 수 있는지 보고 움직임 수와 별 기준을 정합니다. 방 그림은 `art/room3d.py`, `roomitems.py`, `roompack.py`.

## 보상과 광고

    단추 → requestReward(종류, 성공, 취소, 실패) → [AD_ENABLED 가 false: 곧바로 성공 / true: provider.show] → engine 의 extend, remix, boost → celebrate

- `web/reward-config.js`: 켜고 끄기, 한 판 횟수, 주는 양, 단추 글
- `web/reward.js`: 매니저. 두 번 누르기 막기, 횟수, 응답 없음, 늦은 응답, 떠난 판 거르기
- `web/reward-fx.js`: 알림, 튀기, 소리(`hooks.playRewardSound`), 단추 잠금 표시
- `web/reward-ads.js`: 광고를 붙일 때 채울 곳. 지금은 쓰이지 않고, 실제 광고로는 시험하지 않았습니다.

## 시험

- `node test/engine.mjs`: 수천 수를 두며 규칙 확인, 상대마다 실력
- `python3 test/click.py`: 진짜 단추만 눌러 모든 길 가기, 마구 누르기. `python3 test/touch.py`: 폰처럼 손가락으로, 그래픽칩이 없거나 죽을 때
- `python3 test/ui.py`: 모든 놀이 방법, 강의, 문제를 끝까지. `python3 test/start.py`: 처음 온 사람, 뒤로 단추, 망가진 저장값
- `python3 test/reward.py`: 보상, 가짜 광고로 끝까지 봄·취소·실패·응답 없음. `python3 test/garden.py`: 정원과 도감과 꽃다발과 선물
- `python3 test/journey.py`: 2000단계, 선물, 내 방, 응원
- `python3 test/phones.py`: 아이폰, 갤럭시, 폴드 크기와 노치 여백
- `python3 test/sizes.py ko,en,ja,zh,tw,es`: 화면 17가지에서 넘침과 겹침
- `node test/fake_broker.cjs`를 띄우고 `python3 test/net.py`, `python3 test/net.py relay`: 세 대가 겨루기, 새로 고침, 방장 이탈

## 팔기 전에

- 멀리서 함께는 공개 중계 서버를 빌려 씁니다. 많은 사람이 쓰는 서비스라면 자체 서버로 바꾸세요(`web/net.js`의 `BROKERS`, `RELAYS`, `ICE`).
- 점수는 저마다 자기 기기에서 셉니다. 상금이 걸린 승부에는 맞지 않습니다.
- '블룸러쉬', 'Bloom Rush'라는 이름을 쓰는 다른 게임이 있는지, 팔려는 나라의 상표를 먼저 확인하세요.

MIT 라이선스. 쓰인 것들의 라이선스는 `vendor/LICENSES.txt`에 있습니다.
