"""Matplotlib charts embedded in Tkinter."""
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from analytics import average_fill, bin_history

COLOURS = {"Empty": "#9ca3af", "Moderate": "#16a34a",
           "Almost Full": "#f59e0b", "Full": "#dc2626"}


def _embed(figure, parent):
    canvas = FigureCanvasTkAgg(figure, master=parent)
    canvas.draw()
    return canvas.get_tk_widget()


def gauge(parent, main_bin):
    fig = Figure(figsize=(3.6, 3), layout="constrained")
    ax = fig.add_subplot()
    fill = main_bin.fill_percentage
    ax.pie([fill, 100 - fill], colors=[COLOURS[main_bin.status], "#e5e7eb"],
           startangle=90, counterclock=False, wedgeprops={"width": 0.25})
    ax.text(0, 0, f"{fill}%\n{main_bin.status}", ha="center", va="center", fontsize=14)
    ax.set_title("Main Bin Status")
    return _embed(fig, parent)


def distribution(parent, bins):
    fig = Figure(figsize=(4.2, 2.8), layout="constrained")
    ax = fig.add_subplot()
    states = [b.status for b in bins.values()]
    counts = {s: states.count(s) for s in COLOURS if s in states}
    ax.pie(counts.values(), labels=[f"{s} ({n})" for s, n in counts.items()],
           colors=[COLOURS[s] for s in counts], wedgeprops={"width": 0.35},
           textprops={"fontsize": 8})
    ax.text(0, 0, f"{average_fill(bins):.0f}%\navg", ha="center", va="center")
    ax.set_title("Bin Distribution")
    return _embed(fig, parent)


def trend(parent, history, numbers):
    fig = Figure(figsize=(5, 2.8), layout="constrained")
    ax = fig.add_subplot()
    # x = order of updates, so every bin shares one time axis
    recent = history[-12:]
    for num in numbers:
        points = [(i, r["fill"]) for i, r in enumerate(recent) if r["bin"] == num]
        if len(numbers) == 1:
            points = list(enumerate(r["fill"] for r in bin_history(history, num)))
            recent = bin_history(history, num)
        if points:
            ax.plot(*zip(*points), marker="o", label=f"Bin {num}")
    ax.set_xticks(range(len(recent)), [r["time"][11:16] for r in recent],
                  rotation=45, fontsize=7)
    ax.set_ylim(0, 105)
    ax.set_ylabel("Fill %")
    ax.set_title("Bin Fill Trend")
    if ax.lines:
        ax.legend(fontsize=7)
    else:
        ax.text(0.5, 0.5, "No readings yet", transform=ax.transAxes, ha="center")
    return _embed(fig, parent)
