// ───────── 광고 연결: 나중에 고칠 곳은 이 파일과 reward-config.js 의 AD_ENABLED 뿐 ─────────
// 약속: show(type, cb) 는 광고가 뜨면 onOpen, 끝까지 봤으면 onReward, 중간에 닫으면 onCancel, 못 띄우면 onError 를 한 번 부른다
// 아래는 웹용 구글 H5 게임 광고(Ad Placement API) 틀이다. 승인받은 게시자 번호를 넣어야 하고, 실제 광고로는 아직 시험하지 않았다
const CLIENT='';             // 'ca-pub-…'
export const h5={
  init(){if(!CLIENT)return;window.adsbygoogle=window.adsbygoogle||[];window.adBreak=window.adConfig=o=>window.adsbygoogle.push(o);const s=document.createElement('script');s.async=true;s.crossOrigin='anonymous';s.src='https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client='+CLIENT;document.head.append(s);window.adConfig({preloadAdBreaks:'on',sound:'on'})},
  show(type,cb){if(!CLIENT)return cb.onError('no client id');window.adBreak({type:'reward',name:type,beforeAd:cb.onOpen,beforeReward:go=>go(),adViewed:cb.onReward,adDismissed:cb.onCancel,adBreakDone:i=>{if(i.breakStatus!='viewed'&&i.breakStatus!='dismissed')cb.onError(i.breakStatus)}})}
};
// 앱으로 감싸 애드몹 SDK를 쓰면 같은 모양의 객체를 하나 더 만들어 provider 로 내보내면 된다
// export const admob={init(){/* SDK 초기화, 미리 불러오기 */},show(type,cb){/* 보상형 광고 띄우고 cb 넷에 잇기 */}};
export const provider=h5;
