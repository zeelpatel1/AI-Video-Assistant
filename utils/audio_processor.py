from pathlib import Path
import yt_dlp
import os
import subprocess

def download_youtube_as_wav(url: str) -> str:
    """
    Download a YouTube video's audio as a WAV file.

    Args:
        url: YouTube video URL.

    Returns:
        Absolute path to the saved WAV file.
    """

    # Create downloads directory
    download_dir = Path("downloads")
    download_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": str(download_dir / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "quiet": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
                "preferredquality": "0",
            }
        ],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        original_file = Path(ydl.prepare_filename(info))

    wav_file = original_file.with_suffix(".wav")

    return str(wav_file.resolve())

data=(download_youtube_as_wav("https://www.youtube.com/watch?v=r-fBULbTtdM"))

def convert_to_wav(input_file: str) -> str:
    output_file = os.path.splitext(input_file)[0] + "_converted.wav"

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            input_file,
            output_file,
        ],
        check=True,
    )

    return output_file

print(convert_to_wav(data))