import streamlit as st
import plotly.express as px
import glob

st.title("Diary Tone")
filepaths = sorted(glob.glob("diary/*.txt"))

from nltk.sentiment import SentimentIntensityAnalyzer
analyzer = SentimentIntensityAnalyzer()
positivity = []
negativity = []
for filepath in filepaths:
    with open(filepath) as file:
        content = file.read()
    score = analyzer.polarity_scores(content)
    positivity.append(score["pos"])
    negativity.append(score["neg"])

dates = [name.strip(f"diary/\ ").strip(".txt") for name in filepaths]

st.subheader("Positivity")
pos_figure = px.line(x=dates, y=positivity, labels={"x": "Date", "y": "Positivity"})
st.plotly_chart(pos_figure)


st.subheader("Negativity")
pos_figure = px.line(x=dates, y=negativity, labels={"x": "Date", "y": "Negativity"})
st.plotly_chart(pos_figure)




