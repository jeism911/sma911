import csv
from datetime import datetime, timedelta
import random

# 설정값
start_date = datetime(2026, 4, 1)
end_date = datetime(2026, 4, 30)
rows_per_day = 5

categories = ["주방", "패션", "건강", "가전", "식품"]

products = {
    "주방": ["프리미엄 도마 세트", "세라믹 코팅 프라이팬", "스테인리스 냄비 세트", "전기 찜솥", "진공 밀폐용기 14종 세트", "스마트 전기 주전자", "나무 도마 2종 세트", "멀티 쿠커", "유리 밀폐용기 세트", "실리콘 조리도구 세트"],
    "패션": ["여름 린넨 셔츠", "플로럴 롱 원피스", "캐주얼 와이드 팬츠", "데님 재킷", "니트 가디건 2종 세트", "스트라이프 티셔츠", "리넨 슬랙스", "오버핏 블라우스", "크롭 자켓", "여름 트렌치코트"],
    "건강": ["6년근 홍삼 농축액", "눈건강 루테인 플러스", "관절 MSM 글루코사민", "장건강 프로바이오틱스", "초임계 오메가3", "마그네슘 비타민D 세트", "콜라겐 펩타이드", "여성 철분 영양제", "아연 셀레늄 복합제", "비타민C 고함량 1000mg"],
    "가전": ["로봇청소기 프리미엄", "초미세먼지 공기청정기", "의류관리기", "블루투스 노이즈캔슬링 이어폰", "6인용 전기밥솥", "스마트 에어프라이어", "무선 청소기", "세라믹 전기오븐", "4K UHD 모니터", "전동 안마의자"],
    "식품": ["한우 1++ 불고기 세트", "제주 갈치 특선 세트", "경북 꿀 사과 5kg", "유기농 현미쌀 10kg", "국산 들기름 3병 세트", "남해 멸치액젓", "강원도 더덕 세트", "완도 전복 특선", "제철 채소 꾸러미", "국산 잡곡 혼합 세트"]
}

broadcast_times = ["07:00", "10:00", "13:00", "17:00", "20:00"]
hosts = ["김지수", "이민준", "박소연", "최도현", "정유나", "한승민", "오세린", "강태양"]

# 카테고리별 평균 단가 (매출 ÷ 주문수 추정)
avg_price = {
    "주방": 80000,
    "패션": 60000,
    "건강": 40000,
    "가전": 150000,
    "식품": 70000
}

rows = []
current_date = start_date

while current_date <= end_date:
    is_weekend = current_date.weekday() >= 5  # 토(5), 일(6)

    # 오늘 판매 슬롯 5개
    for slot_idx in range(rows_per_day):
        # 카테고리 순환 (날짜 오프셋으로 조금씩 달라짐)
        category_idx = (slot_idx + current_date.day) % 5
        category = categories[category_idx]

        # 호스트 선택 (슬롯별로 고정적이지만 약간의 랜덤)
        host = hosts[(slot_idx + current_date.day) % len(hosts)]

        # 상품 선택
        product = products[category][(slot_idx + current_date.day) % len(products[category])]

        # 방송 시간
        broadcast_time = broadcast_times[slot_idx]

        # 매출 (평일: 5~25M, 주말: 7~30M)
        if is_weekend:
            sales = random.randint(7000000, 30000000)
        else:
            sales = random.randint(5000000, 25000000)

        # 주문 건수 (매출을 단가로 나눔)
        orders = int(sales / avg_price[category]) + random.randint(-2, 2)
        orders = max(1, orders)  # 최소 1건

        rows.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "category": category,
            "product": product,
            "broadcast_time": broadcast_time,
            "sales": sales,
            "orders": orders,
            "host": host
        })

    current_date += timedelta(days=1)

# CSV 파일 작성
output_path = r"c:\jayden\data\sales.csv"
with open(output_path, 'w', newline='', encoding='utf-8-sig') as f:
    writer = csv.DictWriter(f, fieldnames=["date", "category", "product", "broadcast_time", "sales", "orders", "host"])
    writer.writeheader()
    writer.writerows(rows)

print(f"[OK] {output_path} 생성 완료")
print(f"[OK] 총 {len(rows)}행 데이터")
print(f"[OK] 날짜 범위: {rows[0]['date']} ~ {rows[-1]['date']}")
