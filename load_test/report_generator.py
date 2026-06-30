import csv
import os

from datetime import datetime
import load_test.config as config

LOG_FILE = "load_test/logs/traffic_log.csv"


def save_report(users, level):

    file_exists = os.path.exists(LOG_FILE)

    with open(
        LOG_FILE,
        "a",
        newline=""
    ) as f:

        writer = csv.writer(f)

        # Write header only once
        if not file_exists:

            writer.writerow([

                "Timestamp",

                "CurrentUsers",

                "LoadLevel",

                "MostRequestedAPI"

            ])

        writer.writerow([

            datetime.now(),

            users,

            level,

            config.MOST_REQUESTED_API

        ])