from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg2
from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import Gauge
import psutil
import threading
import time

from backend.workload import (
    light_workload,
    medium_workload,
    heavy_workload
)

app = FastAPI()

# -----------------------------
# Prometheus Custom Metrics
# -----------------------------

cpu_metric = Gauge(
    "custom_cpu_usage",
    "CPU Usage Percentage"
)

memory_metric = Gauge(
    "custom_memory_usage",
    "Memory Usage Percentage"
)

# Current Pods (Simulated)
pod_metric = Gauge(
    "current_pods",
    "Current Running Pods"
)

# -----------------------------
# Background Monitoring
# -----------------------------

def monitor_system():

    while True:

        cpu = psutil.cpu_percent(interval=1)

        memory = psutil.virtual_memory().percent

        cpu_metric.set(cpu)

        memory_metric.set(memory)

        # -----------------------------------
        # Simulated Pod Scaling
        # -----------------------------------

        if cpu < 30:

            pods = 1

        elif cpu < 50:

            pods = 2

        elif cpu < 70:

            pods = 3

        elif cpu < 90:

            pods = 4

        else:

            pods = 5

        pod_metric.set(pods)

        time.sleep(2)


@app.on_event("startup")
def startup_event():

    threading.Thread(
        target=monitor_system,
        daemon=True
    ).start()

# -----------------------------
# CORS
# -----------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# PostgreSQL
# -----------------------------

conn = psycopg2.connect(
    host="localhost",
    database="university",
    user="postgres",
    password="nithya"
)

# -----------------------------
# Home
# -----------------------------

@app.get("/")
def home():

    return {
        "message": "MGRK University API Running"
    }

# -----------------------------
# Branch Rankings
# -----------------------------

@app.get("/branch-ranks")
def branch_ranks():

    # Medium CPU Workload
    medium_workload()

    cur = conn.cursor()

    cur.execute("""

        SELECT students.name,
               students.branch,
               AVG(marks.marks)

        FROM students

        JOIN marks
        ON students.id = marks.student_id

        GROUP BY students.id

        ORDER BY AVG(marks.marks) DESC

        LIMIT 10

    """)

    data = cur.fetchall()

    cur.close()

    return {
        "branch_ranks": data
    }

# -----------------------------
# College Rankings
# -----------------------------

@app.get("/college-ranks")
def college_ranks():

    # Heavy CPU Workload
    heavy_workload()

    cur = conn.cursor()

    cur.execute("""

        SELECT students.college,
               AVG(marks.marks)

        FROM students

        JOIN marks
        ON students.id = marks.student_id

        GROUP BY students.college

        ORDER BY AVG(marks.marks) DESC

    """)

    data = cur.fetchall()

    cur.close()

    return {
        "college_ranks": data
    }

# -----------------------------
# Student Result
# -----------------------------

@app.get("/result/{usn}")
def result(usn: str):

    # Light CPU Workload
    light_workload()

    cur = conn.cursor()

    cur.execute("""

        SELECT students.name,
               students.usn,
               students.branch,
               students.college,
               marks.subject,
               marks.marks

        FROM students

        JOIN marks
        ON students.id = marks.student_id

        WHERE students.usn=%s

    """, (usn,))

    data = cur.fetchall()

    cur.close()

    return {
        "result": data
    }

# -----------------------------
# Prometheus Metrics
# -----------------------------

Instrumentator().instrument(app).expose(app)