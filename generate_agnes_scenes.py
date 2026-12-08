import os
import re
import time
from pathlib import Path

import requests

API_ROOT = "https://apihub.agnes-ai.com"
MODEL = "agnes-video-2.5-flash"
API_KEY = os.environ.get("AGNES_API_KEY")
ALLOW_PAID_VIDEO_GENERATION = os.environ.get("ALLOW_PAID_VIDEO_GENERATION", "false").lower() == "true"
CONTENT_DIR = Path("content")
VIDEO_DIR = Path("assets/videos")
POLL_SECONDS = 10
MAX_POLLS = 90
# Fail fast when the provider queue is unavailable; completed scenes are cached.
QUEUE_RETRY_DELAYS = (60, 60, 60)

SCENE_FILENAMES = (
    "agnes_01_scene.mp4",
    "agnes_02_scene.mp4",
    "agnes_03_scene.mp4",
    "agnes_04_scene.mp4",
    "agnes_05_scene.mp4",
    "agnes_06_scene.mp4",
)

CONTINUITY_PROMPT = """
Create a vertical 9:16 photorealistic live-action Telugu joint-family drama in a modest,
clean contemporary Hyderabad apartment. Preserve the same fictional cast identities,
faces, ages, hairstyles and wardrobe across all six scenes:
- అత్తయ్య: middle-aged woman, deep green saree with red-and-gold border, mature female voice.
- మామయ్య: older man, neat traditional shirt and dhoti, calm mature male voice.
- పెద్ద కోడలు: adult woman, mustard-yellow kurta/saree, long braid, distinct warm female voice.
- పెద్ద కొడుకు: adult man, simple traditional shirt and dhoti, distinct male voice.
- చిన్న కోడలు: adult woman, maroon/magenta kurta/saree, distinct face and hairstyle, female voice.
- చిన్న కూతురు/చెల్లి: younger adult woman, distinct styling and female voice.
- పెద్దబ్బాయి, చిన్నబ్బాయి: two school-age boys; పెద్దమ్మాయి, చిన్నమ్మాయి: two school-age girls.
Children are fictional, age-appropriate and modestly dressed.
Only include characters needed for the current scene. Show natural household acting,
believable movement, expressive but realistic faces, stable room geography and warm
practical indoor lighting. Use medium shots and close-ups with motivated actions.
No cartoon, slideshow, montage of still images, text, logos, subtitles, extra fingers,
duplicated people or unrelated B-roll. Original fictional story only.
""".strip()
