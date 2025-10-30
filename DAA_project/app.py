import streamlit as st
import json
from news_optimizer import get_top_k_news

# Load news from data/news.json
def load_news():
    try:
        with open("data/news.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

st.set_page_config(page_title="AI News Optimizer", layout="wide")

st.title("🧠 AI-Driven News Feed Optimizer")
st.markdown("Optimize your news feed using a smart algorithm based on your interests!")

keywords = st.text_input("🔍 Enter keywords (comma separated):", "AI, Technology, Space, Security")
k = st.slider("📰 Number of top news to display:", 1, 20, 10)

if st.button("Optimize Feed"):
    news_list = load_news()
    keyword_list = [kw.strip() for kw in keywords.split(",") if kw.strip()]
    
    if not news_list:
        st.warning("No news data found. Please run the news generator first.")
    else:
        top_news = get_top_k_news(news_list, keyword_list, k)
        
        st.subheader(f"Top {k} News Articles 📈")
        for i, news in enumerate(top_news, 1):
            st.markdown(f"### {i}. {news['title']}")
            st.markdown(f"**Description:** {news['description']}")
            st.markdown(f"🧲 **Popularity**: {news['popularity']} &nbsp;&nbsp; ⏰ **Recency**: {news['recency']} days ago")
            st.markdown("---")
