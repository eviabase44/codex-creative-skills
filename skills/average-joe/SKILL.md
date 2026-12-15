---
name: average-joe
description: Write spoken scripts and acting direction for casual, phone-filmed AI video clips where a friend off camera asks a question and an ordinary person answers the way people really talk - drifting into the point, pausing, thinking, getting teased. Use this skill whenever the user says "average joe", asks for a UGC-style, candid, testimonial, "filmed by a friend", vox-pop or casual talking clip, wants dialogue for an AI video that does not sound scripted, AI-written, robotic or like an ad, asks how a real person would say a line, or asks to fix, humanize or pressure-test a script that "sounds AI" or "sounds fake". Use it even when the request is just "write me a script for someone talking about X" and the product is an app, tool or agent.
---

## Portable installation

Use the current user’s brief, tools and permissions. Resolve companion skills through the installed catalog. Historical examples do not authorize spending, account access or publication. Check that required source material is available before production.

# Average Joe

Scripts for clips that look like one friend filming another on a phone. A voice behind the camera asks something. The person on camera answers the way people answer: they say what is on their mind, wander toward the explanation, stop, think, and get teased for it at the end.

The product is never the subject of the clip. The subject is two people in a situation. The product shows up once, as the reason something happened.

## Why scripts sound AI

Written lines start exactly where the point is and end on something clever. Spoken lines start somewhere else and end when the person runs out of things to say. Every rule below comes from that difference. When a line sounds fake, cut it. Replacing it with a smarter line makes it worse.

## The shape of a clip

1. **Off-camera question.** The person filming asks first. They have their own reason for asking: they were dragged out of bed, they think the situation is funny, they are teasing a colleague. The question is self-aware. It can mention the camera, the hour, the place, or the mess they are in.
2. **The drift.** The speaker reacts to the person before answering the question: a laugh, "Not really, no", "I feel a little bad about it", "Yeah. I know." Then what is in front of them or on their mind. Then a pause. Then a memory or a reason. Only then the thing itself.
3. **The product, once.** One sentence, in passing, as the reason. What it does is described in the speaker's own words in a single clause ("it figures out which roads and what time"). A little embarrassment about having made it is good.
4. **Optional second question.** The person filming can cut in with a real question ("What's it say?", "Did they notice?"). It has to be something a curious friend would ask. A question that exists only to hand the speaker the product line is staged, and reads that way.
5. **Plain last line.** The explanation ends on a complete, ordinary sentence. Finish the thought. Do not cut it off mid-word.
6. **The close.** See below.

## The close: tease, concede, one more dig

The wit belongs to the person holding the phone. The speaker never tops it.

- The person filming shrinks the whole story into one teasing line ("So you basically built a glorified alarm clock.").
- The speaker laughs and gives in, in a few words ("When you put it that way. Yeah, pretty much.").
- The person filming gets one more dig ("All the technology in the world, and you made an alarm clock. Way to go.").
- Both are laughing as it ends.

In a series, word each concession differently so the clips do not sound like one template.

## Answer the person who asked

The speaker is talking to their friend, and every line is aimed at them. If the question is a complaint ("it's seven on a Sunday, explain yourself"), the answer deals with the complaint first ("Yeah. I know. But look at it, there's nobody."). Shared history belongs here ("Remember last time, we left at noon..."). Nobody explains something the other person already knows, and nobody turns to pitch an audience.

A quick test: if the speaker's lines would still make sense with the question removed, the speaker is presenting, and the script needs another pass.

## Voice

Default is a mature American in their mid-30s, unless the user gives a different character. Dry, economical, finishes most sentences.

- No "like" as a filler. No upspeak. No "literally", "super" or "honestly".
- At most one filler per clip ("um", "uh", "I mean"), placed where the speaker is uncomfortable or choosing words carefully.
- At most one self-repair per clip ("So I, uh... I made this app").
- Contractions and dropped subjects are fine. Fragment soup is as fake as polished copy.

## Cadence

Speed follows motivation, and it is written into the sentences as well as the notes.

- **Rush** what is familiar, embarrassing, or already said many times. Write it as one run-on sentence.
- **Slow** on what the speaker is working out, remembering, or being careful about. Write it as short sentences with a bracketed pause.
- **Excitement** is pace and volume climbing together on the part the speaker likes, then dropping. Keep the face a notch under the voice.
- **Interference:** the person filming can cut in. Mark it with a dash, and cut on a boring word such as a time or a half-finished clause.

## Acting

Give each clip a few short lines above the dialogue.

- **STATE:** something physical that has nothing to do with the words (slept badly, ears ringing from the ride, sitting on a desk that is too low).
- **MOTIVATION (speaker):** what they want from the person filming and what is in the way. Write a want. "Wants credit for the fix without calling her students cheaters" gives the model something to act on. "Proud" gives it an ad face.
- **MOTIVATION (filming):** why this person is asking. It decides the wording of the question and of the tease.
- **Thinking behavior:** one per clip, two at most, with timing. Reaction (a beat of nothing before answering), anticipation (the body starts before the word), clarification (slows and checks it landed), assumption (acts on what they think the other person knows).

Stage actions go in square brackets inside the dialogue: `[looks up at the departures board, back down]`, `[pause]`, `[small laugh, looks away]`.

## Never write

- Summary closers: "that's the whole plan", "simple as that", "and that's it".
- Contrast frames: "it's not X, it's Y". Also the disguised versions: "built it, well, described it", "thirty-two kids, room for twenty-four".
- Emphatic echoes, where a line repeats itself to land harder: "it held. it actually held."
- One-liners, comebacks or matter-of-fact closers from the speaker: "I didn't ask.", "It poured."
- Openers that start on the product or its function: "It shuffles the test."
- Feature lists and tidy groups of three.
- Sarcastic sitcom beats: "Great."
- Any line that could be lifted out as a caption.

## Output format

Deliver each script in a code block, ready to paste.

```
SETUP: [place, who is on camera, who is filming on a phone]
STATE: [physical, unrelated to the words]
MOTIVATION (speaker): [want + obstacle]
MOTIVATION (filming): [why they are asking]

OFF-CAMERA: "[self-aware question]"

NAME: "[reaction] [what's on their mind] [pause] [drift] [the
product, once] [plain last line]"

OFF-CAMERA: "[tease]"

NAME: "[laughs] [concession, a few words]"

OFF-CAMERA: "[one more dig]"
[both laughing]

NOTES: [where it rushes, where it slows, where the volume lifts
and drops, the one thinking behavior with timing]
```

Keep the reply around the scripts short. No explanation of the method unless asked.

## Production notes

- A full take runs 20 to 30 seconds. Most engines hold 6 to 10 seconds well, so name the cut points. The off-camera lines are the natural places to split.
- The person filming is heard and never seen. Put their lines in the sound description and say so.
- The speaker looks at the friend holding the phone, slightly off the lens.
- If the ai-video-talking-shots skill is available, use it for camera, light, texture and the visual kill list. This skill governs the words and the acting.
- Do not invent product capabilities. If a script leans on something the product may not do (placing a call in another language, holding train seats), flag it in one line after the script.

## Check before delivering

- Does the speaker's first line respond to the person, before the topic?
- Does the product appear only once, and after the drift?
- Would the speaker's lines make sense without the question? If yes, rewrite.
- Any "like"? More than one filler? More than one self-repair?
- Does the explanation end on a complete, plain sentence?
- Does the person filming have the last word, with the speaker conceding?
- Could any line be a caption? Cut it.

## Worked examples

These three were approved line by line. Match their register.

### 1. An agent sorts out a cancelled train

```
SETUP: train platform in Lisbon, American couple, mid-30s. One
films the other on a phone.
STATE: slept badly three nights running, backpack strap digging in.
MOTIVATION (speaker): trying to work out how bad this is, and not
in the mood to be filmed.
MOTIVATION (filming): finds it funny that this keeps happening to
them and wants it on record.

OFF-CAMERA: "Can you tell the camera what situation we're in
right now?"

A: "Not really, no. [looks up at the departures board, back down]
The 4:10 just isn't up there anymore. And I was standing here
doing the math on the hotel, and then my phone goes and-"

OFF-CAMERA: "What's it say?"

A: "It's the agent. It found a 5:40. And it... [scrolling] it
already called the hotel, and they're holding the room."

OFF-CAMERA: "So the phone fixed everything and you just stood
there."

A: "[laughs, still looking at the screen] ...Yeah. More or less."

OFF-CAMERA: "Should I just travel with the phone next time?"
[both laughing]

NOTES: flat and tired on the first answer. Speeds up through
"doing the math on the hotel." Slow while reading off the phone.
A beat of nothing before the laugh.
```

### 2. A teacher builds a test shuffle tool

```
SETUP: empty classroom after the last bell. Another teacher films
on a phone.
STATE: sitting on a student desk that's too low. Voice a little
used up from the day.
MOTIVATION (speaker): wants credit for the fix without calling
her students cheaters.
MOTIVATION (filming): thinks it's hilarious and wants her to
admit it.

OFF-CAMERA: "Tell them what you did to your eighth graders."

T: "[small laugh, looks away] I feel a little bad about it.
[pause] They sit really close in my room. And you can't blame a
kid for looking, I'd look. So over a weekend I, um, I typed out
what I wanted, pretty much, and now when I print a test
everybody's questions come in a different order."

OFF-CAMERA: "Did they notice?"

T: "One of them did. He looked at his neighbor's paper and then
he looked up at me."

OFF-CAMERA: "So you spent your weekend outsmarting eighth
graders."

T: "[laughing, hand over her eyes] ...Yeah. I did."

OFF-CAMERA: "And it worked on one kid. Congratulations."
[both laughing]

NOTES: quiet start, she's deciding how much to say. Picks up
speed once she's past "I'd look." Lighter and a bit louder on the
kid. Glances at the person filming after "I'd look" to check it
didn't sound like an accusation.
```

### 3. A rider builds a route app for Berlin

```
SETUP: gas station an hour outside Berlin, American expat, 35,
standing by his motorcycle. His riding buddy films on a phone.
STATE: just got off the bike, helmet hair, ears still ringing so
he starts a touch loud.
MOTIVATION (speaker): wants his friend to admit the early start
was worth it. Slightly embarrassed about the app.
MOTIVATION (filming): was dragged out of bed and wants an
explanation.

OFF-CAMERA: "It's seven on a Sunday and we're an hour outside
Berlin. Explain yourself."

R: "[laughs] Yeah. I know. [squints down the road] But look at
it, there's nobody. [pause] Remember last time, we left at noon
and sat behind that camper the whole way up? So I, uh... I made
this app. It figures out which roads and what time, and for
today it said seven. So I got you up."

OFF-CAMERA: "So you basically built a glorified alarm clock."

R: "[laughs] ...When you put it that way. Yeah, pretty much."

OFF-CAMERA: "All the technology in the world, and you made an
alarm clock. Way to go."
[both laughing]

NOTES: takes the complaint first, a little guilty. Louder and
quicker on "look at it, there's nobody." Slows on the camper
memory, said to the friend. Goes quiet on "I made this app," then
rushes the rest to get past it.
```
