"""Create a simple motion-comic MP4 from approved scene illustrations and narration.

Manifest paths are resolved relative to the manifest file. This renderer adds gentle
Ken Burns motion to still illustrations; it is not a generative video model.
"""
import argparse
import json
import math
import shutil
import subprocess
import tempfile
from pathlib import Path


def run(command: list[str]) -> None:
    subprocess.run(command, check=True, capture_output=True, text=True)


def render(manifest_path: Path) -> Path:
    manifest_path = manifest_path.resolve()
    config = json.loads(manifest_path.read_text(encoding="utf-8"))
    base = manifest_path.parent
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg is not installed in this container.")

    profile = config.get("format", "landscape")
    if profile == "portrait":
        width, height = 1080, 1920
    elif profile == "landscape":
        width, height = 1920, 1080
    else:
        raise ValueError("format must be landscape or portrait")

    scenes = config.get("scenes", [])
    if not scenes:
        raise ValueError("manifest must contain at least one scene")
    narration = (base / config["narration_audio"]).resolve()
    if not narration.is_file():
        raise FileNotFoundError(f"Narration audio not found: {narration}")

    output = (base / config.get("output", "final.mp4")).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    fps = 25

    with tempfile.TemporaryDirectory(prefix="kapstories-render-") as tmp:
        tmpdir = Path(tmp)
        segment_paths = []
        for index, scene in enumerate(scenes, start=1):
            image = (base / scene["image"]).resolve()
            if not image.is_file():
                raise FileNotFoundError(f"Scene image not found: {image}")
            seconds = float(scene.get("duration_seconds", 5))
            if seconds <= 0 or seconds > 120:
                raise ValueError("Each scene duration must be between 0 and 120 seconds")
            frames = max(1, math.ceil(seconds * fps))
            segment = tmpdir / f"scene-{index:03d}.mp4"
            vf = (
                f"scale={width}:{height}:force_original_aspect_ratio=increase,"
                f"crop={width}:{height},"
                f"zoompan=z='min(zoom+0.0005,1.08)':d={frames}:"
                f"s={width}x{height}:fps={fps},format=yuv420p"
            )
            run([
                ffmpeg, "-y", "-loop", "1", "-i", str(image),
                "-t", str(seconds), "-vf", vf, "-r", str(fps),
                "-an", "-c:v", "libx264", "-preset", "veryfast",
                "-pix_fmt", "yuv420p", str(segment)
            ])
            segment_paths.append(segment)

        concat_file = tmpdir / "segments.txt"
        lines = []
        for segment in segment_paths:
            safe_path = str(segment).replace("'", "'\\''")
            lines.append(f"file '{safe_path}'")
        concat_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

        silent_video = tmpdir / "silent.mp4"
        run([
            ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_file),
            "-c", "copy", str(silent_video)
        ])

        command = [ffmpeg, "-y", "-i", str(silent_video), "-i", str(narration)]
        subtitle_tracks = config.get("subtitles", [])
        subtitle_langs = []
        for track in subtitle_tracks:
            subtitle = (base / track["path"]).resolve()
            if not subtitle.is_file():
                raise FileNotFoundError(f"Subtitle file not found: {subtitle}")
            command.extend(["-i", str(subtitle)])
            subtitle_langs.append(track.get("language", "und"))

        command.extend(["-map", "0:v:0", "-map", "1:a:0"])
        for index in range(len(subtitle_tracks)):
            command.extend(["-map", f"{index + 2}:0"])
        command.extend(["-c:v", "copy", "-c:a", "aac", "-b:a", "192k"])
        if subtitle_tracks:
            command.extend(["-c:s", "mov_text"])
            for index, language in enumerate(subtitle_langs):
                command.extend([f"-metadata:s:s:{index}", f"language={language}"])
        command.extend(["-shortest", "-movflags", "+faststart", str(output)])
        run(command)

    return output


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a Kap Stories motion-comic video")
    parser.add_argument("manifest", type=Path, help="Path to episode render manifest JSON")
    args = parser.parse_args()
    result = render(args.manifest)
    print(f"Rendered video: {result}")


if __name__ == "__main__":
    main()
