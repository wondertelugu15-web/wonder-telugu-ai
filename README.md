# Wonder Telugu — Telugu Joint-Family Drama

## Approved on-screen family cast

- Sujatha (సుజాత) — mother-in-law (అత్తయ్య) to Priya and Anusha.
- Raju (రాజు) — father-in-law (మామయ్య) to Priya and Anusha.
- Priya (ప్రియ) — Ramesh's wife; elder daughter-in-law (పెద్ద కోడలు).
- Anusha (అనుష) — Suresh's wife; younger daughter-in-law (చిన్న కోడలు).
- Ramesh (రమేష్) — Priya's husband; elder son.
- Suresh (సురేష్) — Anusha's husband; younger son.
- Roja (రోజా) — Ramesh and Suresh's sister.

In dialogue, Priya and Anusha address Sujatha as **అత్తయ్య** and Raju as **మామయ్య**. Preserve the seven user-approved Flow character portraits, appearances, clothing and voice assignments. Do not invent or reverse family relationships.

The user-approved Episode 01 script is stored at `approved/episode-01-atha-manasulo-anumanam.md`. It is a script asset only; it has not been rendered into a video or published.

Wonder Telugu's current content focus is original, fictional Telugu family-drama episodes. The active daily pipeline creates a fresh story and character dialogue audio. Health reels are not part of the active content workflow.

## Permanent fictional family

- అత్తయ్య and మామయ్య
- పెద్ద కోడలు and పెద్ద కొడుకు
- చిన్న కోడలు and చిన్న కూతురు/చెల్లి
- పిల్లలు: పెద్దబ్బాయి, చిన్నబ్బాయి, పెద్దమ్మాయి, చిన్నమ్మాయి

The story generator uses these roles consistently, rotates the source of household disagreements, and keeps children in age-appropriate scenes. Episodes are family-friendly and avoid health topics, politics, hate, violence and abusive humiliation.

## Daily automation

The GitHub Actions workflow is scheduled for **8:30 PM India time** and supports manual runs from **Actions → Wonder Telugu Daily Family Episode → Run workflow**. It also runs when the core episode pipeline files are updated on the main branch.

1. Gemini creates a new six-scene Telugu family story.
2. Giggy generates character dialogue audio.
3. The workflow uploads the script and audio as a downloadable GitHub Actions artifact.
4. Photorealistic video generation is optional and remains disabled unless the repository variable `ALLOW_PAID_VIDEO_GENERATION` is explicitly set to `true`.

## Required Actions secrets

- `GEMINI_API_KEY` — story generation.
- `GIGGY_API_KEY` — dialogue audio generation.
- `AGNES_API_KEY` — only needed if paid video generation is explicitly enabled.

The workflow checks that the Gemini and Giggy secrets are present without printing their values. GitHub does not expose secret values through repository files or the Actions log.

## Cost and publishing safeguards

- Agnes video generation is OFF by default. Check provider pricing and approve the spend before enabling it.
- No paid video request is sent while `ALLOW_PAID_VIDEO_GENERATION` is absent or not `true`.
- The workflow does not publish to YouTube, Instagram or Facebook.
- The artifact is a review deliverable, not a verified finished talking-character episode. Speaker-specific Telugu lip-sync and consistent photorealistic character identity are not yet verified.
- Do not commit API keys, passwords, refresh tokens or OTPs to this public repository.

## Troubleshooting

Open the [Actions page](https://github.com/wondertelugu15-web/wonder-telugu-ai/actions), select **Wonder Telugu Daily Family Episode**, and open the newest run. A red run should be inspected at the first failed step. If the **Run workflow** button is missing, the signed-in GitHub account needs write access to the repository; changing YAML cannot grant that account permission.
