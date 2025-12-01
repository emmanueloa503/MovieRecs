# README:

# 🎬 Movie Recommendation System  
### CS/DS Project – Team MOVIERECS

##Overview
This project builds a complete **Movie Recommendation System** using the TMDB 5000 dataset.  
We explore, clean, and preprocess movie metadata, then build:

- **Baseline Popularity Recommender**
- **Content-Based Recommender (TF-IDF + Cosine Similarity)**
- **Collaborative Filtering Recommender (optional)**
- Full **Evaluation Metrics (Precision@k, Recall@k, MAP, NDCG)**

Our system recommends movies based on genres, keywords, cast, crew, and descriptions.

---

##Project Objectives
1. Clean and preprocess the TMDB datasets
2. Perform exploratory data analysis and visualizations
3. Engineer features for movie similarity
4. Build multiple recommendation models
5. Evaluate the models using industry metrics
6. Provide ranked movie recommendations
7. Deploy findings in a notebook + Streamlit UI + GitHub repo

---

##Data Cleaning
Performed major preprocessing steps:

	- Handled missing/null values

	- Removed invalid zero budgets & revenues

	- Parsed JSON fields:

		- genres

		- keywords

		- cast

		- crew

	- Merged movies + credits datasets

	- Created engineered features:

		- profit

		- profit_margin

		- year, decade

		- genre_count

		- combined_text (overview + keywords + genres, etc.)
---

## Exploratory Data Analysis
Visualizations included:
	- Distribution of budgets and revenues
	- Runtime distribution
	- Ratings distribution
	- Genre frequency
	- Movies by year/decade
	- Correlation heatmaps
	- Top-rated & top-grossing movies

---

##Recommendation Models

### **1. Baseline Popularity Model**
Recommends the highest-rated movies with at least 2000 votes.

### **2. Content-Based Filtering**
Uses TF–IDF + cosine similarity over:
	- overview
	- tagline
	- keywords
	- genres
	- cast
	- crew
	- combined text
Returns movies most similar to a selected film.

### **3. Collaborative Filtering**
Simulated using movie popularity trends or matrix-based similarity.
Used for conceptual comparison (TMDB dataset does not include rich user ratings).

---

##Evaluation Metrics
Included metrics:

- Precision@10  
- Recall@10  
- MAP@K  
- NDCG@K  

These measure recommendation performance.

---

##Streamlit User Interface (Optional but Completed)
A clean, dark-mode Streamlit app that includes:

	- Dropdown menu to select a movie

	- Generated recommendations list

	- Popularity-based recommended movies

	- Fully interactive web UI

To run locally:

	streamlit run app.py

---

##Conclusion
We successfully built a full Movie Recommendation System featuring:
	- End-to-end data cleaning
	- Exploratory data analysis
	- Multiple recommendation strategies
	- Evaluation metrics
	- A deployed UI
This project demonstrates strong skills in data processing, machine learning, visualization, and practical deployment—making it a solid portfolio project for Data Science roles.

---

##Team MOVIERECS
- Dan Ahimbisibwe
- Danish Puri   
- Emmanuel Owusu-Ampaw    
- Jiawei Zhao  
- Shiyue Zhu 

---
