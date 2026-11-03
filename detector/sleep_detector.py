
"""
=====================================================
AI Sleep Alarm Detector
Sleep Detection Module

Author: Tushar Vala
=====================================================
"""

import time

from utils.config import EAR_THRESHOLD


class SleepDetector:
    """
    Detect prolonged eye closure using EAR and time.
    """

    def __init__(
        self,
        ear_threshold=EAR_THRESHOLD,
        sleep_duration=2.0,
        blink_min_duration=0.05,
        blink_max_duration=0.40
    ):

        self.ear_threshold = ear_threshold
        self.sleep_duration = sleep_duration

        self.blink_min_duration = blink_min_duration
        self.blink_max_duration = blink_max_duration

        self.eye_closed = False
        self.sleeping = False

        self.status = "AWAKE"

        self.closed_start_time = None

        self.blink_counter = 0
        self.total_sleep_events = 0

        self.total_closed_duration = 0.0

        self.start_time = time.time()

    # ==========================================
    # UPDATE SLEEP DETECTION
    # ==========================================

    def update(self, ear):

        current_time = time.time()

        # Check eye closure
        if ear < self.ear_threshold:

            if not self.eye_closed:

                self.eye_closed = True
                self.closed_start_time = current_time

            closed_duration = (
                current_time - self.closed_start_time
            )

            # Detect prolonged eye closure
            if closed_duration >= self.sleep_duration:

                if not self.sleeping:

                    self.total_sleep_events += 1

                self.sleeping = True
                self.status = "SLEEPING"

            else:

                self.status = "EYES_CLOSED"

        else:

            # Calculate closure duration
            if self.eye_closed and self.closed_start_time is not None:

                closed_duration = (
                    current_time - self.closed_start_time
                )

                self.total_closed_duration += closed_duration

                # Count only normal-duration blinks
                if (
                    self.blink_min_duration
                    <= closed_duration
                    <= self.blink_max_duration
                ):

                    self.blink_counter += 1

            # Reset closure state
            self.eye_closed = False
            self.closed_start_time = None

            self.sleeping = False
            self.status = "AWAKE"

        return self.status

    # ==========================================
    # GET STATUS
    # ==========================================

    def get_status(self):

        return self.status

    # ==========================================
    # CHECK SLEEPING
    # ==========================================

    def is_sleeping(self):

        return self.sleeping

    # ==========================================
    # GET STATISTICS
    # ==========================================

    def get_statistics(self):

        current_time = time.time()

        current_closed_duration = 0.0

        if self.eye_closed and self.closed_start_time is not None:

            current_closed_duration = (
                current_time - self.closed_start_time
            )

        return {

            "status": self.status,

            "blink_count": self.blink_counter,

            "sleep_events": self.total_sleep_events,

            "eye_closed": self.eye_closed,

            "sleeping": self.sleeping,

            "closed_duration": round(
                current_closed_duration,
                2
            ),

            "total_closed_duration": round(
                self.total_closed_duration + current_closed_duration,
                2
            ),

            "running_time": round(
                current_time - self.start_time,
                2
            )
        }

    # ==========================================
    # RESET DETECTOR
    # ==========================================

    def reset(self):

        self.eye_closed = False
        self.sleeping = False

        self.status = "AWAKE"

        self.closed_start_time = None

        self.blink_counter = 0
        self.total_sleep_events = 0

        self.total_closed_duration = 0.0

        self.start_time = time.time()
