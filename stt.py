from faster_whisper import WhisperModel
import json

model = WhisperModel("small", device="cpu", compute_type="int8")

segments, info = model.transcribe(
    "audio/vidssave.com Comments, Escape Sequences & Print Statement _ Python Tutorial - Day #5 720P.mp3",
    task="translate",
    word_timestamps=False
    )

chunks = []

for segment in segments:
    chunks.append({"start":segment.start,"end":segment.end,"text":segment.text})

print(chunks)
with open("output.json","w") as f:
    json.dump(chunks,f)