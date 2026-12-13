"""Scientific visualization for cross-domain constraint-space dynamics."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

from config import ModelConfig
from model import A, B, C, NAMES, O, Simulation, equilibrium_positions


COLORS = {"O": "#E9F2FF", "A": "#8ED0FF", "B": "#3EA6FF", "C": "#FFB347"}


class ConstraintSpaceVisualization:
    def __init__(self, simulation: Simulation, cfg: ModelConfig):
        self.sim = simulation; self.cfg = cfg
        self.fig = plt.figure(figsize=(14, 8), facecolor="#030712")
        self.ax = self.fig.add_axes([0.05, 0.10, 0.55, 0.80], facecolor="#030712")
        self.metrics = self.fig.add_axes([0.65, 0.55, 0.31, 0.32], facecolor="#071426")
        self.timeline = self.fig.add_axes([0.65, 0.13, 0.31, 0.27], facecolor="#071426")
        self.base = equilibrium_positions()
        self._setup()
        self.update(0)

    def _setup(self):
        self.fig.suptitle("Cross-domain Constraint-Space Dynamics", color="#F4F8FF",
                          fontsize=19, fontweight="bold", y=0.96)
        self.fig.text(0.5, 0.915,
                      "effective stiffness k  ×  cognitive sensitivity s  ×  bounded local exceptions",
                      color="#AFC4D8", ha="center", fontsize=10)
        self.ax.set(xlim=(-2.65, 2.65), ylim=(-2.65, 2.65), aspect="equal")
        self.ax.axis("off")
        self.ax.add_patch(Circle((0, 0), 2.35, facecolor="#10233B", edgecolor="#63C5E8",
                                 alpha=0.20, linewidth=1.6, label="MCES"))
        self.ax.add_patch(Circle((0, 0), 1.35, facecolor="#203A58", edgecolor="#86D8FF",
                                 alpha=0.16, linestyle="--", linewidth=1.3))
        self.ax.text(-2.15, 2.18, "MCES hard boundary", color="#63C5E8", fontsize=9)
        self.ax.text(-1.12, 1.20, "algebraic-type\nhigh k / low s", color="#B8E6FF", fontsize=8)
        self.ax.text(1.34, 1.66, "transcendental-type\nlow k / high s", color="#FFCD79", fontsize=8)

        self.edges = {}
        for edge in ((O, A), (A, B), (A, C), (B, C)):
            color = "#E6F3FF" if edge == (O, A) else "#7797B4"
            width = 5.0 if edge == (O, A) else 2.1
            self.edges[edge], = self.ax.plot([], [], color=color, linewidth=width, alpha=0.76)
        self.nodes = [self.ax.scatter([], [], s=380 if i == O else 260,
                                      color=COLORS[NAMES[i]], edgecolors="white", linewidth=1.3,
                                      zorder=5) for i in range(4)]
        self.labels = [self.ax.text(0, 0, "", ha="center", va="center", color="#03101C",
                                    fontweight="bold", fontsize=11, zorder=6) for _ in range(4)]
        self.force_arrows = []
        self.info = self.ax.text(-2.32, -2.45, "", color="#DCEAF7", family="monospace", fontsize=9)

        for axis in (self.metrics, self.timeline):
            axis.tick_params(colors="#91A9BF", labelsize=8)
            for spine in axis.spines.values(): spine.set_color("#294760")
            axis.grid(alpha=0.13, color="#AFC4D8")
        self.metrics.set_title("Constraint parameters", color="#DCEAF7", fontsize=10)
        self.metrics.set(xlim=(0, self.cfg.duration), ylim=(0, 3.8), xlabel="time")
        self.k_line, = self.metrics.plot([], [], color="#62C6FF", label="k / k_ref")
        self.s_line, = self.metrics.plot([], [], color="#FFB347", label="s = k_ref / k")
        self.e_line, = self.metrics.plot([], [], color="#D98CFF", label="normalized deviation e")
        self.metrics.axhline(self.cfg.epsilon_local, color="#F6E58D", linestyle="--", alpha=.6)
        self.metrics.legend(frameon=False, fontsize=8, labelcolor="#DCEAF7", loc="upper left")

        force_norm = np.linalg.norm(self.sim.force, axis=2).sum(axis=1)
        self.force_norm = force_norm
        self.timeline.set_title("Synthetic traffic forcing", color="#DCEAF7", fontsize=10)
        self.timeline.set(xlim=(0, self.cfg.duration), ylim=(0, max(force_norm) * 1.08), xlabel="time")
        self.timeline.plot(self.sim.time, force_norm, color="#7DE2A8", linewidth=1.4)
        self.cursor_1 = self.metrics.axvline(0, color="white", alpha=.55)
        self.cursor_2 = self.timeline.axvline(0, color="white", alpha=.55)

    def update(self, frame: int):
        idx = min(int(frame * (len(self.sim.time) - 1) / (self.cfg.output_frames - 1)),
                  len(self.sim.time) - 1)
        p = self.sim.positions[idx]
        for (i, j), line in self.edges.items():
            line.set_data([p[i, 0], p[j, 0]], [p[i, 1], p[j, 1]])
        for i, (node, label) in enumerate(zip(self.nodes, self.labels)):
            node.set_offsets(p[i:i+1])
            label.set_position(p[i]); label.set_text(NAMES[i])
        t = self.sim.time[idx]
        self.info.set_text(
            f"t = {t:5.2f} s    region = {self.sim.region[idx]}\n"
            f"k = {self.sim.stiffness[idx]:5.2f}    s = {self.sim.sensitivity[idx]:4.2f}    "
            f"e = {self.sim.deviation[idx]:4.2f}\n"
            f"K_OA = {self.cfg.k_oa:.1f} > K_AB = K_AC = K_BC    "
            f"local entries = {self.sim.exception_count[idx]}"
        )
        sl = slice(0, idx + 1)
        self.k_line.set_data(self.sim.time[sl], self.sim.stiffness[sl] / self.cfg.k_reference)
        self.s_line.set_data(self.sim.time[sl], self.sim.sensitivity[sl])
        self.e_line.set_data(self.sim.time[sl], self.sim.deviation[sl])
        self.cursor_1.set_xdata([t, t]); self.cursor_2.set_xdata([t, t])
        return [*self.edges.values(), *self.nodes, *self.labels, self.info,
                self.k_line, self.s_line, self.e_line, self.cursor_1, self.cursor_2]
