# YouTube Video + Audio Merge Setup

This project downloads a YouTube video and its audio separately, then merges them into a single MP4 file.

## Requirements
- Python 3.9 or newer
- FFmpeg installed and available in your system PATH
- Internet access for downloading the media

## Install on Windows
1. Install Python from https://www.python.org/downloads/
2. Install FFmpeg:
   - Recommended: `winget install Gyan.dev.FFmpeg`
   - Or download FFmpeg manually and add it to PATH
3. Open PowerShell and run:

```powershell
pip install --upgrade pip
pip install yt-dlp moviepy imageio-ffmpeg
```

## Install on Linux
1. Install system packages:

```bash
sudo apt update
sudo apt install -y ffmpeg python3-pip
```

2. Install Python packages:

```bash
python3 -m pip install --user --upgrade pip
python3 -m pip install yt-dlp moviepy imageio-ffmpeg
```

## Run the script
1. Open the project folder.
2. Edit the YouTube URL inside `merge.py` if needed.
3. Run:

```bash
python merge.py
```

The output file will be saved as `merged.mp4`.

## AWS Lambda / serverless hosting note
This script is not ideal for AWS Lambda as-is because it needs FFmpeg and downloads media at runtime. For Lambda, the better options are:
- Use a container image with FFmpeg included
- Use a Lambda layer that provides FFmpeg binaries
- Run the job on EC2, ECS, or Fargate instead of Lambda

If you do host it on Lambda, use an S3 bucket for temporary files and set a generous timeout.

## Credits
Created with care by Krunal Rana:
https://www.linkedin.com/in/krunal-rana/
