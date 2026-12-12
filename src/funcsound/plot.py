import matplotlib.pyplot as plt
from .types import Curve


def plot_curve_with_notes(curve: Curve, notes, path=None):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6))
    ax1.plot(curve.x, curve.y)
    ax1.set_title("Графік функції")
    ax1.grid(True)
    for n in notes:
        ax2.hlines(n.pitch, n.start, n.start + n.duration, linewidth=6)
    ax2.set_title("Ноти")
    ax2.set_xlabel("Час, с")
    ax2.set_ylabel("MIDI-висота")
    ax2.grid(True)
    fig.tight_layout()
    if path:
        fig.savefig(path)
        plt.close(fig)
    else:
        plt.show()