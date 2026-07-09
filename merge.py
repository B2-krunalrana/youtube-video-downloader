import subprocess
from pathlib import Path
import imageio_ffmpeg
from moviepy import VideoFileClip, AudioFileClip

# =====================================================
# CHANGE ONLY THIS
# =====================================================
YOUTUBE_URL = "https://youtu.be/qfyPe_73ldY?si=eXay-qwc3NydDR7p"
# =====================================================

# Get FFmpeg executable
ffmpeg_path = imageio_ffmpeg.get_ffmpeg_exe()

# Step 1: Download video and audio separately
subprocess.run([
    "yt-dlp",
    "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]",
    "--ffmpeg-location", ffmpeg_path,
    "--no-playlist",
    "--keep-video",
    "-o", "%(title)s.%(ext)s",
    YOUTUBE_URL
], check=True)

# Step 2: Find downloaded files
folder = Path(".")
video_file = next(folder.glob("*.mp4"))
audio_file = next(folder.glob("*.m4a"))

print(f"Video : {video_file}")
print(f"Audio : {audio_file}")

# Step 3: Merge them
video = VideoFileClip(str(video_file))
audio = AudioFileClip(str(audio_file))

final = video.with_audio(audio)

final.write_videofile(
    "merged.mp4",
    codec="libx264",
    audio_codec="aac",
    fps=video.fps
)

video.close()
audio.close()

print("✅ Done! Saved as merged.mp4")