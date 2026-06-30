# ==========================================
# MGRK UNIVERSITY LOAD TEST CONFIGURATION
# ==========================================

# Backend URL
BASE_URL = "http://127.0.0.1:8000"

# Sample USNs
USNS = [
    "1MG23IS001",
    "1MG23IS002",
    "1MG24IS001",
    "1MG24IS002",
    "1MG25IS001",
    "1MG25IS002",
    "1MG26IS001",
    "1MG26IS002"
]

# ==========================================
# Load Generator Configuration
# ==========================================

INITIAL_USERS = 5

MAX_USERS = 300

USER_INCREMENT = 10

REQUEST_INTERVAL = 5

# ==========================================
# Runtime Variables
# ==========================================

CURRENT_USERS = 0

CURRENT_LOAD_LEVEL = "Low"

MOST_REQUESTED_API = "None"

API_COUNTER = {
    "/result": 0,
    "/branch-ranks": 0,
    "/college-ranks": 0
}