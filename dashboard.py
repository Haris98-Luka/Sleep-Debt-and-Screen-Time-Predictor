import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


@st.cache_data
def get_dummy_data(n=300):
    rng = np.random.default_rng(42)
    screen = rng.uniform(2, 12, n).round(1)
    stress = rng.choice(["Low", "Medium", "High"], n)
    bonus = pd.Series(stress).map({"Low": 0, "Medium": 0.3, "High": 0.7}).values
    sleep = np.clip(8.5 - 0.25 * screen - bonus + rng.normal(0, 0.6, n), 3.5, 9.5)
    df = pd.DataFrame(
        {
            "age": rng.integers(18, 36, n),
            "screen_time": screen,
            "stress_level": stress,
            "sleep_hours": sleep.round(1),
        }
    )
    df["sleep_debt"] = (8 - df["sleep_hours"]).clip(lower=0).round(1)
    return df


def fake_prediction(screen, stress):
    bonus = {"Low": 0, "Medium": 0.4, "High": 0.9}[stress]
    return round(max(0.0, 0.2 * screen + bonus - 0.5), 1)


def page_overview(df):
    st.title("Overview")
    c1, c2, c3 = st.columns(3)
    c1.metric("Users", len(df))
    c2.metric("Avg screen time", f"{df['screen_time'].mean():.1f} h")
    c3.metric("Avg sleep debt", f"{df['sleep_debt'].mean():.1f} h")
    st.dataframe(df.head(10), use_container_width=True)


def page_charts(df):
    st.title("Charts")
    stress = st.selectbox("Stress level", ["All", "Low", "Medium", "High"])
    if stress != "All":
        df = df[df["stress_level"] == stress]

    st.plotly_chart(
        px.scatter(df, x="screen_time", y="sleep_hours", title="Screen time vs sleep"),
        use_container_width=True,
    )
    st.plotly_chart(
        px.histogram(df, x="sleep_debt", title="Sleep debt distribution"),
        use_container_width=True,
    )


def page_predict():
    st.title("Predict Sleep Debt")
    screen = st.slider("Daily screen time (hours)", 0.0, 16.0, 6.0, 0.5)
    stress = st.selectbox("Stress level", ["Low", "Medium", "High"])

    if st.button("Predict"):
        debt = fake_prediction(screen, stress)
        st.metric("Predicted sleep debt", f"{debt} hours")
        if debt < 1:
            st.success("Low sleep debt")
        elif debt < 2:
            st.warning("Medium sleep debt")
        else:
            st.error("High sleep debt")
        st.caption("Demo result only. A real model will replace this later.")


def show_dashboard():
    df = get_dummy_data()
    page = st.sidebar.radio("Menu", ["Overview", "Charts", "Predict"])

    if page == "Overview":
        page_overview(df)
    elif page == "Charts":
        page_charts(df)
    else:
        page_predict()