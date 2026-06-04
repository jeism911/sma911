import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="홈앤쇼핑 일일 매출 현황", layout="wide")

st.title("홈앤쇼핑 일일 매출 현황")

# 데이터 로드
@st.cache_data
def load_data():
    df = pd.read_csv("data/sales.csv", parse_dates=["date"])
    return df

df = load_data()

# 날짜 정보
today = df["date"].max()
yesterday = today - pd.Timedelta(days=1)

# 오늘과 어제 매출
today_sales = df[df["date"] == today]["sales"].sum()
yesterday_sales = df[df["date"] == yesterday]["sales"].sum()
delta_pct = ((today_sales - yesterday_sales) / yesterday_sales * 100) if yesterday_sales > 0 else 0

# 포맷 함수
def format_won(n):
    return f"₩{n:,.0f}"

# KPI 카드
st.markdown("### 📊 주요 지표")
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="오늘 매출", value=format_won(today_sales))

with col2:
    st.metric(label="어제 매출", value=format_won(yesterday_sales))

with col3:
    st.metric(label="어제 대비 증감률", value=f"{delta_pct:+.1f}%", delta=f"{delta_pct:+.1f}%")

st.markdown("---")

# 일별 매출 데이터 준비
daily_sales = df.groupby("date")["sales"].sum().reset_index()
daily_sales.columns = ["date", "sales"]

# 카테고리별 매출 데이터 준비
category_sales = df.groupby("category")["sales"].sum().reset_index()
category_sales.columns = ["category", "sales"]

# 차트 레이아웃
left_col, right_col = st.columns([3, 2])

# 일별 매출 추이 (선 차트)
with left_col:
    fig_line = px.line(
        daily_sales,
        x="date",
        y="sales",
        markers=True,
        title="일별 매출 추이",
        labels={"date": "날짜", "sales": "매출(원)"}
    )

    fig_line.update_traces(
        line=dict(color="#4C72B0", width=2),
        marker=dict(size=6, color="#4C72B0")
    )

    fig_line.update_layout(
        font=dict(family="Malgun Gothic, AppleGothic, sans-serif", size=11),
        hovermode="x unified",
        plot_bgcolor="rgba(240,240,240,0.5)",
        yaxis=dict(
            tickprefix="₩",
            tickformat=",",
            gridcolor="rgba(200,200,200,0.3)"
        ),
        height=400
    )

    st.plotly_chart(fig_line, use_container_width=True)

# 카테고리별 매출 비중 (파이 차트)
with right_col:
    fig_pie = px.pie(
        category_sales,
        values="sales",
        names="category",
        title="카테고리별 매출 비중",
        color_discrete_sequence=px.colors.qualitative.Pastel
    )

    fig_pie.update_traces(
        textposition="inside",
        textinfo="label+percent",
        hovertemplate="<b>%{label}</b><br>매출: ₩%{value:,.0f}<br>비중: %{percent}<extra></extra>"
    )

    fig_pie.update_layout(
        font=dict(family="Malgun Gothic, AppleGothic, sans-serif", size=11),
        height=400
    )

    st.plotly_chart(fig_pie, use_container_width=True)

# 세부 데이터
st.markdown("---")
st.markdown("### 📋 데이터 요약")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric("전체 매출", format_won(df["sales"].sum()))

with col2:
    st.metric("전체 주문", f"{df['orders'].sum():,.0f}건")

with col3:
    st.metric("평균 매출", format_won(df["sales"].mean()))

with col4:
    st.metric("카테고리 수", len(df["category"].unique()))

with col5:
    st.metric("방송 호스트 수", len(df["host"].unique()))
