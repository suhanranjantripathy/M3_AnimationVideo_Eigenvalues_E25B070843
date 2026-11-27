"""
compose_video.py
Merges all 6 Manim scenes with their voiceover audio narrations,
mixes in the ambient BGM at -26dB, and outputs a single 1080p 16:9 MP4.

Usage:
    /opt/homebrew/Cellar/manim/0.22.1/libexec/bin/python compose_video.py
"""

import os
import subprocess
import json

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
MEDIA_DIR = os.path.join(SCRIPT_DIR, "media", "videos")
AUDIO_DIR = os.path.join(SCRIPT_DIR, "audio")
OUTPUT_DIR = os.path.dirname(SCRIPT_DIR)

SCENES = [
    ("scene1_hook",         "Scene1Hook"),
    ("scene2_intro",        "Scene2Intro"),
    ("scene3_intuition",    "Scene3Intuition"),
    ("scene4_example",      "Scene4Example"),
    ("scene5_interpretation","Scene5Interpretation"),
    ("scene6_summary",      "Scene6Summary"),
]

BGM_PATH = os.path.join(AUDIO_DIR, "bgm.wav")
FINAL_OUTPUT = os.path.join(OUTPUT_DIR, "M3_AnimationVideo_Eigenvalues_E25B070843_Video.mp4")
WORK_DIR = os.path.join(SCRIPT_DIR, "work")
os.makedirs(WORK_DIR, exist_ok=True)


def get_duration(path):
    """Return duration of a media file in seconds."""
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True
    )
    return float(result.stdout.strip())


def compose_scene(scene_id, scene_class):
    """
    For one scene:
      1. Load the Manim video (silent).
      2. Load the voiceover WAV.
      3. Pad/trim video to exactly match narration duration.
      4. Mix in ambient BGM at very low level.
      5. Output a single composed clip.
    """
    video_path = os.path.join(MEDIA_DIR, scene_id, "1080p60", f"{scene_class}.mp4")
    audio_path = os.path.join(AUDIO_DIR, f"{scene_id}.wav")
    out_path = os.path.join(WORK_DIR, f"{scene_id}_composed.mp4")

    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Missing rendered video: {video_path}")
    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"Missing audio narration: {audio_path}")

    video_dur = get_duration(video_path)
    audio_dur = get_duration(audio_path)
    target_dur = audio_dur  # narration drives the runtime

    print(f"\n[{scene_class}]  video={video_dur:.2f}s  narration={audio_dur:.2f}s  → target={target_dur:.2f}s")

    # Build ffmpeg filter complex:
    # - Freeze (or trim) video to match narration duration
    # - Mix voiceover (100%) + BGM (8%)
    freeze_filter = ""
    if video_dur < target_dur:
        # Freeze last frame for the remaining duration
        freeze_filter = (
            f"[0:v]tpad=stop_mode=clone:stop_duration={target_dur - video_dur:.3f}[v_padded];"
        )
        video_input = "[v_padded]"
    else:
        freeze_filter = f"[0:v]trim=duration={target_dur:.3f}[v_padded];"
        video_input = "[v_padded]"

    # Mix narration with gentle BGM
    filter_complex = (
        f"{freeze_filter}"
        f"[1:a]volume=1.0[narr];"
        f"[2:a]volume=0.08,atrim=duration={target_dur:.3f}[bgm_trim];"
        f"[narr][bgm_trim]amix=inputs=2:duration=first:dropout_transition=2[audio_mix]"
    )

    cmd = [
        "ffmpeg", "-y",
        "-i", video_path,       # 0: Manim video
        "-i", audio_path,       # 1: narration
        "-i", BGM_PATH,         # 2: BGM
        "-filter_complex", filter_complex,
        "-map", video_input,
        "-map", "[audio_mix]",
        "-c:v", "libx264", "-preset", "fast", "-crf", "18",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        "-r", "60",
        out_path
    ]

    print(f"  → Composing: {os.path.basename(out_path)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("STDERR:", result.stderr[-2000:])
        raise RuntimeError(f"ffmpeg failed for {scene_class}")

    actual_dur = get_duration(out_path)
    print(f"  ✓ Output: {os.path.basename(out_path)}  ({actual_dur:.2f}s)")
    return out_path


def concatenate(clip_paths, final_output):
    """Concatenate all composed clips in order using the concat demuxer."""
    concat_list = os.path.join(WORK_DIR, "concat.txt")
    with open(concat_list, "w") as f:
        for p in clip_paths:
            f.write(f"file '{p}'\n")

    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0",
        "-i", concat_list,
        "-c:v", "libx264", "-preset", "fast", "-crf", "17",
        "-c:a", "aac", "-b:a", "192k",
        "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2",
        "-movflags", "+faststart",
        final_output
    ]

    print("\n[Final] Concatenating all scenes…")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print("STDERR:", result.stderr[-3000:])
        raise RuntimeError("Final concatenation failed")

    total = get_duration(final_output)
    size_mb = os.path.getsize(final_output) / (1024 * 1024)
    print(f"\n✅  Final video ready: {final_output}")
    print(f"    Duration: {total:.2f}s  ({total/60:.2f} min)  |  Size: {size_mb:.1f} MB")


def main():
    print("=" * 60)
    print("M3 Animation Video Composer")
    print("Eigenvalues & Eigenvectors  |  Suhan Ranjan Tripathy  |  E25B070843")
    print("=" * 60)

    composed_clips = []
    for scene_id, scene_class in SCENES:
        clip_path = compose_scene(scene_id, scene_class)
        composed_clips.append(clip_path)

    concatenate(composed_clips, FINAL_OUTPUT)


if __name__ == "__main__":
    main()
