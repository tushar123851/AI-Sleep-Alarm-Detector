
from utils.logger import SleepLogger

# Initialize logger
logger = SleepLogger()

try:
    # Save sleep detection information
    logger.log(
        ear=0.18,
        status="SLEEPING",
        blink_count=12,
        sleep_events=3,
        alarm="YES"
    )

    print("Log Saved Successfully!")

except Exception as e:
    print("Logger Error:", e)
