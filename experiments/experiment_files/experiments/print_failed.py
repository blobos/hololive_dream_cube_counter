import glob
import json

for path in sorted(glob.glob("*.json")):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)

    s = data.get("summary", {})
    wrong = [r for r in data.get("results", []) if not r["score"]["exact"]]

    print(f"\n=== {path} ===")
    print(
        f"Exact: {s.get('exact_images')}/{s.get('images')} "
        f"({s.get('image_accuracy_pct')}%) | "
        f"Mismatched labels: {s.get('mismatched_labels')} | "
        f"Abs error: {s.get('absolute_error')}"
    )

    for r in wrong:
        print(f"  {r['image']}:")
        for label, diff in r["score"]["mismatches"].items():
            print(
                f"    - {label}: prediction={diff['prediction']} "
                f"vs ground_truth={diff['ground_truth']}"
            )