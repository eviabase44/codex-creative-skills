# Approved PromptCapture typing sounds

User direction, 2026-11-01: “sound is really bad. use artlist mcp to find typing cadence sfx.” After the shortlist: “use either one when calling for this skill.” This approves selecting any of the following automatically for PromptCapture. It supersedes the previous synthetic-soft/laptop/mechanical default. A later explicit request, including silence, wins.

## Choose automatically

| Recording | Artist | Length | Use |
|---|---|---|---|
| [Qwerty — Computer Keyboard, Quick Soft Typing](https://artlist.io/sfx/track/qwerty---computer-keyboard-quick-soft-typing-/109820) | Vadi Sound | 13 s | First choice for a short prompt and soft bursts |
| [Typing — Computer Keyboard, Short Sentences, Pressing Enter](https://artlist.io/sfx/track/typing---computer-keyboard-short-sentences-pressing-enter-/67753) | Adam Pietruszko | 9 s | Short phrases with an Enter accent |
| [Push the Button — Computer Keyboard, Typing, Slow then Fast](https://artlist.io/sfx/track/push-the-button---computer-keyboard-typing-slow-then-fast/36210) | Fly Sound | 47 s | A longer or changing cadence |

Pack links: [Qwerty](https://artlist.io/sfx/pack/qwerty/8824), [Typing](https://artlist.io/sfx/pack/typing/5302), [Push the Button](https://artlist.io/sfx/pack/push-the-button-/2718).

These usage suggestions are based on Artlist catalogue descriptions. Do not claim an auditory review unless one was performed. Machine-readable identifiers for the MCP calls are in `typing-sfx.json`; keep them out of user-facing replies.

## Use a recording

1. Reuse a previously downloaded licensed local copy if available. Otherwise call Artlist MCP `download_track` with `kind: "sfx"` and the selected track's identifier. The user has authorized use in this skill; no fresh choice is needed. Download only the selected recording for use, not every candidate for comparison. A successful MCP response records a licensed download and consumes the account's download allowance; avoid repeated calls when a usable link or cached file already exists.
2. Retrieve the returned licensed download file into the current project's asset folder and preserve the source title, artist and track URL. Preview URLs are for auditioning, not substitutes for a licensed download. Do not package a temporary download URL as a durable asset reference.
3. Render the picture with `audio.enabled: false`. The editor's existing Soft keys, Laptop and Mechanical presets are synthesized and were rejected; they are not Artlist recordings. The current renderer does not directly accept stock audio, so perform the audio assembly after rendering using FFmpeg or the current editing workflow.
4. Use continuous natural bursts while the prompt is being typed. Trim the recording around opening and ending holds and deliberate pauses; use short fades at edit boundaries. Reuse another source segment or a smooth loop for longer typing. Preserve the source rhythm rather than retriggering the same tiny click for every character. Keep the actual prompt and requested video duration; do not accelerate or cut text merely to match the source clip. Choose a comfortable level and avoid clipping.
5. Mix and encode AAC into a new final MP4; preserve the silent picture and the editable take. Record the chosen track and edit timing alongside the take so another agent can reproduce the result. Verify duration, quiet holds and the final audio/video sync. A browser preview is not evidence that the final MP4 contains the recording.

## Download failures

If the licensed asset cannot be retrieved, report that stock sound has not been attached and preserve the editable take/picture. Do not silently substitute the rejected synthesized clicks or claim a stock-backed preview. Try another approved recording only when it is a useful alternative; stop repeated download requests when the same access failure affects the source service.

On 2026-11-01, Artlist MCP returned unwatermarked licensed AAC links for Quick Soft Typing and Short Sentences, but fetching both links returned HTTP 403. No usable recording was installed, and the existing demo was not replaced. This is a historical result, not proof that a later call will fail; check the current retrieval result.
