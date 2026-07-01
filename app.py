import streamlit as st
import pandas as pd
import feedparser

# 1. 페이지 설정
st.set_page_config(page_title="재난 및 안전 정보 현황", layout="wide")

# 2. 데이터 로드
df_disaster = pd.read_csv('재난발생_현황.csv')
df_safety = pd.read_csv('안전시설_현황.csv')

# 3. UI 구성
st.title("🚨 재난 발생 및 안전시설 통합 현황")

# 필터링
st.sidebar.header("필터 설정")
selected_type = st.sidebar.multiselect("재난유형 필터", df_disaster['재난유형'].unique())
filtered_df = df_disaster
if selected_type:
    filtered_df = df_disaster[df_disaster['재난유형'].isin(selected_type)]

# 결과 건수 표시
st.write(f"### 결과 {len(filtered_df)}건")

# 데이터 표시 (카드 형태)
for _, row in filtered_df.iterrows():
    with st.container(border=True):
        st.subheader(f"{row['재난유형']} - {row['발생지역']}")
        st.write(f"날짜: {row['발생일자']} | 피해금액: {row['피해금액_만원']:,}만원")

# 안전시설 통계 요약
st.divider()
st.header("🏢 지역별 안전시설 현황")
summary = df_safety.groupby('지역')['시설유형'].count()
st.bar_chart(summary)

# RSS 피드
st.divider()
st.header("📰 최신 재난 안전 소식 (korea.kr)")
feed = feedparser.parse("https://www.korea.kr/rss/policy.xml")
for entry in feed.entries[:5]:
    st.markdown(f"- [{entry.title}]({entry.link})")