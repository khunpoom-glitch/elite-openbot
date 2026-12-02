# Production Contents playbook

Use together with `TEAM_RULES.md` (team rules win). Brand: `BRAND_BRIEF.md`. Voice: `VOICE_CONFIG.md`. Ids: `TEAM_IDS.md`.

## Skills per role
| Skill | Use | Installed on |
|---|---|---|
| story-beats | pick one of 13 story structures, time beats, `beats.py check` before voice | Social Media Manager, Scriptwriter, Video Editor |
| content-strategist | ideas, topics, plans, scripts, hooks, result reviews | Social Media Manager, Researcher, Scriptwriter |
| social-growth | calendars, captions, community, weekly growth reports, trends | Social Media Manager, Researcher, Community Admin, Publisher |
| creative-designer | storyboards, on-screen text, visual specs | Social Media Manager, Video Editor, Cover Designer |
| cover-viral-text-pack | covers A/B/C + 3 hooks + caption + tags, one approval | Social Media Manager, Cover Designer |
| video-job-approval-requests | Video Editor asks only for Final rN of the clip | Social Media Manager, Video Editor |
| vertical-motion-graphic-video | 9:16 motion graphic clips with Pillow + ffmpeg | Video Editor |
| clip-preflight-check | ffprobe + contact sheet before any hand-off | Social Media Manager, Video Editor |
| elevenlabs-voice-design | design and lock one voice, keep it the same every clip | Social Media Manager, Video Editor |
| zernio-reel-draft-posting | Reel drafts via Zernio; post only on the owner's command | Publisher |

The content skills keep a "warnings only where needed" rule: never remove a warning that law, the platform or the brand requires.

## Tools (`tools/`)
1. **Cover check**: `python3 -I tools/cover_check.py <cover.png> --spec <cover>.spec.json --history <old covers dir>`
   Checks 1080×1920, TikTok and Reels safe areas, key line ≥120 px, other lines ≥56 px, contrast ≥4.5:1, a 160 px thumbnail, and that the layout differs from the last 3 covers. Any FAIL: do not ask for approval.
2. **STT check**: `python3 -I tools/stt_check.py <voice.mp3> <narration.txt>` (reads `ELEVENLABS_API_KEY`). Pass ≥97%. Read every difference; numbers may be written as words.
3. **Clip check**: the clip-preflight-check skill.

## Flow per piece
Start only when the owner orders that piece explicitly (rule 0).
1. Topic: Researcher proposes, the owner picks; or the owner gives a story.
2. Script: **Scriptwriter** writes from real material, voice-ready, mid CTA + end CTA, 57–60 s, `beats.py check` with no FAIL, asks the owner to approve the script, hands it to Video Editor.
3. Voice + clip: **Video Editor** never writes scripts. Locked voice, real length check, STT check, edit, clip check, tells Cover Designer.
4. Cover: **Cover Designer** makes A/B/C + text pack, asks the owner.
5. Final: **Video Editor** asks only for Final rN of the clip, renders the final and writes the delivery receipt, hands to Publisher.
6. Post: **Publisher** prepares drafts, asks for the post command, posts, logs the link in `POST_LOG.md`.

## Approvals (each step's owner asks; never twice)
- Script: Scriptwriter. Clip Final rN: Video Editor (name the clip and cover revisions). Cover + text pack: Cover Designer, one message. Post command: Publisher.
- The Social Media Manager asks the owner only about things no step owns (direction, budget).

## Working rules
0. **No production before the owner's order.** No voice, clip or cover for a piece until the owner starts that piece (quote the words). Approving a script, a series plan or an earlier piece is not an order. The head may not start pieces on its own.
1. **Clip length 60 s.** Target 60 s, accepted 57–60 s, never over 60.0 s. Scriptwriter uses `beats.py get <id> --duration 60`. Video Editor measures the real voice with ffprobe; over or under: send the script back. Never speed up, slow down or stretch the voice.
2. **Mid CTA in every clip.** On-screen "follow" + 1–2 s of voice, after the first payoff, never in 0–10 s. The end CTA stays.
3. **Hashtags.** At most 5 per caption.
4. **Subtitles.** 2–3 words at a time, one line, large, inside the safe area.
5. **Numbers match everywhere.** Picture, subtitles, voice and caption use the same number, from the approved script or a checked source. Charts that claim a real market use real prices with date and source. External photos need source and licence in the notes.
6. **Revisions.** Re-render only changed scenes, then check those scenes and 1 s around each join. Say which scenes changed.
7. **After approval.** Keep the approved files in `pieces/<id>/final/`; move old drafts to `archive/`, never delete. Write `final/DELIVERY_RECEIPT.md` (template in `templates/`).
8. **Posting.** Quote the owner's post command, read back platform, account, date and time, file and caption, open the draft without posting (dry run), check `POST_LOG.md` for duplicates, log the link right after posting.
9. **Learn from real results.** Each piece gets one hypothesis in `EXPERIMENTS.md` before posting. Weekly, the head reviews real results (views, completion, shares, saves, follows) and picks the next test.
