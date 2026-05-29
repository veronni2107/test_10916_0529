import streamlit as st

# 1. 웹페이지 기본 설정
st.set_page_config(page_title="디지털 자판기", page_icon="🥤", layout="centered")

# 2. 세션 상태(Session State) 초기화 (새로고침되어도 데이터 유지)
if "balance" not in st.session_state:
    st.session_state.balance = 0  # 투입된 총 금액

if "inventory" not in st.session_state:
    # 자판기 상품 리스트 (상품명: [가격, 재고, 아이콘])
    st.session_state.inventory = {
        "콜라": [1500, 5, "🥤"],
        "사이다": [1400, 3, "🥛"],
        "감귤주스": [1200, 4, "🍊"],
        "생수": [800, 10, "💧"],
        "이온음료": [1300, 2, "⚡"],
    }

if "history" not in st.session_state:
    st.session_state.history = []  # 구매 내역 저장

# --- 앱 화면 구성 시작 ---
st.title("🥤 스트림릿 디지털 자판기")
st.write("원하는 동전/지폐를 넣고 음료수를 선택하세요!")

st.markdown("---")

# 3. 금액 투입 섹션
st.subheader("💰 1단계: 금액 투입하기")
col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("🪙 +100원", use_container_width=True):
        st.session_state.balance += 100
with col2:
    if st.button("🪙 +500원", use_container_width=True):
        st.session_state.balance += 500
with col3:
    if st.button("💵 +1,000원", use_container_width=True):
        st.session_state.balance += 1000
with col4:
    if st.button("💵 +5,000원", use_container_width=True):
        st.session_state.balance += 5000

# 현재 잔액 표시 (눈에 띄게 큰 글씨로)
st.metric(label="현재 투입 금액 (잔액)", value=f"{st.session_state.balance:,} 원")

st.markdown("---")

# 4. 상품 선택 섹션
st.subheader("🛒 2단계: 음료수 선택하기")

# 상품들을 가로로 배치하기 위해 컬럼 생성
cols = st.columns(len(st.session_state.inventory))

for idx, (item_name, info) in enumerate(st.session_state.inventory.items()):
    price, stock, icon = info
    
    with cols[idx]:
        # 상품 카드 디자인
        st.markdown(f"### {icon}\n**{item_name}**")
        st.write(f"가격: {price:,}원")
        
        if stock > 0:
            st.write(f"재고: {stock}개")
            # 잔액이 부족하면 버튼 비활성화
            disabled = st.session_state.balance < price
            
            if st.button(f"구매", key=item_name, disabled=disabled, use_container_width=True):
                # 구매 처리
                st.session_state.balance -= price
                st.session_state.inventory[item_name][1] -= 1  # 재고 차감
                st.session_state.history.append(f"{icon} {item_name} 구매 완료 (-{price:,}원)")
                st.rerun()  # 화면 즉시 갱신
        else:
            st.error("품절 ❌")

st.markdown("---")

# 5. 잔돈 반환 및 구매 내역 섹션
st.subheader("⚙️ 3단계: 마무리")
col_return, col_reset = st.columns(2)

with col_return:
    if st.button("🛑 잔돈 반환하기", type="primary", use_container_width=True):
        if st.session_state.balance > 0:
            st.success(f"거스름돈 **{st.session_state.balance:,}원**이 반환되었습니다. 감사합니다!")
            st.session_state.balance = 0
        else:
            st.warning("반환할 잔액이 없습니다.")

with col_reset:
    if st.button("🔄 자판기 재고 채우기 (초기화)", use_container_width=True):
        st.session_state.balance = 0
        st.session_state.inventory = {
            "콜라": [1500, 5, "🥤"],
            "사이다": [1400, 3, "🥛"],
            "감귤주스": [1200, 4, "🍊"],
            "생수": [800, 10, "💧"],
            "이온음료": [1300, 2, "⚡"],
        }
        st.session_state.history = []
        st.rerun()

# 최하단에 실시간 구매 로그 출력
if st.session_state.history:
    with st.expander("📄 최근 구매 내역 보기", expanded=True):
        for log in reversed(st.session_state.history):
            st.write(log)