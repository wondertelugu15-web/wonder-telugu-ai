from __future__ import annotations
import json, os, re, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
OUT_DIR = Path("content")
CAST = ["అత్తయ్య","మామయ్య","పెద్ద కోడలు","పెద్ద కొడుకు","చిన్న కోడలు","చిన్న కూతురు/చెల్లి","పెద్దబ్బాయి","చిన్నబ్బాయి","పెద్దమ్మాయి","చిన్నమ్మాయి"]
PROMPT = """
Create ONE original Telugu family-drama micro-episode for a recurring fictional Hyderabad joint family.
No health topics, medical advice, politics, hate, violence or abusive humiliation. Family-friendly.
Permanent cast: అత్తయ్య (mother-in-law), మామయ్య (father-in-law), పెద్ద కోడలు (elder daughter-in-law),
పెద్ద కొడుకు (elder son), చిన్న కోడలు (younger daughter-in-law), చిన్న కూతురు/చెల్లి (younger daughter/sister),
పెద్దబ్బాయి and చిన్నబ్బాయి (two boys), పెద్దమ్మాయి and చిన్నమ్మాయి (two girls).
Keep relationships stable and children age-appropriate. Do not force all ten into every episode.

RELATIONSHIP RULES (MANDATORY — Telugu kinship must be correct):
- పెద్ద కోడలు is the elder son's wife; చిన్న కోడలు is the younger son's wife. They are sisters-in-law (వదిన–మరదలు), NOT sisters.
- When speaking directly to పెద్ద కోడలు, చిన్న కోడలు must address her as "అక్క" (or "అక్కా"). She must NEVER call her "చిన్న వదినా" or "చిన్నది".
- When speaking directly to చిన్న కోడలు, పెద్ద కోడలు must address her naturally as "చిన్నా". She must NEVER call her "పెద్ద వదినా".
- Never reverse these forms of address: పెద్ద కోడలు must not call చిన్న కోడలు "అక్క"; చిన్న కోడలు must not call పెద్ద కోడలు "చిన్నా".
- పెద్ద కొడుకు is married to పెద్ద కోడలు; the younger brother (చిన్న కొడుకు, even if not a named speaking role) is married to చిన్న కోడలు.
- Keep relationships and forms of address consistent in every scene. Check each dialogue line for correct speaker-to-listener kinship before returning JSON.

Create exactly 6 scenes for a 9:16 video about 40 seconds, each scene visually possible in a 5-second clip.
Scene 1 has a strong household disagreement hook; build tension; include a plausible twist; finish with reconciliation
or a small cliffhanger. Use natural conversational Telugu dialogue only, 2-4 short lines per scene, at least 3
different speakers across episode. Rotate conflict lead; do not make అత్తయ్య villain every day. Children appear
naturally in at least one scene. Original story, no copied serial/film. No awkward subscribe ad; add brief Wonder Telugu
follow/share only if natural.
Return ONLY JSON:
{"title":"short Telugu title","hook":"short Telugu hook","scenes":[{"number":1,"visual":"concise English video prompt with action, camera, expressions, setting","dialogue":[{"speaker":"అత్తయ్య","text":"Telugu line"}]}]}
Exactly six scenes. Speakers only: అత్తయ్య, మామయ్య, పెద్ద కోడలు, పెద్ద కొడుకు, చిన్న కోడలు,
చిన్న కూతురు/చెల్లి, పెద్దబ్బాయి, చిన్నబ్బాయి, పెద్దమ్మాయి, చిన్నమ్మాయి.
No markdown fences, no extra keys.
"""

def main():
    if not API_KEY:
        raise SystemExit("Missing GEMINI_API_KEY GitHub Actions secret.")
    body={"contents":[{"parts":[{"text":PROMPT}]}],"generationConfig":{"responseMimeType":"application/json","temperature":0.9}}
    req=urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}",
        data=json.dumps(body,ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type":"application/json"},method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Gemini API failed: HTTP {exc.code}: {detail[:1500]}") from exc
    raw=result["candidates"][0]["content"]["parts"][0]["text"].strip()
    raw=re.sub(r"^```(?:json)?\s*|\s*```$","",raw,flags=re.I)
    episode=json.loads(raw)
    scenes=episode.get("scenes")
    if not isinstance(scenes,list) or len(scenes)!=6: raise ValueError("Exactly six scenes are required.")
    for i,scene in enumerate(scenes,1):
        if scene.get("number")!=i or not scene.get("visual") or not scene.get("dialogue"): raise ValueError(f"Scene {i} incomplete.")
        for line in scene["dialogue"]:
            if line.get("speaker") not in CAST or not line.get("text","").strip(): raise ValueError(f"Invalid dialogue: {line}")
    OUT_DIR.mkdir(parents=True,exist_ok=True)
    date=datetime.now(timezone.utc).strftime("%Y-%m-%d")
    path=OUT_DIR/f"episode_{date}.md"
    lines=[f"# {episode['title']}","","## Production brief","","Target duration: approximately 40 seconds. Format: vertical 9:16.","Original fictional Hyderabad joint-family drama.","","## Hook","",episode.get("hook",""),"","## Cast","",", ".join(CAST),"","## Voiceover Script",""]
    for scene in scenes:
        lines.append(f"### సన్నివేశం {scene['number']}")
        for line in scene["dialogue"]: lines.append(f"{line['speaker']}: {line['text']}")
        lines.append("")
    lines += ["## 3. Scene-by-Scene Video Prompts",""]
    for scene in scenes: lines += [f"### Scene {scene['number']}: {scene['visual']}",""]
    lines += ["## Quality gate","","Review Telugu pronunciation, character identity, natural movement, speaker accuracy and continuity before publishing.",""]
    path.write_text("\n".join(lines),encoding="utf-8")
    print(f"Created daily family episode: {path}",flush=True)

if __name__=="__main__": main()
