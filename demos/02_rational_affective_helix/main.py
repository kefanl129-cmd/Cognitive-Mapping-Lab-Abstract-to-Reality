"""Command-line renderer for the Rational–Affective Double Helix demo."""

import argparse
from pathlib import Path
import shutil

import matplotlib


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write .mp4 or .gif instead of opening a window")
    parser.add_argument("--preview", type=Path, help="Write a single-frame PNG preview")
    parser.add_argument("--frames", type=int, help="Override the number of animation frames")
    parser.add_argument("--dpi", type=int, default=130)
    return parser.parse_args()


def main():
    args = parse_args()
    if args.output or args.preview:
        matplotlib.use("Agg")

    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation, FFMpegWriter, PillowWriter

    from config import CONFIG
    from visualization import HelixVisualization

    scene = HelixVisualization(CONFIG)
    if args.preview:
        args.preview.parent.mkdir(parents=True, exist_ok=True)
        scene.fig.savefig(args.preview, dpi=args.dpi, facecolor=CONFIG.background)
        plt.close(scene.fig)
        return

    frames = args.frames or CONFIG.frames
    animation = FuncAnimation(scene.fig, scene.update, frames=frames,
                              interval=CONFIG.interval_ms, blit=False, repeat=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        suffix = args.output.suffix.lower()
        if suffix == ".gif":
            writer = PillowWriter(fps=CONFIG.fps)
        else:
            if shutil.which("ffmpeg") is None:
                try:
                    import imageio_ffmpeg
                    matplotlib.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
                except ImportError as exc:
                    raise RuntimeError(
                        "MP4 output requires FFmpeg on PATH (or the optional imageio-ffmpeg package)."
                    ) from exc
            writer = FFMpegWriter(fps=CONFIG.fps, bitrate=3200,
                                  metadata={"title": "Rational–Affective Double Helix"})
        animation.save(args.output, writer=writer, dpi=args.dpi,
                       savefig_kwargs={"facecolor": CONFIG.background})
    else:
        plt.show()


if __name__ == "__main__":
    main()
