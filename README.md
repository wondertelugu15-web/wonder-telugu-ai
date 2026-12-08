# Wonder Telugu — Daily Telugu Family Episodes

This repository now targets original, fictional Telugu joint-family drama episodes only.
The daily series includes అత్తయ్య, మామయ్య, పెద్ద కోడలు, పెద్ద కొడుకు, చిన్న కోడలు,
చిన్న కూతురు/చెల్లి, two boys and two girls. Health reels have been removed from the
scheduled workflow.

## Daily workflow

GitHub Actions runs daily at 8:30 PM IST and can also be started manually from
**Actions → Wonder Telugu Daily Family Episode → Run workflow**.

1. Gemini creates a fresh Telugu family-conflict story with six scenes.
2. Giggy generates dialogue audio using the configured character voice IDs.
3. If paid video generation has been explicitly enabled, Agnes generates six 5-second
   photorealistic scenes and FFmpeg assembles the vertical episode.
4. The workflow uploads the script/audio/video as a review artifact. It does not publish
   automatically to YouTube, Instagram or Facebook.

## Required GitHub Actions secrets

- `GEMINI_API_KEY` — story generation.
- `GIGGY_API_KEY` — Telugu dialogue audio.
- `AGNES_API_KEY` — only needed for paid video generation.

## Paid video safety lock

Photorealistic scene generation is disabled by default. It sends paid requests only when
the repository Actions variable `ALLOW_PAID_VIDEO_GENERATION` is explicitly set to
`true`. Check provider pricing and approve the spend before enabling it. The code does
not buy credits or bypass provider limits.

## Important limitations

- Daily story/audio generation requires valid API keys and available provider quota.
- Realistic video generation is not free or enabled by default; no daily MP4 is promised
  until the paid provider is configured and a complete pilot is tested.
- Character voice IDs for child roles currently reuse catalogue voice IDs; distinct child
  voice quality is not yet verified.
- The output is a review artifact. No social account is automatically posted to.
- Never commit API keys, passwords, refresh tokens or OTPs to this public repository.
