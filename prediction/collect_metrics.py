import requests
import pandas as pd
import time
import os

from datetime import datetime

PROMETHEUS = "http://localhost:9090/api/v1/query"

CSV = "prediction/time_series_dataset.csv"

TRAFFIC_LOG = "load_test/logs/traffic_log.csv"


def query(metric):

    try:

        r = requests.get(
            PROMETHEUS,
            params={"query": metric}
        ).json()

        result = r["data"]["result"]

        if result:
            return float(result[0]["value"][1])

    except:
        return 0

    return 0


def get_latest_traffic():

    if not os.path.exists(TRAFFIC_LOG):

        return 0, "Low", "None"

    try:

        df = pd.read_csv(TRAFFIC_LOG)

        if len(df) == 0:

            return 0, "Low", "None"

        last = df.iloc[-1]

        return (

            int(last["CurrentUsers"]),

            last["LoadLevel"],

            last["MostRequestedAPI"]

        )

    except:

        return 0, "Low", "None"


while True:

    cpu = query("custom_cpu_usage")

    memory = query("custom_memory_usage")

    requests_sec = query(
        "sum(rate(http_requests_total[15s]))"
    )

    response_time = query(
        "rate(http_request_duration_seconds_sum[15s])"
    )

    users, load, api = get_latest_traffic()

    row = pd.DataFrame([{

        "Timestamp": datetime.now(),

        "CurrentUsers": users,

        "CPU": cpu,

        "Memory": memory,

        "RequestsPerSecond": requests_sec,

        "ResponseTime": response_time,

        "LoadLevel": load,

        "MostRequestedAPI": api

    }])

    if os.path.exists(CSV):

        old = pd.read_csv(CSV)

        row = pd.concat([old, row], ignore_index=True)

    row.to_csv(CSV, index=False)

    print(row.tail(1))

    time.sleep(5)