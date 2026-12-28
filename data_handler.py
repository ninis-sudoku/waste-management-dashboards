"""Bin model and JSON storage."""
import json
import os
from datetime import datetime

FILE = os.path.join(os.path.dirname(__file__), "data", "bin_data.json")
ALERT_LEVEL = 70


class MainBin:
    def __init__(self, main_bin_num, fill_percentage=0, updated="-"):
        self.main_bin_num = main_bin_num
        self.fill_percentage = fill_percentage
        self.updated = updated

    @property
    def status(self):
        return self.get_classification()

    def get_classification(self):
        if self.fill_percentage == 0:
            return "Empty"
        if self.fill_percentage < ALERT_LEVEL:
            return "Moderate"
        if self.fill_percentage < 100:
            return "Almost Full"
        return "Full"

    def add_trash(self, amount=5):
        self.fill_percentage = min(100, self.fill_percentage + amount)

    def empty_bin(self):
        self.fill_percentage = 0

    def is_alert_triggered(self):
        return self.fill_percentage >= ALERT_LEVEL


main_bins = {n: MainBin(n) for n in range(1, 5)}
history = []  # one record per change: time, bin, fill, action


def load_data():
    """Load saved data. Returns a warning message, or None."""
    try:
        with open(FILE, encoding="utf-8") as f:
            data = json.load(f)
        for key, saved in data["bins"].items():
            main_bins[int(key)] = MainBin(int(key), saved["fill"], saved["updated"])
        history[:] = data["history"]
    except FileNotFoundError:
        return None
    except (OSError, ValueError, KeyError, TypeError):
        try:
            os.replace(FILE, FILE + ".bak")
        except OSError:
            pass
        return "Saved data could not be read. Starting with empty bins."
    return None


def save_data():
    data = {"bins": {n: {"fill": b.fill_percentage, "updated": b.updated}
                     for n, b in main_bins.items()},
            "history": history}
    os.makedirs(os.path.dirname(FILE), exist_ok=True)
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def record(main_bin, action):
    """Timestamp a change and save it."""
    now = datetime.now()
    main_bin.updated = now.strftime("%H:%M")
    history.append({"time": now.isoformat(timespec="seconds"),
                    "bin": main_bin.main_bin_num,
                    "fill": main_bin.fill_percentage, "action": action})
    save_data()
