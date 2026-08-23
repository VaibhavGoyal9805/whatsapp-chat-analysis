from urlextract import URLExtract
from wordcloud import WordCloud
import pandas as pd
import emoji
import numpy as np

extract = URLExtract()


# -----------------------
# BASIC STATS
# -----------------------
def fetch_basic_stats(user, df):

    if user != "Overall":
        df = df[df['user'] == user]

    messages = df.shape[0]
    words = df['message'].str.split().explode().shape[0]
    media = df[df['message'] == '<Media omitted>\n'].shape[0]
    links = df['message'].apply(lambda x: extract.find_urls(x)).explode().dropna().shape[0]

    return messages, words, media, links


# -----------------------
# WORD ANALYSIS
# -----------------------
def word_analysis(user, df, stop_words):

    if user != "Overall":
        df = df[df['user'] == user]

    temp = df[df['user'] != 'group_notification']

    words = temp['message'].str.lower().str.split().explode()
    words = words[~words.isin(stop_words)]
    words = words[words.str.len() > 2]

    return words.value_counts().head(20)


# -----------------------
# EMOJI ANALYSIS
# -----------------------
def emoji_analysis(user, df):

    if user != "Overall":
        df = df[df['user'] == user]

    emojis = df['message'].apply(
        lambda x: [c for c in x if c in emoji.EMOJI_DATA]
    ).explode()

    return emojis.value_counts().head(20)


# -----------------------
# MONTHLY TIMELINE
# -----------------------
def monthly_timeline(user, df):

    if user != "Overall":
        df = df[df['user'] == user]

    timeline = df.groupby(['year', 'month_num', 'month'])['message'] \
                 .count() \
                 .reset_index()

    timeline.sort_values(['year', 'month_num'], inplace=True)
    timeline['time'] = timeline['month'] + "-" + timeline['year'].astype(str)

    return timeline


# -----------------------
# DAILY ACTIVITY
# -----------------------
def daily_activity(user, df):

    if user != "Overall":
        df = df[df['user'] == user]

    return df['day_name'].value_counts()


# -----------------------
# HOURLY HEATMAP DATA
# -----------------------
def activity_heatmap(user, df):

    if user != "Overall":
        df = df[df['user'] == user]

    return df.pivot_table(
        index='day_name',
        columns='hour',
        values='message',
        aggfunc='count'
    ).fillna(0)


# -----------------------
# MOST ACTIVE USERS
# -----------------------
def most_active_users(df):
    x = df['user'].value_counts().head(10)
    percent = (df['user'].value_counts() / df.shape[0]) * 100
    return x, percent.head(10)