import streamlit as st
import pickle
import joblib
import pandas as pd

st.title("Movie Recommendation System")

# Load the data
movies = pickle.load(open("movies.pickle", "rb"))
similarity = joblib.load("similarity.joblib")          # ← removed 'rb'

# Get list of movie titles for the dropdown
movie_list = movies['title'].values

def recommend(movie):
    movie = movie.lower()
    
    # Find the index of the selected movie
    movie_index = movies[movies['title'].str.lower() == movie].index[0]
    
    # Get similarity scores
    distances = similarity[movie_index]
    
    # Get top 5 similar movies (excluding itself)
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
    
    recommended_movies = []
    for i in movies_list:
        recommended_movies.append(movies.iloc[i[0]].title)
    
    return recommended_movies


# Streamlit UI
selected_movie = st.selectbox("Select a movie", movie_list)

if st.button("Recommend"):
    recommendations = recommend(selected_movie)
    
    st.write("### Recommended Movies:")
    for movie in recommendations:
        st.write(movie)