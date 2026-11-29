# UGC execution record

Current default:one story,three openings,one30s source reel,three locally finished ads. User-specified scope/caps override defaults. Save one `run.json` per isolated run and update it as actions occur.

## Required information

- `brief`: concept,audience,app,language,source duration,final count and user scope.
- `authorization`: direct user instruction/reference,provider cap,currency/credits,max submissions,retry criteria,app-build/upload/capture scope. Distinguish unspent allocation from consumed submissions.
- `writing`: Writer/genre/canon paths,script version,claim review,three exact hooks and fixed body. No invented personal authorship.
- `skills_applied`: actual paths and resulting guidance,not an unsubstantiated applied boolean.
- `references`: internally inspected Bible/location descriptions separately from attached app screenshot(s),with source/hash/slot. No performer/location photo attachments.
- `app`: project URL,verified before/action/result,recording paths,exact prompt,PromptCapture demonstration provenance and any missing recording.
- `generation`: live route/model/settings,quote,dialogue,direction,submission time/job or tab ID,status,raw download/hash. Record exposed/unexposed voice settings.
- `edit`: actual frame ranges,main product at6.000s,alternate opening lengths and prompt starts,native tap→real response,CTA start/logo cut/final word/export end.
- `sound`: track/version/artist/source/SFX,cues,gains,actual audition/mix review status.
- `captions`: actual speech/timings,Geist,glyph-centered box geometry,safe margins.
- `production_checks`: U01–U19 plus caption/logo checks,each pass/fail/unverified with actual evidence/ranges and review limits.
- `outputs`: H01/H02/H03 files,hashes,duration,frame count,QA,review page and ZIP.
- `acceptance`: delivered_for_review/changes_requested/approved with exact reviewed hashes and human feedback. Saving the engine does not fabricate approval of an unseen result.
- `timing`: launch,stage intervals,provider wait,first main ready,all exports/QA ready,blocker/wait intervals.

## States and retries

`preparing → app_verified → inputs_ready → submitted → source_ready → finishing → qa → delivered_for_review`

Use `needs_input`/`blocked_tool` only for the actual dependency; continue independent authorized work. Do not impose a main-video approval stop before making two local alternates under the requested production unit. For hands-off runs, choose ordinary creative revisions yourself. Retry a paid render only when that run's applicable approval permits it and an actual failure cannot be fixed locally. Preserve original outputs and targeted retry reason. On unknown submission outcome, check job/history before retrying.

Complete production means all requested playable exports and checks, not submitted-job count. Report output shortcomings plainly. Do not label a fictional prototype a live app or invent a review that tools cannot support.

## Timing and multi-story batches

Use UTC timestamps and elapsed monotonic/wall time where available. `scripts/timing.py` writes append-only events to the run's timing file and summarizes stage durations. Start at actual thread launch/first production action; keep engine setup and approval waiting separate in the parent batch record.

Suggested events: `run_started`, `app_started`, `app_ready`, `script_ready`, `inputs_ready`, `submitted`, `source_ready`, `finishing_started`, `first_main_ready`, `qa_complete`, `run_completed`. Add `retry_submitted`/`retry_ready` and explicit blocked/wait intervals when needed. Use source_ready time as an observed completion timestamp if no provider exact finish timestamp exists.

Report:

- Per-story end-to-end latency: launch→three finished exports+QA.
- Mean/median of completed story latencies; show sample count and any incomplete/failed stories.
- Time to first finished main and provider submission→observed source-ready time.
- Batch wall time: earliest launch→latest completed delivery.
- Batch output throughput: completed exports/batch wall time. Do not mistake batch wall time divided by9 for an individual ad's actual latency, or count three variants as three independent concept productions.
- Whether retries/app builds/capture waits are included; a benchmark of three stories is a measured sample, not a guarantee.

For explicitly requested separate chats, assign each a distinct directory and provider tabs plus a per-story cap. Keep the installed skill,shared library and other runs read-only. Save `result.json`/`timing.json` for parent aggregation; no inter-chat message requirement. The parent must not count an entire shared-account balance movement as a particular job's cost.
