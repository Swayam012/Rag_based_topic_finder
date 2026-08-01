from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
audios = os.listdir("audio")


audios = os.listdir("audio")


for audio in audios:
    lecture_number = int(audio.split(" ")[0])

    lecture_title = os.path.splitext(audio)[0]

    audio_path = os.path.join("audio", audio)
    json_name = os.path.splitext(audio)[0] + ".json"
    output_path = os.path.join("jsons", json_name)

    with open(audio_path,"rb") as file:
        transcript = client.audio.translations.create(
            file = file,
            model="whisper-large-v3",
            response_format="verbose_json"
        )

    segments = []
    for i, segment in enumerate(transcript.segments,1):

        segments.append({

            "segment_id":i,

            "start":segment["start"],

            "end":segment["end"],

            "text":segment["text"].strip()

        })

    data={

    "lecture_number":lecture_number,

    "lecture_title":lecture_title,

    "source_file":audio,

    "language":"English",

    "duration":transcript.duration,

    "segments":segments

    }

    with open(output_path,"w",encoding="utf8") as f:
        json.dump(data,f,indent=4,ensure_ascii=False)


