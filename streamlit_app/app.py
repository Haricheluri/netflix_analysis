import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------
# Page Config
# ---------------------------------
st.set_page_config(
page_title="Netflix Dashboard",
layout="wide"
)

# ---------------------------------
# Load Data
# ---------------------------------
df = pd.read_csv(
r"C:\Users\hariharan cheluri\OneDrive\Desktop\Data Science\Projects\netfix-analytics\data\cleaned\cleaned_netflix.csv"
)

# ---------------------------------
# Feature Engineering
# ---------------------------------
df["main_country"] = df["country"].str.split(",").str[0]

genres = df["listed_in"].str.split(", ").explode()
genre_counts = genres.value_counts().head(10)

# ---------------------------------
# Title
# ---------------------------------
st.title("📺 Netflix Data Analytics Dashboard")

# ---------------------------------
# Sidebar Filters
# ---------------------------------
st.sidebar.header("Filters")

selected_type = st.sidebar.multiselect(
"Select Content Type",
df["type"].unique(),
default=df["type"].unique()
)

selected_rating = st.sidebar.multiselect(
"Select Rating",
df["rating"].unique(),
default=df["rating"].unique()
)

filtered_df = df[
(df["type"].isin(selected_type)) &
(df["rating"].isin(selected_rating))
]

# ---------------------------------
# KPI Cards
# ---------------------------------
col1,col2,col3,col4 = st.columns(4)

col1.metric(
"Total Titles",
len(filtered_df)
)

col2.metric(
"Movies",
(filtered_df["type"]=="Movie").sum()
)

col3.metric(
"TV Shows",
(filtered_df["type"]=="TV Show").sum()
)

col4.metric(
"Countries",
filtered_df["main_country"].nunique()
)

# ---------------------------------
# Row 1
# ---------------------------------
c1,c2 = st.columns(2)

with c1:

    type_count = filtered_df["type"].value_counts()

    fig1 = px.pie(
    values=type_count.values,
    names=type_count.index,
    title="Movies vs TV Shows"
    )

    st.plotly_chart(
    fig1,
    use_container_width=True
    )


with c2:

    rating_count = filtered_df["rating"].value_counts()

    fig2 = px.bar(
    x=rating_count.index,
    y=rating_count.values,
    title="Ratings Distribution"
    )

    st.plotly_chart(
    fig2,
    use_container_width=True
    )


# ---------------------------------
# Row 2 Release Trend
# ---------------------------------
year_count = (
filtered_df["release_year"]
.value_counts()
.sort_index()
)

fig3 = px.line(
x=year_count.index,
y=year_count.values,
title="Content Release Trend"
)

st.plotly_chart(
fig3,
use_container_width=True
)


# ---------------------------------
# Row 3
# ---------------------------------
c3,c4 = st.columns(2)

with c3:

    fig4 = px.bar(
    x=genre_counts.values,
    y=genre_counts.index,
    orientation="h",
    title="Top 10 Genres"
    )

    st.plotly_chart(
    fig4,
    use_container_width=True
    )


with c4:

    top_country = (
    filtered_df["main_country"]
    .value_counts()
    .head(10)
    )

    fig5 = px.bar(
    x=top_country.index,
    y=top_country.values,
    title="Top Countries"
    )

    st.plotly_chart(
    fig5,
    use_container_width=True
    )


# ---------------------------------
# Row 4 Duration Analysis
# ---------------------------------
st.subheader("Duration Analysis")

c5,c6 = st.columns(2)

movie_df = filtered_df[
filtered_df["type"]=="Movie"
]

show_df = filtered_df[
filtered_df["type"]=="TV Show"
]


with c5:

    fig6 = px.histogram(
    movie_df,
    x="duration_num",
    nbins=30,
    title="Movie Duration Distribution"
    )

    st.plotly_chart(
    fig6,
    use_container_width=True
    )


with c6:

    fig7 = px.histogram(
    show_df,
    x="duration_num",
    nbins=10,
    title="TV Show Seasons Distribution"
    )

    st.plotly_chart(
    fig7,
    use_container_width=True
    )


# ---------------------------------
# Insights
# ---------------------------------
st.markdown("---")

st.subheader("Key Insights")

st.write("""
• Movies dominate Netflix content library.

• TV-MA is the most common rating.

• Content releases peaked around 2018.

• Most movies are around 90–120 minutes.

• Most TV Shows have 1–2 seasons.
""")

st.markdown("---")
st.write(
"Netflix Analytics Dashboard built with Streamlit + Plotly"
)
