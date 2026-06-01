import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Freekey AI Dashboard",
    layout="wide"
)

# =========================
# LOAD DATA
# =========================

CSV_FILE = "question_analytics.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(CSV_FILE)

    df["Subject"] = df["Subject"].fillna("Blank")
    df["Chapter"] = df["Chapter"].fillna("Blank")
    df["Topic"] = df["Topic"].fillna("Blank")

    return df

df = load_data()

# =========================
# HEADER
# =========================

st.title("🚀 Freekey Intelligence Dashboard")

# =========================
# KPIs
# =========================

total_questions = int(df["Topic Count"].sum())
total_subjects = df["Subject"].nunique()
total_chapters = df["Chapter"].nunique()
total_topics = df["Topic"].nunique()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Questions", total_questions)
c2.metric("Subjects", total_subjects)
c3.metric("Chapters", total_chapters)
c4.metric("Topics", total_topics)

# =========================
# FILTERS
# =========================

st.sidebar.header("Filters")

subjects = sorted(df["Subject"].unique())

selected_subject = st.sidebar.selectbox(
    "Subject",
    ["All"] + subjects
)

if selected_subject != "All":
    df = df[df["Subject"] == selected_subject]

chapters = sorted(df["Chapter"].unique())

selected_chapter = st.sidebar.selectbox(
    "Chapter",
    ["All"] + chapters
)

if selected_chapter != "All":
    df = df[df["Chapter"] == selected_chapter]

search = st.sidebar.text_input(
    "Search Topic"
)

if search:
    df = df[
        df["Topic"]
        .str.contains(
            search,
            case=False,
            na=False
        )
    ]

# =========================
# SUBJECT RANKING
# =========================

st.header("📚 Subject Ranking")

subject_rank = (
    df.groupby("Subject")["Subject Count"]
    .max()
    .reset_index()
    .sort_values(
        "Subject Count",
        ascending=False
    )
)

st.dataframe(
    subject_rank,
    use_container_width=True
)

# =========================
# TREEMAP
# =========================

st.header("🌳 Subject Distribution")

fig = px.treemap(
    subject_rank,
    path=["Subject"],
    values="Subject Count"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================
# CHAPTER RANKING
# =========================

st.header("📖 Top Chapters")

chapter_rank = (
    df.groupby(
        ["Subject", "Chapter"]
    )["Chapter Count"]
    .max()
    .reset_index()
    .sort_values(
        "Chapter Count",
        ascending=False
    )
)

st.dataframe(
    chapter_rank.head(50),
    use_container_width=True
)

# =========================
# TOP TOPICS
# =========================

st.header("🔥 Top 50 Topics")

top_topics = (
    df.sort_values(
        "Topic Count",
        ascending=False
    )
    .head(50)
)

fig2 = px.bar(
    top_topics,
    x="Topic Count",
    y="Topic",
    orientation="h"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# =========================
# LOW COVERAGE
# =========================

st.header("⚠️ Gap Analysis")

gap_topics = df[
    df["Topic Count"] <= 2
]

st.dataframe(
    gap_topics,
    use_container_width=True
)

# =========================
# LEAST TOPICS
# =========================

st.header("📉 Bottom 50 Topics")

least_topics = (
    df.sort_values(
        "Topic Count"
    )
    .head(50)
)

st.dataframe(
    least_topics,
    use_container_width=True
)

# =========================
# AI INSIGHTS
# =========================

st.header("🤖 AI Insights")

top_topic = (
    df.sort_values(
        "Topic Count",
        ascending=False
    )
    .iloc[0]
)

weak_topic = (
    df.sort_values(
        "Topic Count"
    )
    .iloc[0]
)

st.success(
    f"Most Important Topic: "
    f"{top_topic['Topic']} "
    f"({top_topic['Topic Count']} questions)"
)

st.warning(
    f"Lowest Coverage Topic: "
    f"{weak_topic['Topic']} "
    f"({weak_topic['Topic Count']} questions)"
)