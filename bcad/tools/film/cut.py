"""Encode the edited bCAD screen and end card at the workshop film settings."""
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
WIDTH, HEIGHT = 1920, 1080
BACKGROUND = "#15151b"

def cut(output):
    raw = ROOT / "raw"
    card = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 50)
    ImageDraw.Draw(card).text((WIDTH // 2, HEIGHT // 2), "bCAD 1.00, DOS, 1993",
                              font=font, fill="#dedee4", anchor="mm")
    card.save(raw / "end.png")

    graph = (
        "[0:v]scale=1440:1080:flags=neighbor:out_color_matrix=bt709,"
        f"pad={WIDTH}:{HEIGHT}:240:0:color={BACKGROUND},format=yuv420p,setsar=1[draw];"
        "[1:v]trim=duration=3.5,setpts=PTS-STARTPTS,format=yuv420p,setsar=1[card];"
        "[draw][card]concat=n=2:v=1:a=0[v]"
    )
    subprocess.run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "warning", "-filter_complex_threads", "2",
        "-threads", "2", "-i", str(raw / "screen.mkv"),
        "-framerate", "30", "-loop", "1", "-i", str(raw / "end.png"),
        "-i", str(raw / "speech.wav"), "-filter_complex", graph, "-map", "[v]",
        "-map", "2:a", "-af", "aformat=channel_layouts=stereo,loudnorm=I=-16.5:TP=-4.3:LRA=11",
        "-c:v", "libx264", "-preset", "veryfast", "-threads", "4", "-crf", "16", "-r", "30",
        "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
        "-color_trc", "bt709", "-g", "60", "-bsf:v", "filter_units=remove_types=6",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-map_metadata", "-1", "-map_chapters", "-1", "-movflags", "+faststart", output,
    ], check=True, timeout=140)

if __name__ == "__main__":
    cut(sys.argv[1])
