import streamlit as st
import pandas as pd
import pickle
import numpy as np

# Load your data and similarity matrix
movies_df = pd.read_csv("tmdb_5000_movies.csv")
similarity = pickle.load(open("similarity.pkl", "rb"))  # You will create this file

# Clean title column
movies_df['title'] = movies_df['original_title']

# Function to get recommendations
def recommend(movie_title):
    try:
        index = movies_df[movies_df['title'] == movie_title].index[0]
    except IndexError:
        return ["Movie not found in database"]

    distances = similarity[index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_titles = []
    for i in movie_list:
        recommended_titles.append(movies_df.iloc[i[0]].title)

    return recommended_titles

# UI

st.title("🎬 Movie Recommendation System")
st.write("Select a movie and get similar recommendations!")

# Movie dropdown
movie_list = movies_df['title'].values
selected_movie = st.selectbox("Choose a movie:", movie_list)

if st.button("Get Recommendations"):
    recommendations = recommend(selected_movie)
    st.subheader("Recommended Movies:")
    for m in recommendations:
        st.write("👉 ", m)

# Popularity baseline section
st.header("🔥 Top 10 Most Popular Movies")
top_movies = movies_df.sort_values(by='vote_average', ascending=False).head(10)
st.table(top_movies[['title', 'vote_average', 'vote_count']])
