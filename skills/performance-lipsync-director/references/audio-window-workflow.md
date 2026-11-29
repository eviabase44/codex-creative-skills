# Audio-window workflow

## Time domains

Keep three clocks distinct: the master recording, the assembled timeline, and the source clip. Use exclusive end points. For a simple edit starting at master offset `M`, timeline frame `F` at rational rate `R` maps to `M + F/R` seconds in the master. A source head trim changes where picture comes from, not where the song starts on the timeline.

If a shot occupies timeline seconds 54–64 and the edit uses the master from its beginning, its sync window is master seconds 54–64 even when the raw generated picture is selected from source seconds 4–14. These are the archive's documented shot-05 ranges, not reusable defaults.

## Sequence

1. Probe the actual master, selected picture, and any reference audio. Record exact versions and rates. Captions may help identify a phrase; phrase groups do not establish phoneme timing.
2. Set the picture's usable in/out after reviewing the action. Avoid retiming singing after synchronization. If retiming is an explicit creative requirement, prepare the final timing first and validate the chosen service's workflow.
3. Cut the matching master audio window using a decoded audio workflow. Avoid packet-boundary stream copies when exact boundaries matter. Prefer the service's supported lossless input format and sample rate; account for resampling and encoder delay.
4. If the service needs lead/trailing context, make a padded window and matching picture handles. Record the padded master in/out and intended interior interval; do not accidentally place the padded output at the original unpadded timeline position.
5. Submit the selected picture and window using verified controls. Split internal cuts or identify the intended face if required. Keep the source and the returned version separate.
6. Probe the returned output. Correct a technical conform without silently changing expressive timing. If frames were added/dropped, duration changed, or the model altered the face, resolve that before replacement.
7. Insert the correct returned version at its original timeline range. When the song is the soundtrack, retain one continuous full master and mute redundant per-clip song audio to avoid doubling or seams.
8. Review normal-speed playback with sound, checking beginning, middle, and end of each passage and the cuts around it. A constant offset and cumulative drift need different corrections. Review salient mouth closures as well as openings; do not infer sync solely from generic jaw motion.

## Window register

| Shot ID | Master/version | Timeline in/out | Picture source in/out/rate | Master audio in/out | Padding | Sync output | Review evidence/status |
|---|---|---|---|---|---|---|---|

State whether endpoints are seconds or frames. If timing remains provisional or no audio playback was available, retain that status. A processed output is not a reviewed output.
