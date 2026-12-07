"""100 synchronized read-only requests to the disposable CI HTTP server."""
from concurrent.futures import ThreadPoolExecutor
from math import ceil
import json
import os
from threading import Barrier
from time import perf_counter
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:8089/api/nexus"
CLIENTS = 100


def main():
    login = Request(BASE + "/login", data=json.dumps({
        "username": "student_a1", "password": os.environ["NEXUS_STUDENT_PASSWORD"]
    }).encode(), headers={"Content-Type": "application/json"})
    with urlopen(login, timeout=5) as response:
        token = json.load(response)["token"]

    start = Barrier(CLIENTS + 1)

    def read(_):
        req = Request(BASE + "/materials", headers={"Authorization": f"Bearer {token}"})
        start.wait(timeout=15)
        begin = perf_counter()
        try:
            with urlopen(req, timeout=8) as res:
                rows = json.load(res)
                return perf_counter() - begin, res.status, bool(rows) and all(
                    row["class_id"] == "A" for row in rows)
        except (OSError, ValueError):
            return perf_counter() - begin, 0, False

    with ThreadPoolExecutor(max_workers=CLIENTS) as workers:
        jobs = [workers.submit(read, n) for n in range(CLIENTS)]
        begin = perf_counter()
        start.wait(timeout=15)
        results = [job.result() for job in jobs]
        elapsed = perf_counter() - begin
    p95 = sorted(row[0] for row in results)[ceil(CLIENTS * .95)-1]
    ok = sum(status == 200 and scoped for _, status, scoped in results)
    print(f"BENCH clients={CLIENTS} ok={ok} p95_ms={p95*1000:.1f} throughput_rps={ok/elapsed:.1f}")
    if ok != CLIENTS or p95 > 2:
        raise SystemExit("Read-only scenario failed result or 2s P95 threshold.")


if __name__ == "__main__":
    main()
