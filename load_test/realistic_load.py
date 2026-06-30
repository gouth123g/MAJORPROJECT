import threading
import random
import time
import load_test.config as config

from load_test.config import (
    INITIAL_USERS,
    MAX_USERS,
    USER_INCREMENT,
    REQUEST_INTERVAL
)

from load_test.traffic_schedule import traffic_levels
from load_test.user_simulator import simulate_student
from load_test.report_generator import save_report

# -----------------------------
# Initial Values
# -----------------------------

current_users = INITIAL_USERS
direction = 1
student_id = 1
active_threads = []

print("=" * 60)
print("      MGRK UNIVERSITY REALISTIC LOAD SIMULATION")
print("=" * 60)

while True:

    # ----------------------------------------
    # Determine Current Load Level
    # ----------------------------------------

    level = "Low"

    for users, load in traffic_levels:

        if current_users <= users:
            level = load
            break

    # ----------------------------------------
    # Update Runtime Variables
    # ----------------------------------------

    config.CURRENT_USERS = current_users
    config.CURRENT_LOAD_LEVEL = level

    # ----------------------------------------
    # Display Current Status
    # ----------------------------------------

    print("\n===================================================")
    print(f"Current Active Users : {current_users}")
    print(f"Traffic Level        : {level}")
    print(f"Most Requested API   : {config.MOST_REQUESTED_API}")
    print("===================================================")

    # ----------------------------------------
    # Save Report
    # ----------------------------------------

    save_report(current_users, level)

    # ----------------------------------------
    # Create Student Threads
    # ----------------------------------------

    while len(active_threads) < current_users:

        thread = threading.Thread(
            target=simulate_student,
            args=(student_id,),
            daemon=True
        )

        thread.start()

        active_threads.append(thread)

        student_id += 1

        # Random student arrival time
        time.sleep(random.uniform(0.3, 1.5))

    # ----------------------------------------
    # Remove Finished Threads
    # ----------------------------------------

    active_threads = [

        thread

        for thread in active_threads

        if thread.is_alive()

    ]

    # ----------------------------------------
    # Wait Before Next Batch
    # ----------------------------------------

    time.sleep(REQUEST_INTERVAL)

    # ----------------------------------------
    # Increase / Decrease Users
    # ----------------------------------------

    current_users += USER_INCREMENT * direction

    if current_users >= MAX_USERS:

        current_users = MAX_USERS
        direction = -1

    elif current_users <= INITIAL_USERS:

        current_users = INITIAL_USERS
        direction = 1