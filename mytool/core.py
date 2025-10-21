import logging
import os
import random
from time import sleep


from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

# --- logging pattern ---
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
)
log=logging.getLogger(__name__)

#--- dotenv pattern---
#Loads variables from .env if present.
# Keep secrets in .env, and commit only .env.example.
load_dotenv()

API_KEY = os.getenv("API_KEY", "missing")

class FlakyError(RuntimeError):
    pass

#--- retries with exponential backoff ---
@retry(
    reraise=True,
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=0.5),
    retry=retry_if_exception_type(FlakyError),
)
def flaky_operation():
    """Toy function that randomly fauls to show retries."""
    x = random.random()
    log.info("Attempting call; random=%.3f", x)
    if x< 0.7:
        raise FlakyError("Randomized Transient Failure")
    sleep(0.2)
    return "success"

def run(name: str) -> str:
    log.info("Hello, %s! Using API_KEY=%s", name, API_KEY[:3] + "..." if API_KEY!="missing" else "missing")
    result = flaky_operation()
    log.info("Result = %s", result)
    return result