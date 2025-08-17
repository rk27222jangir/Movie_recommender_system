import pandas as pd 
import numpy as np
new_df= pd.read_csv('movies_with_tags.csv')
movie_similarity = np.load("movie_similarity.npy")


def recommend(movie):
  movie_index=new_df[new_df['title']==movie].index[0]
  distances=movie_similarity[movie_index]
  movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
  for i in movies_list:
    print(new_df.iloc[i[0]].title)


recommend('Avatar')