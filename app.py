
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pymongo import MongoClient

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Food Delivery | Analytics",
    page_icon="",
    layout="wide"
)

# ==================================================
# PROFESSIONAL COLOUR THEME
# ==================================================

BG = "#F4F3ED"
CARD = "#FFFDF8"
GREEN = "#315B4C"
SAGE = "#91A99A"
TERRACOTTA = "#C47B60"
GOLD = "#C5A46D"
TEXT = "#293A34"
MUTED = "#78847D"
GRID = "#E7E5DC"

CHART_COLORS = [GREEN, SAGE, TERRACOTTA, GOLD, "#7D9183"]

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

.stApp {
    background-color: #F4F3ED;
    color: #293A34;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2.2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

h1, h2, h3 {
    font-family: 'Manrope', sans-serif !important;
    color: #293A34 !important;
}

h1 {
    font-size: 32px !important;
    font-weight: 800 !important;
}

h2 {
    font-size: 22px !important;
    font-weight: 700 !important;
}

h3 {
    font-size: 17px !important;
    font-weight: 700 !important;
}

p, label, span {
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stSidebar"] {
    background-color: #E9EDE6;
    border-right: 1px solid #DDE3DA;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] p {
    color: #293A34 !important;
}

[data-testid="stMetric"] {
    background-color: #FFFDF8;
    border: 1px solid #E7E5DC;
    border-radius: 12px;
    padding: 19px 20px;
    box-shadow: 0 2px 8px rgba(41,58,52,0.035);
}

[data-testid="stMetricLabel"] {
    color: #78847D !important;
    font-size: 13px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #315B4C !important;
    font-family: 'Manrope', sans-serif !important;
    font-size: 27px !important;
    font-weight: 800 !important;
}

[data-testid="stMetricDelta"] {
    color: #78847D !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFDF8;
    border: 1px solid #E7E5DC;
    border-radius: 12px;
    padding: 12px;
}

.stButton button,
.stDownloadButton button {
    background-color: #315B4C;
    color: #FFFDF8;
    border: none;
    border-radius: 7px;
    font-weight: 600;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background-color: #244638;
    color: white;
}

hr {
    border-color: #E2E1D8;
}

[data-testid="stDataFrame"] {
    border: 1px solid #E7E5DC;
    border-radius: 9px;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# MONGODB CONNECTION
# ==================================================

@st.cache_data(ttl=60)
def load_data():
    client = MongoClient("mongodb://localhost:27017/")
    db = client["food_delivery_db"]
    collection = db["orders"]

    records = list(collection.find({}, {"_id": 0}))
    return pd.DataFrame(records)

try:
    df = load_data()
except Exception as e:
    st.error(f"Unable to connect to MongoDB: {e}")
    st.stop()

if df.empty:
    st.error("No records found in the orders collection.")
    st.stop()

# ==================================================
# DATA PREPROCESSING
# ==================================================

numeric_columns = [
    "cost_of_the_order",
    "rating",
    "food_preparation_time",
    "delivery_time"
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# ==================================================
# CHART FORMATTING
# ==================================================

def style_chart(fig, ax):
    fig.patch.set_facecolor(CARD)
    ax.set_facecolor(CARD)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(GRID)

    ax.tick_params(colors=MUTED, labelsize=9)
    ax.xaxis.label.set_color(MUTED)
    ax.yaxis.label.set_color(MUTED)

    ax.grid(axis="x", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)

    fig.tight_layout()


# ==================================================
# LIVE ANALYTICAL INSIGHT FUNCTION
# ==================================================

def show_insight(message):
    st.markdown(
        f"""
        <div style="
            background-color: #E9EDE6;
            border-left: 4px solid #315B4C;
            padding: 12px 16px;
            border-radius: 5px;
            margin-top: 8px;
            margin-bottom: 14px;
            color: #293A34;
            font-size: 13px;
            line-height: 1.6;
        ">
            <strong>ANALYTICAL INSIGHT</strong><br>
            {message}
        </div>
        """,
        unsafe_allow_html=True
    )

# ==================================================
# SIDEBAR FILTERS
# ==================================================

st.sidebar.markdown("## FOOD DELIVERY")
st.sidebar.caption("BUSINESS INTELLIGENCE")

st.sidebar.markdown("---")
st.sidebar.markdown("### Data Filters")

filtered_df = df.copy()

if "cuisine_type" in df.columns:
    cuisine_options = sorted(df["cuisine_type"].dropna().unique())

    selected_cuisines = st.sidebar.multiselect(
        "Cuisine Category",
        cuisine_options,
        default=cuisine_options
    )

    filtered_df = filtered_df[
        filtered_df["cuisine_type"].isin(selected_cuisines)
    ]

if "day_of_the_week" in df.columns:
    day_options = sorted(df["day_of_the_week"].dropna().unique())

    selected_days = st.sidebar.multiselect(
        "Day Type",
        day_options,
        default=day_options
    )

    filtered_df = filtered_df[
        filtered_df["day_of_the_week"].isin(selected_days)
    ]

st.sidebar.markdown("---")
st.sidebar.caption("DATA SOURCE")
st.sidebar.caption("MongoDB · food_delivery_db")
st.sidebar.caption("Collection · orders")

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

# ==================================================
# HEADER
# ==================================================

header_left, header_right = st.columns([3, 1])

with header_left:
    st.markdown("# Food Delivery Analytics")
    st.caption(
        "Business intelligence dashboard | Restaurant performance "
        "and customer behaviour"
    )

with header_right:
    st.markdown(
        "<div style='text-align:right; color:#78847D; "
        "font-size:12px; padding-top:20px;'>"
        "LIVE DATABASE CONNECTION<br>"
        "<span style='color:#315B4C; font-weight:700;'>"
        "● MONGODB CONNECTED</span></div>",
        unsafe_allow_html=True
    )

st.divider()

# ==================================================
# KPI CARDS
# ==================================================

st.markdown("## Business Overview")

total_orders = len(filtered_df)

total_revenue = filtered_df["cost_of_the_order"].sum()

average_order = filtered_df["cost_of_the_order"].mean()

average_rating = filtered_df["rating"].mean()

k1, k2, k3, k4 = st.columns(4)

with k1:
    st.metric("TOTAL ORDERS", f"{total_orders:,}")

with k2:
    st.metric("TOTAL REVENUE", f"${total_revenue:,.2f}")

with k3:
    st.metric(
        "AVERAGE ORDER VALUE",
        f"${average_order:.2f}" if pd.notna(average_order) else "N/A"
    )

with k4:
    st.metric(
        "CUSTOMER RATING",
        f"{average_rating:.2f} / 5" if pd.notna(average_rating) else "N/A"
    )

st.write("")

# ==================================================
# RESTAURANT AND CUISINE ANALYSIS
# ==================================================

st.markdown("## Restaurant Performance")

left, right = st.columns(2)

with left:
    with st.container(border=True):
        st.markdown("### Orders by Cuisine")
        st.caption("Distribution of orders across cuisine categories")

        cuisine_orders = (
            filtered_df.groupby("cuisine_type")
            .size()
            .sort_values(ascending=True)
        )

        fig, ax = plt.subplots(figsize=(7, 5))

        bars = ax.barh(
            cuisine_orders.index,
            cuisine_orders.values,
            color=GREEN,
            height=0.62
        )

        style_chart(fig, ax)
        ax.set_xlabel("Number of Orders")
        ax.set_ylabel("")

        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

        # LIVE COMMENT 1
        top_cuisine = cuisine_orders.idxmax()
        top_count = int(cuisine_orders.max())
        share = (top_count / cuisine_orders.sum()) * 100

        show_insight(
            f"{top_cuisine} leads order volume with {top_count} orders, "
            f"accounting for {share:.1f}% of orders across the selected cuisines."
        )

with right:
    with st.container(border=True):
        st.markdown("### Top 10 Restaurants")
        st.caption("Restaurants ranked by order volume")

        restaurant_orders = (
            filtered_df.groupby("restaurant_name")
            .size()
            .sort_values(ascending=True)
            .tail(10)
        )

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.barh(
            restaurant_orders.index,
            restaurant_orders.values,
            color=TERRACOTTA,
            height=0.62
        )

        style_chart(fig, ax)
        ax.set_xlabel("Number of Orders")
        ax.set_ylabel("")

        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

        # LIVE COMMENT 2
        top_restaurant = restaurant_orders.idxmax()
        top_restaurant_orders = int(restaurant_orders.max())

        show_insight(
            f"{top_restaurant} ranks first among the displayed restaurants "
            f"with {top_restaurant_orders} orders."
        )

# ==================================================
# REVENUE AND CUSTOMER RATINGS
# ==================================================

st.markdown("## Revenue & Customer Insights")

left, right = st.columns(2)

with left:
    with st.container(border=True):
        st.markdown("### Revenue by Cuisine")
        st.caption("Total order value generated by each cuisine")

        revenue = (
            filtered_df.groupby("cuisine_type")["cost_of_the_order"]
            .sum()
            .sort_values(ascending=True)
        )

        fig, ax = plt.subplots(figsize=(7, 5))

        ax.barh(
            revenue.index,
            revenue.values,
            color=SAGE,
            height=0.62
        )

        style_chart(fig, ax)
        ax.set_xlabel("Revenue ($)")
        ax.set_ylabel("")

        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

        # LIVE COMMENT 3
        best_revenue_cuisine = revenue.idxmax()
        highest_revenue = revenue.max()

        show_insight(
            f"{best_revenue_cuisine} generates the highest order value "
            f"at ${highest_revenue:,.2f}."
        )

with right:
    with st.container(border=True):
        st.markdown("### Customer Rating Distribution")
        st.caption("Distribution of available customer ratings")

        ratings = filtered_df["rating"].dropna()

        if not ratings.empty:
            rating_counts = ratings.value_counts().sort_index()

            fig, ax = plt.subplots(figsize=(7, 5))

            ax.bar(
                rating_counts.index.astype(str),
                rating_counts.values,
                color=GOLD,
                width=0.58
            )

            style_chart(fig, ax)
            ax.set_xlabel("Customer Rating")
            ax.set_ylabel("Number of Orders")
            ax.grid(axis="x", visible=False)

            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

            # LIVE COMMENT 4
            most_common_rating = ratings.mode().iloc[0]
            rating_percentage = (ratings == most_common_rating).mean() * 100

            show_insight(
                f"The most frequently recorded rating is {most_common_rating}, "
                f"representing {rating_percentage:.1f}% of rated orders."
            )
        else:
            st.info("No numerical ratings available.")

# ==================================================
# DELIVERY ANALYSIS
# ==================================================

st.markdown("## Operational Analysis")

left, right = st.columns(2)

with left:
    with st.container(border=True):
        st.markdown("### Preparation vs Delivery Time")
        st.caption("Average time in minutes")

        time_values = pd.Series({
            "Food Preparation": filtered_df["food_preparation_time"].mean(),
            "Delivery": filtered_df["delivery_time"].mean()
        }).dropna()

        fig, ax = plt.subplots(figsize=(7, 4.5))

        ax.bar(
            time_values.index,
            time_values.values,
            color=[GREEN, TERRACOTTA],
            width=0.48
        )

        style_chart(fig, ax)
        ax.set_ylabel("Average Minutes")
        ax.grid(axis="x", visible=False)

        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

        # LIVE COMMENT 5
        prep_time = time_values.get("Food Preparation", float("nan"))
        delivery_time = time_values.get("Delivery", float("nan"))

        show_insight(
            f"Average food preparation time is {prep_time:.1f} minutes, "
            f"while average delivery time is {delivery_time:.1f} minutes."
        )

with right:
    with st.container(border=True):
        st.markdown("### Weekday vs Weekend")
        st.caption("Order volume by day category")

        day_counts = filtered_df["day_of_the_week"].value_counts()

        fig, ax = plt.subplots(figsize=(7, 4.5))

        ax.bar(
            day_counts.index,
            day_counts.values,
            color=[GREEN, TERRACOTTA][:len(day_counts)],
            width=0.48
        )

        style_chart(fig, ax)
        ax.set_ylabel("Number of Orders")
        ax.grid(axis="x", visible=False)

        st.pyplot(fig, use_container_width=True)
        plt.close(fig)

        # LIVE COMMENT 6
        busiest_day = day_counts.idxmax()
        busiest_count = int(day_counts.max())
        day_share = (busiest_count / day_counts.sum()) * 100

        show_insight(
            f"{busiest_day} has the highest order volume with "
            f"{busiest_count} orders ({day_share:.1f}% of the selected records)."
        )

# ==================================================
# DATA TABLE
# ==================================================

st.markdown("## Order Records")

with st.container(border=True):
    st.caption("Preview of records retrieved from MongoDB")

    st.dataframe(
        filtered_df.head(20),
        use_container_width=True,
        hide_index=True
    )

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Filtered Data (CSV)",
        data=csv,
        file_name="food_delivery_analysis.csv",
        mime="text/csv"
    )

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    "<div style='text-align:center; color:#78847D; font-size:12px;'>"
    "FOOD DELIVERY ANALYTICS SYSTEM<br>"
    "MongoDB · Python · Pandas · Streamlit"
    "</div>",
    unsafe_allow_html=True
)
