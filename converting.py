import os
import subprocess

video_folder = 'videos'
audio_folder = 'audio'

os.makedirs(audio_folder,exist_ok=True)

for file in os.listdir(video_folder):

    if file.endswith(".mp4"):
        input_file = os.path.join(video_folder,file)

        output_file = os.path.join(
            audio_folder,
            os.path.splitext(file)[0]+".mp3"
        )
        print(f"converting: {file}")

        command = [
            "ffmpeg",
            "-i",
            input_file,
            "-q:a",
            "0",
            "-map",
            "a",
            output_file,
            "-y"
        ]
        subprocess.run(command)

        print(f"Saved: {output_file}")
    
print("\nAll videos converted successfully!")