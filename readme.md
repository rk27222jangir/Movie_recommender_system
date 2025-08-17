# 🎬 Movie Recommendation System  
Hello, I'm Rohit Jangir. In this project, I have created a movie recommendation system based on the **Content-based filtering** technique.  


## 📂 Dataset
I used the [TMDB 5000 Movie Dataset](https://www.youtube.com/redirect?event=video_description&redir_token=QUFFLUhqbEhuTXBwUE5WTnl0N2IzU3VvWVItVjlPaU5vUXxBQ3Jtc0ttRzhyT2hnRjMxU2Zkd2NGeUxsSVY2WFRNRHVNU3o1OEE2SHVUblBOMTBtcWpVYWc0RFl5TDhuZ1FjSUFQNUcxd0VIdWFYQWd2eXg3dXVSdi1WaWp3c1dwMnk4eGZyUTV5bUpLWU5mLXJGUThrZW5EUQ&q=https%3A%2F%2Fwww.kaggle.com%2Ftmdb%2Ftmdb-movie-metadata%3Fselect%3Dtmdb_5000_movies.csv&v=1xtrIEwY_zY) for building this recommender system. 


## 🛠️ Data Preprocessing
```python
# I did preprocessing and data cleaning using pandas and numpy.
# Final dataset has tags constructed as:
movies['tag'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast'] + movies['crew']
 ```

In the final dataset, I have three columns:
- movie_id
- title
- tags

## 🔎 Feature Engineering
I used ```PorterStemmer``` from ```nltk``` for stemming the content inside tags.
tags are in string format.
I used ```CountVectorizer``` (```sklearn.feature_extraction.text```) to convert each tag of movies into vectors of 5000 dimensions.
Then I used ```cosine_similarity (sklearn.metrics.pairwise)``` to compute similarity between movies based on their vector representations.


## 📊 Inference
I created a script ```inference_movie_recommend.p```y to run inference.
It checks the top five recommendations for any searched movie in our database.

➡️ Just run the file with your input movie and it will print the recommendations.
