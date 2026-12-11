import os
from pathlib import Path

SERVER_URL = os.getenv("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
DEVICE_NAME = os.getenv("ANDROID_DEVICE_NAME", "emulator-5554")
UDID = os.getenv("ANDROID_UDID", "")
PACKAGE = "com.swaglabsmobileapp"
ACTIVITY = ".MainActivity"
USERNAME = "standard_user"
PROBLEM_USER = "problem_user"
PASSWORD = "secret_sauce"
WAIT_SECONDS = 20
BACKGROUND = 3
FOREGROUND = 4
RUN_ID = os.getenv("TEST_RUN_ID", "manual")
SCREENSHOTS = Path(__file__).resolve().parent / "screenshots" / RUN_ID
