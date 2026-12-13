"""Matplotlib scene and animation for the rational–affective helix."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

from config import DemoConfig
from model import helix_state


class HelixVisualization:
    def __init__(self, config: DemoConfig):
        self.config = config
        self.fig = plt.figure(figsize=(13.5, 8), facecolor=config.background)
        self.ax = self.fig.add_axes([0.05, 0.08, 0.68, 0.84], projection="3d")
        self.ax.set_facecolor(config.background)
        self.panel = self.fig.add_axes([0.76, 0.13, 0.21, 0.72])
        self.panel.set_facecolor("#071224")
        self._configure_axes()
        self._draw_mces()
        self._create_dynamic_artists()
        self.update(0)

    def _configure_axes(self):
        c = self.config
        limit = c.radius * 1.75
        self.ax.set(xlim=(-limit, limit), ylim=(-limit, limit),
                    zlim=(-c.height / 2 - 0.8, c.height / 2 + 0.8))
        self.ax.set_box_aspect((1, 1, 1.7))
        self.ax.set_axis_off()
        self.fig.suptitle("Rational–Affective Double Helix",
                          color="#F5F9FF", fontsize=20, fontweight="bold", y=0.96)
        self.fig.text(0.39, 0.91, "Unity and struggle within the Macro Cognitive Enclosure Space",
                      ha="center", color="#A8BED3", fontsize=10)

    def _draw_mces(self):
        c = self.config
        radius = c.radius * 1.48
        theta = np.linspace(0, 2 * np.pi, 48)
        z = np.linspace(-c.height / 2 - 0.45, c.height / 2 + 0.45, 18)
        theta_grid, z_grid = np.meshgrid(theta, z)
        x = radius * np.cos(theta_grid)
        y = radius * np.sin(theta_grid)
        self.ax.plot_wireframe(x, y, z_grid, rstride=3, cstride=5,
                               color=c.boundary_color, alpha=0.075, linewidth=0.55)
        self.ax.text(0, 0, c.height / 2 + 0.65, "MCES  |  bounded macro space",
                     color=c.boundary_color, ha="center", fontsize=9)
        self.ax.plot([0, 0], [0, 0], [-c.height / 2, c.height / 2],
                     color="#91A4B7", alpha=0.32, linewidth=1.1, linestyle="--")
        self.ax.text(0.15, 0.15, -c.height / 2, "time / cognitive evolution",
                     color="#91A4B7", fontsize=8)

    def _create_dynamic_artists(self):
        c = self.config
        (self.rational_line,) = self.ax.plot([], [], [], color=c.rational_color, linewidth=3)
        (self.affective_line,) = self.ax.plot([], [], [], color=c.affective_color, linewidth=3)
        self.links = [self.ax.plot([], [], [], color=c.link_color, alpha=0.30,
                                   linewidth=0.8)[0] for _ in range(24)]
        self.rational_head = self.ax.scatter([], [], [], color=c.rational_color, s=80)
        self.affective_head = self.ax.scatter([], [], [], color=c.affective_color, s=80)

        self.panel.set(xlim=(0, 1), ylim=(0, 1))
        self.panel.set_xticks([])
        self.panel.set_yticks([])
        for spine in self.panel.spines.values():
            spine.set_color("#233B56")
        self.panel.text(0.08, 0.94, "MENTAL RESOURCES", color="#DCEBFA",
                        fontsize=11, fontweight="bold", transform=self.panel.transAxes)
        self.panel.text(0.08, 0.79, "Rationality", color=c.rational_color,
                        fontsize=10, transform=self.panel.transAxes)
        self.panel.text(0.08, 0.61, "Sensibility", color=c.affective_color,
                        fontsize=10, transform=self.panel.transAxes)
        self.r_bar = self.panel.barh([0.73], [0.5], height=0.06, color=c.rational_color)[0]
        self.s_bar = self.panel.barh([0.55], [0.5], height=0.06, color=c.affective_color)[0]
        self.r_value = self.panel.text(0.84, 0.79, "", ha="right", color=c.rational_color,
                                       fontsize=10, transform=self.panel.transAxes)
        self.s_value = self.panel.text(0.84, 0.61, "", ha="right", color=c.affective_color,
                                       fontsize=10, transform=self.panel.transAxes)
        self.panel.text(0.08, 0.41, "qR + qS = 1", color="#DCEBFA", fontsize=11,
                        transform=self.panel.transAxes)
        self.panel.text(0.08, 0.28, "Cross-links: interdependence\nLocal waves: bounded struggle\nWhole helix: dialectical unity",
                        color="#A8BED3", fontsize=8.5, linespacing=1.6,
                        transform=self.panel.transAxes)
        self.panel.text(0.08, 0.08, "Conceptual visualization only\nNot a psychological or biological law",
                        color="#F2CE77", fontsize=8, linespacing=1.45,
                        transform=self.panel.transAxes)
        self.fig.legend(handles=[
            Line2D([0], [0], color=c.rational_color, lw=3, label="Rationality"),
            Line2D([0], [0], color=c.affective_color, lw=3, label="Sensibility"),
        ], loc="lower center", ncol=2, frameon=False, labelcolor="#DCEBFA")

    def update(self, frame: int):
        c = self.config
        t = frame * c.interval_ms / 1000.0
        state = helix_state(t, c)
        r, s = state.rational, state.affective
        self.rational_line.set_data_3d(r[:, 0], r[:, 1], r[:, 2])
        self.affective_line.set_data_3d(s[:, 0], s[:, 1], s[:, 2])

        indices = np.linspace(4, c.samples - 5, len(self.links), dtype=int)
        for line, idx in zip(self.links, indices):
            line.set_data_3d([r[idx, 0], s[idx, 0]], [r[idx, 1], s[idx, 1]],
                             [r[idx, 2], s[idx, 2]])
        self.rational_head._offsets3d = ([r[-1, 0]], [r[-1, 1]], [r[-1, 2]])
        self.affective_head._offsets3d = ([s[-1, 0]], [s[-1, 1]], [s[-1, 2]])

        # Resource share changes emphasis symmetrically; it does not change geometry.
        self.rational_line.set_linewidth(1.7 + 3.0 * state.q_rational)
        self.affective_line.set_linewidth(1.7 + 3.0 * state.q_affective)
        self.r_bar.set_width(state.q_rational)
        self.s_bar.set_width(state.q_affective)
        self.r_value.set_text(f"{state.q_rational:.2f}")
        self.s_value.set_text(f"{state.q_affective:.2f}")
        self.ax.view_init(elev=19 + 3 * np.sin(0.22 * t), azim=-63 + 5.2 * t)
        return [self.rational_line, self.affective_line, *self.links,
                self.rational_head, self.affective_head, self.r_bar, self.s_bar,
                self.r_value, self.s_value]
