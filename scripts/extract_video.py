import json
import os
import re
import subprocess
import sys
from pathlib import Path


def run_cmd(cmd):
    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    return result.stdout, result.stderr


def format_ts(seconds):
    mins = int(seconds // 60)
    secs = int(seconds % 60)
    return f"{mins:02d}:{secs:02d}"


def get_metadata(video_path):
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate:format=duration",
        "-of", "json", video_path
    ]
    out, _ = run_cmd(cmd)
    data = json.loads(out)
    duration = float(data["format"]["duration"])
    stream = data["streams"][0]
    return {
        "duration_seconds": round(duration, 2),
        "duration_formatted": format_ts(duration),
        "resolution": f"{stream['width']}x{stream['height']}",
        "fps": stream["r_frame_rate"]
    }


def detect_silence(video_path, noise_db="-35dB", min_duration="1.5"):
    cmd = [
        "ffmpeg", "-i", video_path,
        "-af", f"silencedetect=noise={noise_db}:d={min_duration}",
        "-f", "null", "-"
    ]
    _, err = run_cmd(cmd)
    starts = re.findall(r"silence_start:\s*([\d.]+)", err)
    ends = re.findall(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)", err)

    gaps = []
    for i, (end, dur) in enumerate(ends):
        start = float(starts[i]) if i < len(starts) else max(0.0, float(end) - float(dur))
        gaps.append({
            "start": format_ts(start),
            "end": format_ts(float(end)),
            "duration_sec": round(float(dur), 2)
        })
    return gaps


def analyze_audio(video_path):
    cmd = [
        "ffmpeg", "-i", video_path,
        "-af", "volumedetect",
        "-f", "null", "-"
    ]
    _, err = run_cmd(cmd)
    mean_match = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", err)
    max_match = re.search(r"max_volume:\s*([-\d.]+)\s*dB", err)
    return {
        "mean_volume_db": float(mean_match.group(1)) if mean_match else None,
        "max_volume_db": float(max_match.group(1)) if max_match else None
    }


def extract_frames(video_path, frames_dir, duration):
    os.makedirs(frames_dir, exist_ok=True)
    # 1. Hook frames: every 5 seconds for the first 30 seconds
    hook_cmd = [
        "ffmpeg", "-y", "-i", video_path,
        "-t", "30", "-vf", "fps=1/5,scale=640:-1",
        os.path.join(frames_dir, "hook_%02d.jpg")
    ]
    run_cmd(hook_cmd)

    # 2. Body frames: every 60 seconds after the first 30 seconds
    if duration > 45:
        body_cmd = [
            "ffmpeg", "-y", "-ss", "30", "-i", video_path,
            "-vf", "fps=1/60,scale=640:-1",
            os.path.join(frames_dir, "body_%02d.jpg")
        ]
        run_cmd(body_cmd)


def main():
    if len(sys.argv) < 2:
        print("Usage: python scripts/extract_video.py <path_to_video>")
        sys.exit(1)

    video_path = sys.argv[1]
    if not os.path.exists(video_path):
        print(f"Error: File not found -> {video_path}")
        sys.exit(1)

    out_dir = Path("audit_output")
    frames_dir = out_dir / "frames"
    out_dir.mkdir(exist_ok=True)

    print("1/4 Reading video metadata...")
    metadata = get_metadata(video_path)

    print("2/4 Detecting dead air / silence gaps (>1.5s)...")
    silences = detect_silence(video_path)

    print("3/4 Checking audio levels...")
    audio_stats = analyze_audio(video_path)

    print("4/4 Extracting hook & pacing frames...")
    extract_frames(video_path, str(frames_dir), metadata["duration_seconds"])

    metrics = {
        "video_file": os.path.basename(video_path),
        "metadata": metadata,
        "audio_stats": audio_stats,
        "total_silence_gaps": len(silences),
        "silence_gaps": silences
    }

    metrics_file = out_dir / "metrics.json"
    with open(metrics_file, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    print(f"Done! Metrics saved to {metrics_file} and frames saved to {frames_dir}/")


if __name__ == "__main__":
    main()