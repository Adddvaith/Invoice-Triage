import json

import numpy as np
from sklearn.ensemble import IsolationForest


def run(d):
    history = d["history"]
    if not history:
        raise ValueError("Missing history")
    med = {v: np.median([x[1] for x in history if x[0] == v]) for v, *_ in history}
    fallback = np.median([x[1] for x in history])

    def features(row):
        vendor, value, day, new_bank = row
        if value <= 0 or day not in range(7) or new_bank not in (0, 1):
            raise ValueError("Invalid invoice")
        return [np.log(value / med.get(vendor, fallback)), int(day >= 5), new_bank]

    model = IsolationForest(random_state=42, contamination=0.04).fit(
        list(map(features, history))
    )
    result = []
    for i, row in enumerate(d["queue"]):
        x = features(row)
        result.append(
            dict(
                index=i,
                vendor=row[0],
                unseen=row[0] not in med,
                median_multiple=round(float(np.exp(x[0])), 2),
                weekend=bool(x[1]),
                new_bank=bool(x[2]),
                score=float(-model.decision_function([x])[0]),
            )
        )
    return sorted(result, key=lambda r: -r["score"])


if __name__ == "__main__":
    import argparse
    from pathlib import Path

    parser = argparse.ArgumentParser(
        description="Rank unusual supplier invoices using vendor history and an Isolation Forest."
    )
    parser.add_argument("input", nargs="?", default="sample.json")

    args = parser.parse_args()
    payload = json.loads(Path(args.input).read_text(encoding="utf-8-sig"))
    print(json.dumps(run(payload), indent=2, ensure_ascii=False, allow_nan=False))
