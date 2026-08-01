import requests
import os
import json
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib


def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed",json={
        "model":"bge-m3",
        "input":text_list,
    })

    embedding = r.json()['embeddings']
    return embedding



jsons = os.listdir("jsons")
my_dict = []

for json_file in jsons:
    with open(f"jsons/{json_file}") as f:
        content = json.load(f)
    embeddings = create_embedding([c['text'] for c in content["segments"]])
    for i,chunk in enumerate(content["segments"]):
        chunk["embedding"]= embeddings[i]
        my_dict.append(chunk)
        
        

df = pd.DataFrame.from_records(my_dict)
joblib.dump(df,"embeddings.joblib")
# print(df)

# incoming_query = input("Ask Any Question:- ")
# question_embedding = create_embedding([incoming_query])[0]
# print(question_embedding)

# similarities = cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten()
# print(similarities)
# top_result = 3
# max_index = similarities.argsort()[::-1][0:top_result]
# print(max_index)
# new_df = df.loc[max_index]
# print(new_df[["segment_id","start","end","text"]])

