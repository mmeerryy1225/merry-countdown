"""11주차(D-14~D-8) 하루치 데이터 → days/YYYY-MM-DD.json"""
import json
from pathlib import Path

W = [
 dict(date_iso="2026-12-11", dday=14, date="12.11", weekday="금",
  cover="크리스마스까지 <em>딱 2주</em>.<br>근데 이브 계획이<br>아직 텅 비어 있다.", cover_note="나만 계획 없어? 😶",
  scene_title="24일 아직 공백", scene_note="이브 칸에 오늘<br>이름 하나 적기 ✍️",
  scene={"type": "calendar", "year": 2026, "month": 12, "circle": [24], "cross": list(range(1, 11)), "fill": [11],
         "labels": {"11": "D-14", "24": "???", "25": "크리스마스🎄"}},
  bgm={"title": "Last Christmas", "artist": "Wham!", "year": 1984,
       "reason": "작년 크리스마스는 잊고,<br><em>올해 이브</em>는 지금 정하기."},
  mission={"todo": ["이브에 만날 사람한테 지금 연락하기", "답 오면 바로 캘린더에 적기"], "cta": "이브 계획 없는 친구,<br><em>여기 태그해서 같이 세우기</em> 👇"},
  merryhood_line="이브 계획 비어 있다면<br><em>메리후드</em> 날짜 DM으로 문의 📅",
  caption="D-14 · 2주 남았는데 이브 계획 0 📅\n이브 칸이 아직 비어 있다면, 오늘 만날 사람한테 먼저 연락해요.\n이브 계획 없는 친구 태그 👇", tags="#D14 #크리스마스이브"),

 dict(date_iso="2026-12-12", dday=13, date="12.12", weekday="토",
  cover="홍대 거리 크리스마스 분위기<br><em>최고.</em><br>근데 사람도 최고.", cover_note="한 발짝도 못 움직임 🫠",
  scene_title="분위기 vs 인파", scene_note="트리 사진 한 장에<br>20분 걸림 ✍️",
  scene={"type": "photo", "photos": [
      {"emoji": "🎄", "bg": "#d6f5b0", "caption": "거리 트리 (예쁨)"},
      {"emoji": "🚶", "bg": "#ffd6e5", "caption": "트리 앞 인파 (많음)"}]},
  bgm={"title": "Rockin' Around the Christmas Tree", "artist": "Brenda Lee", "year": 1958,
       "reason": "트리 주변을 빙글빙글,<br><em>사람 사이도 빙글빙글.</em>"},
  mission={"todo": ["북적이지 않는 우리만의 장소 찾기", "다음 모임은 실내 파티로 정하기"], "cta": "오늘 홍대에서 길 잃은 친구,<br><em>여기 태그</em> 👇"},
  merryhood_line="홍대 한복판인데 우리끼리만,<br><em>메리후드</em> 예약은 DM 🎄",
  caption="D-13 · 홍대 크리스마스, 분위기도 사람도 최고 🎄\n트리 사진 한 장 찍는 데 20분… 다음엔 우리끼리 조용한 곳에서 놀아요.\n오늘 홍대 간 친구 태그 👇", tags="#D13 #홍대"),

 dict(date_iso="2026-12-13", dday=12, date="12.13", weekday="일",
  cover="연말 홈파티<br><em>음식 메뉴</em> 투표 중.<br>3일째 결론이 안 난다.", cover_note="결국 '다 시키자' 나옴 🙋",
  scene_title="메뉴 투표 3일째", scene_note="1등 메뉴로<br>오늘 끝낸다 ✍️",
  scene={"type": "list", "style": "vote", "title": "홈파티 메뉴 투표", "sub": "7명 참여 · 오늘 밤 마감", "items": [
      {"text": "치킨 🍗", "right": "3표", "bar": 43, "highlight": True},
      {"text": "피자 🍕", "right": "2표", "bar": 29},
      {"text": "떡볶이", "right": "1표", "bar": 14},
      {"text": "족발·보쌈", "right": "1표", "bar": 14},
      {"text": "그냥 다 시키자", "right": "0표", "bar": 0, "dim": True}]},
  bgm={"title": "A Holly Jolly Christmas", "artist": "Burl Ives", "year": 1964,
       "reason": "메뉴는 몰라도<br><em>즐거운 건 확정.</em>"},
  mission={"todo": ["오늘 밤 메뉴 투표 마감하기", "배달 시간까지 미리 정하기"], "cta": "투표 안 한 친구,<br><em>태그해서 소환</em> 👇"},
  merryhood_line="메뉴 정했으면 장소는<br><em>메리후드</em>로, 예약은 DM 🎉",
  caption="D-12 · 홈파티 메뉴 투표 3일째 🗳️\n치킨이냐 피자냐… 오늘 밤 마감하고 1등으로 가요.\n투표 안 한 친구 태그 👇", tags="#D12 #홈파티"),

 dict(date_iso="2026-12-14", dday=11, date="12.14", weekday="월",
  cover="올해 회고를 써 보려고<br>앉았다.<br><em>첫 줄부터</em> 막힌다.", cover_note="커서만 깜빡깜빡 ⌨️",
  scene_title="회고 1줄째", scene_note="잘한 일부터<br>적기로 했다 ✍️",
  scene={"type": "list", "style": "memo", "title": "2026 회고", "sub": "12월 14일 작성 중", "items": [
      {"text": "올해 한 줄 요약:", "right": "…"},
      {"text": "잘한 일 ①", "right": "생각 중…"},
      {"text": "잘한 일 ②", "right": "…"},
      {"text": "아쉬운 일", "right": "너무 많음", "dim": True},
      {"text": "그래도 수고했다, 나 🫶", "highlight": True}]},
  bgm={"title": "Have Yourself a Merry Little Christmas", "artist": "Judy Garland", "year": 1944,
       "reason": "거창한 회고 대신<br><em>작게, 다정하게</em> 한 해 마무리."},
  mission={"todo": ["올해 잘한 일 3개 적기", "작은 일도 하나로 쳐 주기"], "cta": "회고 같이 쓸 친구,<br><em>여기 태그</em> 👇"},
  merryhood_line="한 해 수고한 나에게<br><em>따뜻한 연말</em> 선물하기 ✨",
  caption="D-11 · 올해 회고, 첫 줄부터 막힘 📝\n거창하게 말고 잘한 일 3개만 적어 봐요. 작은 일도 다 쳐 주기!\n회고 같이 쓸 친구 태그 👇", tags="#D11 #연말회고"),

 dict(date_iso="2026-12-15", dday=10, date="12.15", weekday="화",
  cover="크리스마스카드를 쓰는데<br><em>손글씨</em>가 너무 오랜만이다.", cover_note="내 글씨 원래 이랬나 😳",
  scene_title="카드 쓰는 밤", scene_note="삐뚤빼뚤해도<br>마음은 진심 ✍️",
  scene={"type": "photo", "photos": [
      {"emoji": "💌", "bg": "#ffd6e5", "caption": "카드 5장 구매"},
      {"emoji": "🗑️", "bg": "#fff6b8", "caption": "망친 카드 3장"}]},
  bgm={"title": "The Christmas Song", "artist": "Nat King Cole", "year": 1946,
       "reason": "꾹꾹 눌러 쓴<br><em>따뜻한 인사</em> 같은 노래."},
  mission={"todo": ["카드 한 장 써서 직접 주기", "글씨 삐뚤어도 그냥 주기"], "cta": "올해 카드 주고 싶은 친구,<br><em>여기 태그</em> 👇"},
  merryhood_line="카드 건네는 자리,<br><em>연말 파티</em>면 더 좋고요 💌",
  caption="D-10 · 손글씨 너무 오랜만 💌\n삐뚤빼뚤해도 직접 쓴 카드가 제일 좋아요. 올해는 한 장만이라도!\n카드 주고 싶은 친구 태그 👇", tags="#D10 #크리스마스카드"),

 dict(date_iso="2026-12-16", dday=9, date="12.16", weekday="수",
  cover="커플은 이브 계획,<br>솔로는<br><em>이브 단톡방</em> 결성.", cover_note="우리가 더 재밌을걸 😎",
  scene_title="솔로 연합 결성", scene_note="이브엔 우리끼리<br>제일 시끄럽게 ✍️",
  scene={"type": "chat", "room": "솔로 이브 파티 (5)", "messages": [
      {"divider": "12월 16일 수요일"},
      {"who": "유나", "text": "이브에 다들 약속 있음?", "time": "오후 8:10"},
      {"who": "준서", "text": "있을 리가 ㅎ", "time": "오후 8:11"},
      {"who": "유나", "text": "그럼 우리끼리 파티 각", "time": "오후 8:12"},
      {"who": "민재", "text": "콜!! 드레스코드 빨강 🎅", "time": "오후 8:15"},
      {"me": True, "text": "장소는 내가 알아볼게!", "time": "오후 8:20", "unread": 4}]},
  bgm={"title": "크리스마스니까", "artist": "젤리피쉬", "year": 2012,
       "reason": "크리스마스니까,<br><em>모일 이유는 그걸로 충분.</em>"},
  mission={"todo": ["솔로 이브 파티 멤버 모으기", "드레스코드 하나 정하기"], "cta": "이브에 약속 없는 친구,<br><em>여기 태그해서 합류</em> 👇"},
  merryhood_line="솔로 이브 파티 장소는<br><em>메리후드</em>, 예약은 DM 🎅",
  caption="D-9 · 커플은 이브 계획, 솔로는 이브 단톡방 🎅\n약속 없는 사람끼리 모이면 그게 제일 재밌는 파티예요.\n이브 비어 있는 친구 태그 👇", tags="#D9 #솔로파티"),

 dict(date_iso="2026-12-17", dday=8, date="12.17", weekday="목",
  cover="회사 마지막 회의.<br><em>'그건 내년에<br>다시 얘기하죠.'</em>", cover_note="이 말 올해만 세 번째 🙃",
  scene_title="그건 내년에", scene_note="하나는 올해 안에<br>끝내고 간다 ✍️",
  scene={"type": "chat", "style": "work", "room": "기획팀 (5)", "messages": [
      {"divider": "12월 17일 목요일"},
      {"who": "팀장님", "text": "올해 마지막 회의 수고 많았어요", "time": "오후 4:30"},
      {"who": "박 대리", "text": "그 안건은 어떻게 할까요?", "time": "오후 4:31"},
      {"who": "팀장님", "text": "그건 내년에 다시 얘기하죠 ㅎㅎ", "time": "오후 4:32"},
      {"me": True, "text": "넵! 올해 건 오늘 마무리할게요", "time": "오후 4:35", "unread": 4}]},
  bgm={"title": "Wonderful Christmastime", "artist": "Paul McCartney", "year": 1979,
       "reason": "회의는 내년으로,<br><em>멋진 크리스마스</em>는 지금."},
  mission={"todo": ["올해 업무 하나 깔끔하게 마무리하기", "내년으로 넘길 건 메모로 정리"], "cta": "'내년에 얘기하죠' 들은 동료,<br><em>여기 태그</em> 👇"},
  merryhood_line="일은 내년으로 미루고,<br><em>연말 기분</em>은 지금 ✨",
  caption="D-8 · '그건 내년에 다시 얘기하죠' 💼\n올해 마지막 회의 국룰. 그래도 하나는 깔끔하게 끝내고 가요.\n같이 회의 들어간 동료 태그 👇", tags="#D8 #직장인공감"),
]

out = Path("days"); out.mkdir(exist_ok=True)
for day in W:
    iso = day.pop("date_iso")
    p = out / f"{iso}.json"
    if (Path("..") / "posts" / iso).exists():
        raise SystemExit(f"posts/{iso} already exists")
    p.write_text(json.dumps(day, ensure_ascii=False, indent=2), encoding="utf-8")
    print("wrote", iso)
