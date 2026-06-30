import random
import time
import requests
import load_test.config as config

from load_test.config import (
    BASE_URL,
    USNS
)

def simulate_student(student_id):

    try:

        # -----------------------------
        # Select API based on probability
        # -----------------------------

        action = random.choices(

            population=[
                "result",
                "branch",
                "college"
            ],

            weights=[
                70,
                20,
                10
            ]

        )[0]

        # -----------------------------
        # Student Result API
        # -----------------------------

        if action == "result":

            usn = random.choice(USNS)

            config.API_COUNTER["/result"] += 1

            config.MOST_REQUESTED_API = "/result"

            requests.get(

                f"{BASE_URL}/result/{usn}",

                timeout=5

            )

        # -----------------------------
        # Branch Ranking API
        # -----------------------------

        elif action == "branch":

            config.API_COUNTER["/branch-ranks"] += 1

            config.MOST_REQUESTED_API = "/branch-ranks"

            requests.get(

                f"{BASE_URL}/branch-ranks",

                timeout=5

            )

        # -----------------------------
        # College Ranking API
        # -----------------------------

        else:

            config.API_COUNTER["/college-ranks"] += 1

            config.MOST_REQUESTED_API = "/college-ranks"

            requests.get(

                f"{BASE_URL}/college-ranks",

                timeout=5

            )

        # Simulate user browsing time

        time.sleep(random.uniform(1, 3))

    except Exception as e:

        print(f"Student {student_id}: {e}")