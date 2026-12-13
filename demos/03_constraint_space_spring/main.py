"""Render the cross-domain constraint-space spring demonstration."""

import argparse
from pathlib import Path
import shutil

import matplotlib


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--dpi", type=int, default=120)
    return parser.parse_args()


def main():
    args = parse_args()
    if args.preview or args.output:
        matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.animation import FFMpegWriter, FuncAnimation, PillowWriter
    from config import CONFIG
    from model import simulate
    from visualization import ConstraintSpaceVisualization

    simulation = simulate(CONFIG)
    scene = ConstraintSpaceVisualization(simulation, CONFIG)
    if args.preview:
        args.preview.parent.mkdir(parents=True, exist_ok=True)
        scene.update(int(CONFIG.output_frames * 0.62))
        scene.fig.savefig(args.preview, dpi=args.dpi, facecolor="#030712")
        plt.close(scene.fig)
        return
    animation = FuncAnimation(scene.fig, scene.update, frames=CONFIG.output_frames,
                              interval=1000 / CONFIG.fps, blit=False)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.output.suffix.lower() == ".gif":
            writer = PillowWriter(fps=CONFIG.fps)
        else:
            if shutil.which("ffmpeg") is None:
                try:
                    import imageio_ffmpeg
                    matplotlib.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()
                except ImportError as exc:
                    raise RuntimeError("MP4 rendering requires FFmpeg or imageio-ffmpeg") from exc
            writer = FFMpegWriter(fps=CONFIG.fps, bitrate=3200,
                                  metadata={"title": "Constraint-Space Dynamics"})
        animation.save(args.output, writer=writer, dpi=args.dpi,
                       savefig_kwargs={"facecolor": "#030712"})
    else:
        plt.show()


if __name__ == "__main__":
    main()
