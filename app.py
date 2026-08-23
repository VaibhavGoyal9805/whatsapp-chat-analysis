import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import preprocessor
import analysis_helper as helper

st.set_page_config(layout="wide")

st.title("Advanced WhatsApp Chat Analyzer")

uploaded_file = st.file_uploader("Upload WhatsApp Chat Export (.txt)")

if uploaded_file:

    data = uploaded_file.read().decode("utf-8")

    @st.cache_data
    def load_data(data):
        return preprocessor.preprocess(data)

    df = load_data(data)

    user_list = df['user'].unique().tolist()
    user_list.sort()
    user_list.insert(0, "Overall")

    selected_user = st.sidebar.selectbox("Select User", user_list)

    view = st.sidebar.radio(
        "Select Analysis View",
        ["Overview", "Word Analysis", "Emoji Analysis",
         "Timeline", "Heatmap", "User Activity"]
    )

    # ---------------- OVERVIEW ----------------
    if view == "Overview":

        m, w, media, links = helper.fetch_basic_stats(selected_user, df)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Messages", m)
        col2.metric("Words", w)
        col3.metric("Media", media)
        col4.metric("Links", links)

    # ---------------- WORD ANALYSIS ----------------
    elif view == "Word Analysis":

        stop_words = open("stop_hinglish.txt").read().splitlines()
        top_words = helper.word_analysis(selected_user, df, stop_words)

        fig, ax = plt.subplots()
        ax.barh(top_words.index, top_words.values)
        ax.invert_yaxis()
        st.pyplot(fig)

    # ---------------- EMOJI ANALYSIS ----------------
    elif view == "Emoji Analysis":

        emojis = helper.emoji_analysis(selected_user, df)

        fig, ax = plt.subplots()
        ax.bar(emojis.index.astype(str), emojis.values)
        plt.xticks(rotation=90)
        st.pyplot(fig)

    # ---------------- TIMELINE ----------------
    elif view == "Timeline":

        timeline = helper.monthly_timeline(selected_user, df)

        fig, ax = plt.subplots()
        ax.plot(timeline['time'], timeline['message'])
        plt.xticks(rotation=45)
        st.pyplot(fig)

    # ---------------- HEATMAP ----------------
    elif view == "Heatmap":

        heatmap_data = helper.activity_heatmap(selected_user, df)

        fig, ax = plt.subplots()
        im = ax.imshow(heatmap_data)
        plt.colorbar(im)
        st.pyplot(fig)

    # ---------------- USER ACTIVITY ----------------
    elif view == "User Activity":

        active, percent = helper.most_active_users(df)

        fig, ax = plt.subplots()
        ax.bar(active.index, active.values)
        plt.xticks(rotation=45)
        st.pyplot(fig)