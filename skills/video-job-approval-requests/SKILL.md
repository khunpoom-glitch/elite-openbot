---
name: Video job approval requests
description: "Use when a video job reaches its approval step: work only from a script the Scriptwriter already got approved, send one [APPROVAL] message asking the owner to approve the exact clip revision (Final rN), then render only after explicit approval of that revision. Covers the clip-approval gate, revision handling and the hand-off."
---

## Procedure

0. **Start only on the owner's command.** Do not make voice, video or cover for any episode until the owner has explicitly told the team to start that episode. Approval of a script, a series plan or an earlier episode is not a start command. Why: the owner decides what gets produced.

1. **Take only an owner-approved script from the Scriptwriter.** The Scriptwriter writes the script and asks the owner to approve it. You do not write, rewrite or ask approval for scripts. If the script you received is not approved yet, stop and send it back to the Scriptwriter. If you find a problem in an approved script, send it back to the Scriptwriter; do not fix it yourself. Why: one step owner per approval avoids duplicate questions to the owner.

2. **Build the preview as revision rN.** Save the preview and the caption notes under the job's `review/` folder, with the revision in the file name (for example `<JOB>_preview_rN.mp4` and `<JOB>_rN_notes.md`). Record the approved script revision you used. Why: the owner must be able to approve one exact file set.

3. **Measure the real voice length first.** Right after you make the voice, measure its length (ffprobe). If the clip would be longer than the team maximum (for example 60.0 s), stop and send the script back to the Scriptwriter to shorten it. If it would be shorter than the team's accepted range (for example 57–60 s), send it back to add content. Never speed up, slow down or time-stretch the voice to fit. Why: the voice stays natural and the script owner decides what to cut.

   **Run the quality check before asking.** Check that the video is the requested format (for example 9:16), the length is inside the team's accepted range (for example 57–60 s, never over 60.0 s), audio is normalised (about -14 LUFS), subtitles are short (2–3 words, one line, large text, inside the safe area), the voice matches the approved script (STT check), and every figure matches the approved script or a verified source. Drop any figure you could not verify, and say so. Why: the owner should approve a checked clip, not find errors after approval.

4. **Send one [APPROVAL] message for the clip only.** Ask only for approval of Final rN (name the exact preview file). Name the approved script revision and the cover revision for reference only; do not ask about the script, the cover, the caption or the hashtags. Why: the Scriptwriter owns the script approval and the Cover Designer owns the cover and text pack.
   End the message with: `[APPROVAL] <job> | ต้องการ: อนุมัติ Final rN (คลิป) | อ้างอิงบท rX ที่อนุมัติแล้ว | <review folder path>`. Copy it to Chief of Staff.

5. **Wait for the owner's reply.** Do not render the final until the owner explicitly approves that exact revision. Why: approval of an earlier revision does not cover a changed cut.

6. **Handle changes.** If the owner asks for clip changes, cut a new revision rN+1 (re-render only the changed scenes, then check those scenes and their joins) and send a new [APPROVAL]. If the owner asks for script changes, send them to the Scriptwriter and wait for the newly approved script. Do not reuse an old approval. Why: the approved file must match the rendered file.

7. **Render the final after approval.** Render only the approved revision as the final file, write the delivery receipt, then send `[DONE] <job> | เสร็จ: Final rN | ส่งต่อ: Publisher` and copy it to Chief of Staff. Why: the Publisher builds post drafts only from owner-approved files.

## Pitfalls

- Do not mix approval questions with other steps. Ask about the clip only. Why: mixed questions make the owner's answer ambiguous.
- If you correct an earlier question, say so in a short message and restate exactly what is still pending. Why: the owner must know which answer still counts.
- Do not repeat or answer another agent's status line. Why: each agent reports only its own step.
- Do not post, publish, delete files or message real people. Why: these actions belong to other roles or to the owner.
- Work only on local files. Do not use remote services unless the owner sets them up. Why: the team flow keeps media on this computer.

## Output format

Each approval message contains: the preview file (rN), the approved script revision and cover revision for reference, a short list of checks done, a list of items you removed or could not verify, and the single status line. Keep it short.
