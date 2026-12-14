
import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from io import BytesIO

st.set_page_config(
    page_title="Book Analytics Dashboard",
    page_icon="📚",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f7f8fc;
}
[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
h1, h2, h3 {
    color: #252b45;
}
</style>
""", unsafe_allow_html=True)

BASE_URL = "https://books.toscrape.com/index.html"

@st.cache_data(show_spinner=False)
def scrape_books():
    books = []
    current_url = BASE_URL
    page_count = 0

    while current_url:
        response = requests.get(current_url, timeout=20)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        articles = soup.find_all("article", class_="product_pod")

        for article in articles:
            title_tag = article.select_one("h3 a")
            price_tag = article.select_one(".price_color")
            stock_tag = article.select_one(".availability")

            title = (
                title_tag.get("title", title_tag.get_text(strip=True))
                if title_tag else "Unknown"
            )

            price_text = (
                price_tag.get_text(strip=True)
                if price_tag else "N/A"
            )

            availability = (
                stock_tag.get_text(" ", strip=True)
                if stock_tag else "N/A"
            )

            try:
                price = float(
                    price_text.replace("£", "").replace("Â", "").strip()
                )
            except ValueError:
                price = None

            books.append({
                "Title": title,
                "Price": price,
                "Availability": availability
            })

        page_count += 1

        next_page = soup.select_one("li.next a")

        if next_page:
            current_url = urljoin(current_url, next_page["href"])
        else:
            current_url = None

    return pd.DataFrame(books), page_count


st.title("📚 Book Analytics Dashboard")
st.caption("Python Web Scraping | Data Analysis | Interactive Visualization")

with st.sidebar:
    st.header("⚙️ Controls")
    st.write("Collect book information from Books to Scrape.")

    scrape_button = st.button(
        "🔄 Scrape Latest Data",
        use_container_width=True
    )

    st.divider()
    st.info("Data source: Books to Scrape")

if "books" not in st.session_state:
    st.session_state.books = None
    st.session_state.pages = 0

if scrape_button:
    try:
        with st.spinner("Scraping all book pages..."):
            df, pages = scrape_books()

        if df.empty:
            st.warning("No book records were found.")
        else:
            st.session_state.books = df
            st.session_state.pages = pages
            df.to_excel("books.xlsx", index=False)
            df.to_csv("books.csv", index=False)
            st.success(f"Successfully scraped {len(df)} books!")

    except requests.exceptions.RequestException as error:
        st.error(f"Website connection error: {error}")
    except Exception as error:
        st.error(f"Unexpected error: {error}")

if st.session_state.books is None:
    st.info("Click 'Scrape Latest Data' in the sidebar to load book information.")
    st.stop()

df = st.session_state.books.copy()
valid_prices = df.dropna(subset=["Price"])

if valid_prices.empty:
    st.warning("No valid book prices are available for analysis.")
    st.stop()

total_books = len(df)
average_price = valid_prices["Price"].mean()
minimum_price = valid_prices["Price"].min()
maximum_price = valid_prices["Price"].max()

st.subheader("📊 Dashboard Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Books", f"{total_books:,}")
c2.metric("Average Price", f"£{average_price:.2f}")
c3.metric("Lowest Price", f"£{minimum_price:.2f}")
c4.metric("Highest Price", f"£{maximum_price:.2f}")

st.divider()

st.subheader("📈 Price Analysis")

left, right = st.columns(2)

with left:
    fig = px.histogram(
        valid_prices,
        x="Price",
        nbins=20,
        title="Book Price Distribution",
        labels={"Price": "Price (£)"},
        color_discrete_sequence=["#6c63ff"]
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    fig = px.box(
        valid_prices,
        y="Price",
        title="Book Price Spread",
        color_discrete_sequence=["#00a896"]
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("📚 Book Availability")

availability = df["Availability"].value_counts().reset_index()
availability.columns = ["Availability", "Count"]

fig = px.pie(
    availability,
    names="Availability",
    values="Count",
    title="Availability Distribution",
    hole=0.45
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("🔎 Search and Filter Books")

search = st.text_input("Search by book title")

min_price = float(valid_prices["Price"].min())
max_price = float(valid_prices["Price"].max())

if min_price == max_price:
    selected_range = (min_price, max_price)
    st.caption(f"All available books have a price of £{min_price:.2f}.")
else:
    selected_range = st.slider(
        "Select book price range (£)",
        min_value=min_price,
        max_value=max_price,
        value=(min_price, max_price)
    )

filtered = df[
    df["Price"].between(selected_range[0], selected_range[1])
    | df["Price"].isna()
]

if search:
    filtered = filtered[
        filtered["Title"].str.contains(search, case=False, na=False)
    ]

st.dataframe(filtered, use_container_width=True, hide_index=True)

st.caption(f"Showing {len(filtered)} of {total_books} books")

st.divider()

st.subheader("⬇️ Download Reports")

excel_buffer = BytesIO()
with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="Books")

d1, d2 = st.columns(2)

with d1:
    st.download_button(
        "📥 Download Excel",
        data=excel_buffer.getvalue(),
        file_name="books.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True
    )

with d2:
    st.download_button(
        "📥 Download CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="books.csv",
        mime="text/csv",
        use_container_width=True
    )

st.divider()
st.caption("Built using Python, Streamlit, Pandas, BeautifulSoup and Plotly.")
