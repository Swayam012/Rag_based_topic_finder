import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

df = joblib.load("embeddings.joblib")



def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed",json={
        "model":"bge-m3",
        "input":text_list,
    })

    embedding = r.json()['embeddings']
    return embedding

incoming_query = input("Ask Any Question:- ")
question_embedding = create_embedding([incoming_query])[0]
# print(question_embedding)

similarities = cosine_similarity(np.vstack(df['embedding']),[question_embedding]).flatten()
# print(similarities)
top_result = 3
max_index = similarities.argsort()[::-1][0:top_result]
# print(max_index)
new_df = df.loc[max_index]

prompt = f''' this is a video of python learning course. here are video subtitle chunks containing video lecture_number,start and end in seconds and text at that time:
{new_df[["lecture_number","start","end","text"]].to_json()}
--------------------------------------------
"{incoming_query}"
user asked this question related to the video chunks, you have to answer where and how much content is taught in which video (in which video and at what timestamp) and guide the user to go to that particular video. if user asks unrelated qusetion, tell him that you can only answer qusetions related to this course
'''


# print(new_df[["segment_id","start","end","text"]])
# for index,item in new_df.iterrows():
#     print(index,item['segment_id'],item["start"],item["end"],item["text"])


client = os.getenv(api_key='GEMINI_API_KEY')

interaction = client.interactions.create(
        model="gemini-3.5-flash",
        input=prompt
)
print(interaction.output_text)