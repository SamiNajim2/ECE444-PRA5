import time, statistics, os
from datetime import datetime, timezone
import requests
import pandas as pd
import matplotlib.pyplot as plt

API_URL = "http://serve-sentiment-env-1.eba-ympv7juj.us-east-2.elasticbeanstalk.com/predict"
TEST_CASES = {
    "fake_1": "Breaking: Miracle pill cures all diseases instantly!",
    "fake_2": "Government confirms the moon is made of cheese.",
    "real_1": "The central bank raised interest rates by 0.25% today.",
    "real_2": "WHO released updated seasonal influenza guidance."
}
CALLS = 100
OUT_DIR = "results"
TIMEOUT = 20

os.makedirs(OUT_DIR, exist_ok=True)

def now_utc():
    return datetime.now(timezone.utc).isoformat()

def run_case(name, text):
    rows, latencies = [], []
    for i in range(1, CALLS + 1):
        start_ts = now_utc()
        t0 = time.perf_counter()
        try:
            r = requests.post(API_URL, json={"text": text}, timeout=TIMEOUT)
            elapsed_ms = (time.perf_counter() - t0) * 1000
            end_ts = now_utc()
            pred = None
            try:
                pred = r.json().get("prediction")
            except Exception:
                pass
            rows.append({
                "idx": i,
                "start_time_utc": start_ts,
                "end_time_utc": end_ts,
                "latency_ms": round(elapsed_ms, 2),
                "status_code": r.status_code,
                "prediction": pred
            })
            if r.ok:
                latencies.append(elapsed_ms)
        except Exception:
            elapsed_ms = (time.perf_counter() - t0) * 1000
            end_ts = now_utc()
            rows.append({
                "idx": i,
                "start_time_utc": start_ts,
                "end_time_utc": end_ts,
                "latency_ms": round(elapsed_ms, 2),
                "status_code": "ERR",
                "prediction": None
            })

    df = pd.DataFrame(rows)
    csv_path = os.path.join(OUT_DIR, f"{name}_100_calls.csv")
    df.to_csv(csv_path, index=False)
    print(f"[{name}] -> {csv_path} ({len(df)} rows)")

    avg = round(statistics.mean(latencies), 2) if latencies else None
    return latencies, avg

all_latencies, averages = {}, {}
for name, text in TEST_CASES.items():
    lat, avg = run_case(name, text)
    all_latencies[name] = lat
    averages[name] = avg

print("\nAverage latency (ms):")
for k, v in averages.items():
    print(f"  {k}: {v} ms")

plt.figure()
labels = list(all_latencies.keys())
data = [all_latencies[k] for k in labels]
plt.boxplot(data, labels=labels)
plt.ylabel("Latency (ms)")
plt.title("API Latency (100 calls per test case)")
plot_path = os.path.join(OUT_DIR, "latency_boxplot.png")
plt.savefig(plot_path, dpi=150, bbox_inches="tight")
print(f"Saved boxplot: {plot_path}")
