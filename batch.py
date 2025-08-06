import pandas as pd
import requests
import argparse
import logging
import os

# Ensure logs directory exists
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/batch_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def main(input_file):
    df = pd.read_csv(input_file,index_col = 0)
    results = []
    total_prob = 0.0
    failures = 0

    for i, row in df.iterrows():
        payload = {"customer": row.to_dict()}
        try:
            resp = requests.post("http://localhost:8000/predict", json=payload)
            resp.raise_for_status()
            res = resp.json()
            results.append({**row.to_dict(), **res})
            total_prob += res["churn_probability"]
        except Exception as e:
            failures += 1
            logging.warning(f"Row {i} failed: {e}")

    out_df = pd.DataFrame(results)
    out_df.to_csv("scored_customers.csv", index=False)

    logging.info(f"Total requests: {len(df)}")
    logging.info(f"Failed requests: {failures}")
    avg_prob = total_prob / len(results) if results else 0
    logging.info(f"Average churn probability: {avg_prob:.2f}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    main(args.input)
