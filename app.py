import streamlit as st
import requests
import pandas as pd

# ==============================
# CONFIGURATION
# ==============================

st.set_page_config(
    page_title="News Dashboard",
    page_icon="📰",
    layout="wide"
)

API_KEY = "cb37d55681ff42929718b8c15a2b2cce"
BASE_URL = "https://newsapi.org/v2/top-headlines"

# ==============================
# SIDEBAR
# ==============================

st.sidebar.title("📰 News Filters")

countries = {
    "India": "in",
    "United States": "us",
    "United Kingdom": "gb",
    "Australia": "au",
    "Canada": "ca",
    "Germany": "de",
    "France": "fr",
    "Japan": "jp",
    "Singapore": "sg"
}

categories = [
    "general",
    "business",
    "entertainment",
    "health",
    "science",
    "sports",
    "technology"
]

selected_country = st.sidebar.selectbox(
    "Select Location",
    list(countries.keys())
)

selected_category = st.sidebar.selectbox(
    "Select Topic",
    categories
)

keyword = st.sidebar.text_input(
    "Search Keyword"
)

article_count = st.sidebar.slider(
    "Number of Articles",
    5,
    50,
    15
)

# ==============================
# FETCH NEWS
# ==============================

def fetch_news():
    params = {
        "country": countries[selected_country],
        "category": selected_category,
        "pageSize": article_count,
        "apiKey": API_KEY
    }

    if keyword:
        params["q"] = keyword

    response = requests.get(BASE_URL, params=params)

    if response.status_code == 200:
        return response.json()
    else:
        return None

# ==============================
# MAIN PAGE
# ==============================

st.title("📰 Advanced News Dashboard")

st.markdown(
    """
    Search and filter top headlines by:
    - 🌍 Location
    - 📂 Topic
    - 🔍 Keywords
    - 📊 Number of Articles
    """
)

if st.button("Fetch News"):

    with st.spinner("Fetching latest news..."):

        data = fetch_news()

        if data and data["status"] == "ok":

            articles = data["articles"]

            st.success(f"Found {len(articles)} articles")

            st.metric(
                "Total Results",
                data["totalResults"]
            )

            for article in articles:

                with st.container():

                    st.markdown("---")

                    if article["urlToImage"]:
                        st.image(
                            article["urlToImage"],
                            use_container_width=True
                        )

                    st.subheader(article["title"])

                    st.write(
                        f"**Source:** {article['source']['name']}"
                    )

                    st.write(
                        article.get(
                            "description",
                            "No description available"
                        )
                    )

                    st.link_button(
                        "Read Full Article",
                        article["url"]
                    )

            # Download Data

            df = pd.DataFrame(articles)

            csv = df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name="news.csv",
                mime="text/csv"
            )

            st.dataframe(df)

        else:
            st.error("Unable to fetch news.")