"""12주차(D-7~D-1) 하루치 데이터 → days/YYYY-MM-DD.json"""
import json
from pathlib import Path

W = [
 dict(date_iso="2026-12-18", dday=7, date="12.18", weekday="금",
  cover="<em>일주일</em> 남았다.<br>파티 준비물<br>체크리스트 작성 중.", cover_note="쓸수록 늘어나는 리스트 📝",
  scene_title="준비물 점검", scene_note="나머지는 친구랑<br>나눠 챙기기 ✍️",
  scene={"type": "list", "style": "checklist", "title": "파티 준비물", "sub": "D-7 · 5개 중 2개 완료", "items": [
      {"text": "고깔모자 🎉", "checked": True},
      {"text": "풍선·가랜드 🎈", "checked": True},
      {"text": "블루투스 스피커 🔊"},
      {"text": "선물 교환용 선물 🎁", "highlight": True},
      {"text": "일회용 접시·컵"}]},
  bgm={"title": "Jingle Bell Rock", "artist": "Bobby Helms", "year": 1957,
       "reason": "체크 하나 할 때마다<br><em>신나는 준비 모드</em> ON."},
  mission={"todo": ["준비물 체크리스트 친구랑 나누기", "각자 맡은 거 단톡방에 적기"], "cta": "준비물 같이 챙길 친구,<br><em>여기 태그</em> 👇"},
  merryhood_line="준비물 체크 끝났다면<br>장소는 <em>메리후드</em>, 예약은 DM 🎄",
  caption="D-7 · 파티 준비물 체크리스트 📝\n쓸수록 늘어나는 준비물… 혼자 다 챙기지 말고 친구랑 나눠요.\n준비물 같이 챙길 친구 태그 👇", tags="#D7 #파티준비"),

 dict(date_iso="2026-12-19", dday=6, date="12.19", weekday="토",
  cover="크리스마스 전<br><em>마지막 주말</em>.<br>오늘 약속만 두 개다.", cover_note="파티 시즌 피크 🔥",
  scene_title="오늘 다 모인다", scene_note="오늘 사진은<br>내가 다 찍는다 ✍️",
  scene={"type": "chat", "room": "크리스마스 파티 (7)", "messages": [
      {"divider": "12월 19일 토요일"},
      {"who": "하린", "text": "다들 몇 시 도착?", "time": "오후 5:40"},
      {"who": "도윤", "text": "나 30분 늦어 🙏", "time": "오후 5:42"},
      {"who": "수빈", "text": "케이크 픽업 완료 🎂", "time": "오후 5:45"},
      {"who": "하린", "text": "오늘 단체 사진 꼭 찍자!!", "time": "오후 5:47"},
      {"me": True, "text": "사진은 내가 책임질게 📸", "time": "오후 5:50", "unread": 6}]},
  bgm={"title": "Run Rudolph Run", "artist": "Chuck Berry", "year": 1958,
       "reason": "약속 두 탕 뛰는 날,<br><em>루돌프처럼 달리기.</em>"},
  mission={"todo": ["오늘 모이는 친구들 사진 남기기", "단체 사진은 꼭 한 장 이상"], "cta": "오늘 같이 노는 친구,<br><em>여기 태그</em> 👇"},
  merryhood_line="마지막 주말 파티는<br><em>메리후드</em>에서, 예약은 DM 🎉",
  caption="D-6 · 크리스마스 전 마지막 주말 🔥\n파티 시즌 피크! 오늘 모이는 친구들이랑 사진 꼭 남겨요.\n오늘 같이 노는 친구 태그 👇", tags="#D6 #크리스마스파티"),

 dict(date_iso="2026-12-20", dday=5, date="12.20", weekday="일",
  cover="선물 포장하다가<br><em>테이프</em>가 다 떨어졌다.", cover_note="남은 선물은 4개 😇",
  scene_title="포장 중단 사태", scene_note="리본으로 묶으면<br>된다고 한다 ✍️",
  scene={"type": "photo", "photos": [
      {"emoji": "🎁", "bg": "#ffd6e5", "caption": "포장 완료 3개"},
      {"emoji": "✂️", "bg": "#fff6b8", "caption": "테이프 (텅 빔)"}]},
  bgm={"title": "Underneath the Tree", "artist": "Kelly Clarkson", "year": 2013,
       "reason": "트리 아래 놓을 선물,<br><em>포장은 조금 서툴러도.</em>"},
  mission={"todo": ["포장 다 끝낸 선물 인증하기", "테이프는 넉넉히 사 두기"], "cta": "포장하다 테이프 떨어진 친구,<br><em>여기 태그</em> 👇"},
  merryhood_line="포장 끝낸 선물은<br><em>연말 파티</em>에서 짠 🎁",
  caption="D-5 · 선물 포장 중 테이프 품절 🎁\n남은 선물은 리본으로 묶어 버리기… 포장 다 끝낸 선물 인증해 주세요!\n포장 동지 태그 👇", tags="#D5 #선물포장"),

 dict(date_iso="2026-12-21", dday=4, date="12.21", weekday="월",
  cover="크리스마스 주간.<br><em>연차 쓴 사람</em> vs<br>출근한 사람.", cover_note="저는 후자입니다 🫠",
  scene_title="출근 동지 모집", scene_note="조용한 사무실도<br>나름 괜찮다 ✍️",
  scene={"type": "chat", "style": "work", "room": "디자인팀 (6)", "messages": [
      {"divider": "12월 21일 월요일"},
      {"who": "김 과장", "text": "오늘 출근하신 분?", "time": "오전 9:05"},
      {"who": "박 대리", "text": "저요… 🙋", "time": "오전 9:06"},
      {"who": "김 과장", "text": "팀장님은 이번 주 연차시래요", "time": "오전 9:08"},
      {"me": True, "text": "출근 동지끼리 점심 같이 해요!", "time": "오전 9:10", "unread": 3}]},
  bgm={"title": "It's the Most Wonderful Time of the Year", "artist": "Andy Williams", "year": 1963,
       "reason": "출근해도 괜찮아,<br><em>제일 멋진 주간</em>이니까."},
  mission={"todo": ["출근한 나에게 작은 선물 주기", "퇴근길 케이크 한 조각 사기"], "cta": "오늘 같이 출근한 동료,<br><em>여기 태그</em> 👇"},
  merryhood_line="출근한 나도<br><em>연말 기분</em>은 내도 돼요 ✨",
  caption="D-4 · 크리스마스 주간, 연차 vs 출근 💼\n출근한 사람끼리는 더 끈끈해지는 법. 오늘은 나에게 작은 선물 하나!\n같이 출근한 동료 태그 👇", tags="#D4 #크리스마스주간"),

 dict(date_iso="2026-12-22", dday=3, date="12.22", weekday="화",
  cover="크리스마스 날씨를<br>하루에 <em>열 번</em> 확인 중.<br>화이트 크리스마스 될까?", cover_note="눈 소식 기다리는 중 ❄️",
  scene_title="눈 와라 제발", scene_note="예보는 매일<br>바뀐다고 한다 ✍️",
  scene={"type": "weather", "place": "서울 마포구 · 25일(금)", "now": "-1°", "icon": "🌨", "desc": "흐리고 눈 가능성",
         "hi": "3°", "lo": "-4°",
         "hourly": [["9시", "-3°", "☁️"], ["12시", "1°", "🌥"], ["15시", "3°", "🌨"], ["18시", "0°", "🌨"], ["21시", "-2°", "❄️"]],
         "alert": "강수확률 40% · 아직 설레긴 이르다"},
  bgm={"title": "White Christmas", "artist": "Bing Crosby", "year": 1942,
       "reason": "예보가 어떻든<br><em>마음속엔 벌써 눈.</em>"},
  mission={"todo": ["눈 오면 보낼 메시지 미리 써 두기", "보낼 사람도 미리 정해 두기"], "cta": "눈 오면 제일 먼저 연락할 친구,<br><em>여기 태그</em> 👇"},
  merryhood_line="눈 오는 날엔<br><em>따뜻한 실내 파티</em> ☃️",
  caption="D-3 · 화이트 크리스마스 될까? ❄️\n하루에 열 번 예보 확인 중… 눈 오면 보낼 메시지 미리 써 둬요.\n눈 오면 제일 먼저 연락할 친구 태그 👇", tags="#D3 #화이트크리스마스"),

 dict(date_iso="2026-12-23", dday=2, date="12.23", weekday="수",
  cover="이브 전날.<br>파티 <em>장보기 리스트</em>가<br>끝이 없다.", cover_note="총액 보기 무서움 🫣",
  scene_title="장바구니 폭주", scene_note="리스트 공유해서<br>N빵 하기로 ✍️",
  scene={"type": "list", "style": "cart", "title": "장바구니 (5)", "items": [
      {"text": "케이크 (1호) 🎂", "right": "32,000원", "checked": True},
      {"text": "탄산수·주스 🥤", "right": "12,900원", "checked": True},
      {"text": "과자 파티팩", "right": "15,900원", "checked": True},
      {"text": "고깔모자 10개 🎉", "right": "8,900원", "checked": True},
      {"text": "그리고 또…", "right": "끝이 없음", "highlight": True}]},
  bgm={"title": "One More Sleep", "artist": "Leona Lewis", "year": 2013,
       "reason": "한 밤만 더 자면 이브,<br><em>설렘도 장바구니에.</em>"},
  mission={"todo": ["장보기 리스트 단톡방에 공유하기", "각자 하나씩 사 오기로 정하기"], "cta": "장보기 같이 갈 친구,<br><em>여기 태그</em> 👇"},
  merryhood_line="장보기는 우리가,<br>장소는 <em>메리후드</em>, 문의는 DM 🎄",
  caption="D-2 · 이브 전날, 장보기 리스트 무한 증식 🛒\n혼자 다 사지 말고 단톡방에 공유해서 나눠요.\n장보기 같이 갈 친구 태그 👇", tags="#D2 #파티장보기"),

 dict(date_iso="2026-12-24", dday=1, date="12.24", weekday="목",
  cover="크리스마스<em>이브</em>.<br>오늘 밤은<br>다들 어디 있어?", cover_note="단톡방 위치 공유 중 📍",
  scene_title="다들 어디야", scene_note="오늘 모인 얼굴<br>사진으로 남기기 ✍️",
  scene={"type": "chat", "room": "이브 단톡방 (6)", "messages": [
      {"divider": "12월 24일 목요일"},
      {"who": "지훈", "text": "다들 지금 어디야?", "time": "오후 6:10"},
      {"who": "예린", "text": "나 홍대 도착 🎄", "time": "오후 6:12"},
      {"who": "소희", "text": "케이크 들고 가는 중 🎂", "time": "오후 6:15"},
      {"who": "태민", "text": "자리 잡았어 빨리 와!!", "time": "오후 6:16"},
      {"me": True, "text": "나도 5분 컷 🏃", "time": "오후 6:20", "unread": 5}]},
  bgm={"title": "Silent Night (고요한 밤 거룩한 밤)", "artist": "전통 캐럴", "year": 1818,
       "reason": "시끌벅적한 하루 끝,<br><em>조용하고 따뜻하게.</em>"},
  mission={"todo": ["함께하는 사람들이랑 사진 한 장", "고마운 사람한테 인사 한마디"], "cta": "오늘 밤 함께하는 사람,<br><em>여기 태그</em> 👇"},
  merryhood_line="이브 밤 <em>메리후드</em>에 모였다면<br>사진 태그해 주세요 📸",
  caption="D-1 · 크리스마스이브 🎄\n오늘 밤은 다들 어디 있어요? 함께하는 사람들이랑 사진 한 장 꼭 남겨요.\n오늘 밤 함께하는 사람 태그 👇", tags="#D1 #크리스마스이브"),
]

out = Path("days"); out.mkdir(exist_ok=True)
for day in W:
    iso = day.pop("date_iso")
    p = out / f"{iso}.json"
    if (Path("..") / "posts" / iso).exists():
        raise SystemExit(f"posts/{iso} already exists")
    p.write_text(json.dumps(day, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", iso)
