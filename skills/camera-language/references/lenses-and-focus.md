# Lenses and Focus

The lens decides how the world sits around the subject. It is the most under-specified element in amateur prompts and one of the most consistent visual tells when it drifts between shots. Choose a lens family for the whole sequence, then choose a lens from the family for each shot.

Focal lengths below assume full-frame (35mm still) equivalents, which is what renderers and most references mean by "35mm", "50mm", "85mm".

## Focal length psychology

### Ultra wide (12 to 20mm)
Everything is far and the edges stretch. Immense space, distortion near the lens, faces become caricature if close. Architecture, dreams, disorientation, fisheye jokes. Rarely for people unless the point is that they are warped.

### Wide (21 to 35mm)
Space is present and legible; there is air around the subject. Environment matters. The viewer is inside the room. On a face at CU distance, features widen and the nose comes forward: immediacy, discomfort, or comedy. 35mm is the "documentary normal": close to how a room feels when you stand in it. Wes Anderson, Spielberg, and most handheld realism live here.
Use for: establishing, wides, tracking through spaces, any shot where the environment is a character, close-ups that should feel intrusive.

### Normal (40 to 58mm)
Roughly human perspective. Neutral, honest, unremarkable in the best way. 50mm is the safest single lens for a whole scene if you must pick one.
Use for: medium shots, conversations, most workhorse coverage.

### Short telephoto / portrait (70 to 100mm)
Space compresses; backgrounds come forward and go soft. Faces are flattered, proportions natural, the viewer observes from a respectful distance. 85mm is the classic close-up lens: intimate but not invasive.
Use for: CUs and MCUs where the beat is emotional and the character should look their best or be watched with tenderness; inserts.

### Telephoto (100 to 300mm)
Extreme compression. Backgrounds become flat washes; distant subjects feel spied on; walking toward camera seems to make no progress. Surveillance, longing, heat haze, sports, a lone figure in a crowd.
Use for: watching from far away, isolating one person in many, a character trapped in a frame that won't let them arrive.

## Choosing a lens family

Pick two or three lenses that share a character and stay inside them for the sequence. Common families:

| Family | Feel | Good for |
|---|---|---|
| 24 / 35 / 50 | immersive, documentary, present | realism, handheld, walk-and-talk, small spaces |
| 35 / 50 / 85 | classical narrative | most dramatic scenes; the default when unsure |
| 50 / 85 / 135 | observational, romantic, compressed | longing, memory, portraiture, watching from afar |
| 18 / 24 / 35 | expansive, architectural | establishing-heavy, landscape, sci-fi scale |
| single 40mm or 50mm | disciplined, honest | when the sequence should feel like one unbroken gaze |

Anamorphic lenses (2x squeeze) add oval bokeh, horizontal flares, and a wider aspect ratio. Say "anamorphic" only if you want those artefacts everywhere; it is a sequence decision.

**Rule.** Never shoot the same face in the same scene on lenses from different ends of the range. A CU on 28mm and a CU on 100mm are two different people to the audience.

## Depth of field

How much of the depth axis is in focus. Controlled by aperture (f-stop or T-stop), focal length, and distance.

- **Shallow** (f/1.4 to f/2.8 on a long lens, close): only the subject is sharp; background melts. Isolates, romanticizes, directs attention absolutely. Overused in AI video, where every shot has a smeared background; when the environment matters, open up the depth.
- **Medium** (f/4 to f/5.6): subject sharp, background legible but soft. The workable default for dialogue.
- **Deep** (f/8 to f/16, or a wide lens): everything sharp. Formal, observational, allows staging in depth (someone in the far doorway is as readable as the face in front). Kubrick, Welles, Kurosawa.

State it as an aperture and a target: "T2.8, focus on the near eye, background soft." Renderers respond to "near eye sharp, background soft" more reliably than to the number alone; give both.

## Focus techniques

- **Rack focus**: focus shifts between planes during the shot. Name the from, the to, and the trigger ("rack from the phone screen to her face as she looks up").
- **Follow focus**: focus stays with a moving subject. Say "focus tracks her throughout".
- **Split diopter**: two planes sharp with a soft seam between. Stylized; De Palma. Say it explicitly.
- **Soft focus / diffusion**: overall glow. Memory, dream, glamour. A sequence choice.
- **Deep focus staging**: action in foreground and background both sharp and both meaningful.

## Lens continuity

- **Same face, same lens** within a scene. Mark the lens per character in the Continuity Bible if two characters get different treatment on purpose (he on 35mm feeling exposed, she on 85mm feeling composed).
- **OTS pairs** use identical lenses and distances.
- **Bokeh character** (round vs oval, smooth vs busy) is a lens fingerprint; say "clean round bokeh" or "anamorphic oval bokeh" once in the bible and repeat it in each shot.
- **Distortion** on wides shows in straight lines. If shot 1 has bowed door frames and shot 2 has straight ones, the lens changed. Keep wides on the same wide.
- **Depth of field should be consistent for the same size.** All MCUs in the scene at the same aperture; all wides at the same aperture.

## Writing the CAMERA line

Template: `[focal length] at [aperture], [camera height], [move with start and end]. Focus on [target]; [rack if any]. [bokeh character]. Camera does not cut.`

Example: `85mm at T2, eye level, slow push-in from MCU to CU over the shot. Focus on the near eye, background window soft with round bokeh. Camera does not cut.`
