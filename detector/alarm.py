
"""
=====================================================
AI Sleep Alarm Detector
Alarm Module

Author: Tushar Vala
=====================================================
"""

import os
import threading
import pygame


class Alarm:
    """Controls the sleep detection alarm."""

    def __init__(self, alarm_file="static/audio/alarm.mp3"):

        self.alarm_file = alarm_file
        self.is_playing = False

        self.lock = threading.Lock()
        self.initialized = False

        try:
            if not pygame.mixer.get_init():
                pygame.mixer.init()

            self.initialized = True
            print("Alarm System Initialized Successfully")

        except Exception as e:
            print("Alarm Initialization Error:", e)

    # ==========================================
    # PLAY ALARM
    # ==========================================

    def play(self):

        with self.lock:

            if not self.initialized:
                print("Alarm system is not initialized.")
                return

            if self.is_playing:
                return

            if not os.path.exists(self.alarm_file):
                print(f"Alarm file not found: {self.alarm_file}")
                return

            try:
                pygame.mixer.music.load(self.alarm_file)
                pygame.mixer.music.play(-1)

                self.is_playing = True

                print("Alarm Started!")

            except Exception as e:
                self.is_playing = False
                print("Alarm Playback Error:", e)

    # ==========================================
    # STOP ALARM
    # ==========================================

    def stop(self):

        with self.lock:

            if not self.initialized:
                return

            try:
                if pygame.mixer.music.get_busy():
                    pygame.mixer.music.stop()

                self.is_playing = False

            except Exception as e:
                print("Alarm Stop Error:", e)

    # ==========================================
    # ALARM STATUS
    # ==========================================

    def status(self):

        return {
            "playing": self.is_playing
        }

    # ==========================================
    # RELEASE RESOURCES
    # ==========================================

    def release(self):

        self.stop()

        with self.lock:

            if self.initialized:

                try:
                    pygame.mixer.quit()
                    self.initialized = False

                    print("Alarm Resources Released")

                except Exception as e:
                    print("Alarm Release Error:", e)
