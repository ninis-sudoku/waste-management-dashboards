"""Statistics for the dashboards."""
from datetime import datetime, timedelta


def average_fill(bins):
    return sum(b.fill_percentage for b in bins.values()) / len(bins)


def alert_bins(bins):
    return [b for b in bins.values() if b.is_alert_triggered()]


def collections_this_week(history):
    today = datetime.now().date()
    monday = today - timedelta(days=today.weekday())
    return sum(1 for r in history if r["action"] == "collected"
               and datetime.fromisoformat(r["time"]).date() >= monday)


def bin_history(history, num, limit=8):
    return [r for r in history if r["bin"] == num][-limit:]
