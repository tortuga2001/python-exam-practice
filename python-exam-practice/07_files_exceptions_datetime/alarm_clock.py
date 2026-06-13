# Topic: Alarm clock start
# Source: TUTORIAL4.py, lines 1058-1072
# Purpose: time, datetime, pygame import, alarm_time input, and set_alarm function start.
# Note: Original code/comments preserved. Only this header was added.
# Extra note: pygame is an external package; audio playback logic is not completed in the source lines.

# Python Alarm Clock

import time 
import datetime
import pygame # works with audio files --> pip(Python package manager) install pygame

def set_alarm(alarm_time):
    # string representation of the time in military time format (HH:MM:SS)
    print(f"Alarm set for {alarm_time}.")
    sound_file = r"C:\Users\Azarnasr\Downloads\Wine Glass Shatter.mp3"

if __name__ == "__main__":
    alarm_time = input("Set the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)
