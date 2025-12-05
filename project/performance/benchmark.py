from project.util import db

import time
from concurrent.futures import ThreadPoolExecutor
import csv

CONNECTION_LIST = [1, 2, 5, 10, 20, 50]
QUERIES_PER_CONNECTION = 100

import pandas as pd


def worker():
    for _ in range(QUERIES_PER_CONNECTION):
        db.get_all_subscribers()

def run_job(connection_count):
    with ThreadPoolExecutor(max_workers=connection_count) as ex:
        ex.map(lambda _: worker(), range(connection_count))

def benchmark_QPS_QPC() -> bool:
    results = []

    for conn_count in CONNECTION_LIST:
        start = time.perf_counter()
        run_job(conn_count)
        elapsed = time.perf_counter() - start

        total_queries = conn_count * QUERIES_PER_CONNECTION
        qps = total_queries / elapsed

        print(f"connections={conn_count}, QPS={qps:.1f}")

        results.append((conn_count, qps))

    print(results)
    # with open("benchmark_results.csv", "w", newline="") as f:
    #     writer = csv.writer(f)
    #     writer.writerow(["connections", "qps"])
    #     writer.writerows(results)

    # print("Saved benchmark_results.csv")


    # df = pd.read_csv("benchmark_summary.csv")
    if results is not None:
        return False
    return True