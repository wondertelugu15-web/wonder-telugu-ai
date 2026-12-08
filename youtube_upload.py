import os
import json
from pathlib import Path

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

SCOPES = [
    "https://www.googleapis.com/auth/youtube.upload",
    "https://www.googleapis.com/auth/youtube.readonly"
]

def main():
    video_file = Path("wonder_telugu_video.mp4")
    if not video_file.exists():
        raise FileNotFoundError("Video file not found")

    token_json = os.environ.get("YOUTUBE_TOKEN_JSON", "").strip()
    if not token_json:
        raise SystemExit("Missing YOUTUBE_TOKEN_JSON environment variable.")
    token_data = json.loads(token_json)

    credentials = Credentials.from_authorized_user_info(token_data, scopes=SCOPES)
    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    youtube = build("youtube", "v3", credentials=credentials)

    content_files = sorted(Path("content").glob("episode_20*.md"))
    if not content_files:
        content_files = sorted(Path("content").glob("episode_*.md"))
    if not content_files:
        raise FileNotFoundError("Family episode script not found")

    content = content_files[-1].read_text(encoding="utf-8")
    first_heading = next((line.lstrip("# ").strip() for line in content.splitlines()
                          if line.startswith("# ") and line.strip("# ")), "Wonder Telugu Family Episode")
    title = first_heading[:100]

    body = {
        "snippet": {
            "title": title,
            "description": (
                "Wonder Telugu కుటుంబ కథలు — అత్తయ్య, మామయ్య, కోడళ్లు, కొడుకులు, "
                "పిల్లల మధ్య జరిగే కల్పిత కుటుంబ సంఘటనలు.\n\n"
                "ఇది కుటుంబ వినోదం కోసం రూపొందించిన కల్పిత కథ."
            ),
            "categoryId": "24",
            "tags": ["Wonder Telugu", "Telugu Family Drama", "Telugu Stories"]
        },
        "status": {
            # Keep private until the owner reviews and deliberately publishes it.
            "privacyStatus": "private",
            "selfDeclaredMadeForKids": False
        }
    }

    media = MediaFileUpload(str(video_file), mimetype="video/mp4", resumable=True)
    result = youtube.videos().insert(
        part="snippet,status", body=body, media_body=media
    ).execute()

    print("YouTube upload completed as PRIVATE.")
    print("Video ID:", result["id"])
    print("Video URL: https://www.youtube.com/watch?v=" + result["id"])

if __name__ == "__main__":
    main()
