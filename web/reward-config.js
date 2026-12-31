// ───────── 보상 설정: 숫자와 글은 여기서만 고친다 ─────────
export const CFG={
  AD_ENABLED:false,          // 무광고 출시. 광고를 붙이면 true 하나만 바꾼다
  LOAD_TIMEOUT:12000,        // 광고가 이 시간(ms) 안에 열리지 않으면 실패로 본다
  LIMIT:{continue:1,shuffle:2,booster:2}, // 한 판에 쓸 수 있는 횟수
  GIVE:{moves:5,time:15},    // 이어하기로 더 주는 수와 초
};
// 단추 글과 그림. free: 무광고, ad: 광고 연동 뒤
export const LABEL={
  continue:{free:{icon:'plus',text:'5수 더 두기'},ad:{icon:'play',text:'광고 보고 +5수'}},
  continueTime:{free:{icon:'plus',text:'15초 더 하기'},ad:{icon:'play',text:'광고 보고 +15초'}},
  shuffle:{free:{icon:'mix',text:'섞기'},ad:{icon:'play',text:'섞기'}},
  booster:{free:{icon:'boost',text:'부스터'},ad:{icon:'play',text:'부스터'}},
  boosterPick:{free:{icon:'boost',text:'충전하기'},ad:{icon:'play',text:'광고 보고 충전'}},
};
// 부스터 종류. 실제 동작은 engine.js 의 boost(k,i)
export const BOOST=[['cross','꽃바람','가로 한 줄과 세로 한 줄을 모두 쓸어요','꽃바람 부스터 1개 충전!'],['bomb','꽃폭탄','누른 자리 둘레 아홉 칸을 터뜨려요','꽃폭탄 부스터 1개 충전!'],['color','꽃물결','같은 꽃을 모두 모아 터뜨려요','꽃물결 부스터 1개 충전!']];
