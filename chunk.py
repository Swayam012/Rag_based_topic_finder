import os
import json

TRANSCRIPT_FOLDER = "jsons"
OUTPUT_FOLDER = "chunks"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

MAX_CHARS = 1500

all_chunks = []
chunk_id = 1

for file in sorted(os.listdir(TRANSCRIPT_FOLDER)):

    if not file.endswith(".json"):
        continue

    path = os.path.join(TRANSCRIPT_FOLDER, file)

    with open(path, "r", encoding="utf-8") as f:
        transcript = json.load(f)

    lecture_number = transcript["lecture_number"]

    lecture_title = transcript["lecture_title"]

    source_file = transcript["source_file"]

    segments = transcript["segments"]

    current_text = ""

    current_start = None

    current_end = None

    for segment in segments:

        text = segment["text"]
        if current_start is None:
            current_start = segment["start"]
        current_end = segment["end"]
        current_text += " " + text

    if len(current_text) >= MAX_CHARS:
        all_chunks.append({

        "chunk_id": chunk_id,

        "lecture_number": lecture_number,

        "lecture_title": lecture_title,

        "source_file": source_file,

        "start": current_start,

        "end": current_end,

        "text": current_text.strip()

    })

    chunk_id += 1
    current_text = ""

    current_start = None

    current_end = None
    if current_text:
        all_chunks.append({

        "chunk_id": chunk_id,

        "lecture_number": lecture_number,

        "lecture_title": lecture_title,

        "source_file": source_file,

        "start": current_start,

        "end": current_end,

        "text": current_text.strip()

    })
    chunk_id += 1

    output_path = os.path.join(
        OUTPUT_FOLDER,
        "all_chunks.json"
    )

    with open(output_path, "w", encoding="utf-8") as f:

        json.dump(
            all_chunks,
            f,
            indent=4,
            ensure_ascii=False
        )

    print("Done!")