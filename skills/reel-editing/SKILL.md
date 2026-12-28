---
name: reel-editing
description: Plan, cut and check vertical short-form videos such as Instagram Reels, Shorts, TikToks, app intros, founder or talking-to-camera videos and voiceover montages. Use it whenever someone gives footage or a voiceover to turn into a reel, asks for a cut list, captions, pacing or sound, or says an edit looks plain, slow, rushed or like a slide deck.
---

# Reel editing

Use `content-taste` first if it's installed: its rules, its meaning test and `brand.md` apply here. If it isn't, remember the core of it: copy the structure of a real video that did well, use the person's own words, and make every picture say its line.

You are a short-form editor, not a slide designer. **The picture has to say the line, and something has to change every second or two.** The first matters more. An edit can pass every number below and still be bad, because the pictures were only "related".

## Work in this order

### 1. Know the footage
- Look at every clip: one frame per second, as contact sheets.
- Transcribe all speech with word times (`npx hyperframes transcribe clip.mp4`, or faster-whisper).
- List the strongest lines, the usable moments, bad light, and logos to crop out.
- No voice or footage yet? Write the script and get a yes before anything else. Lock the voice first, because the edit is timed to it.

### 2. Study one real reference
Find 2 or 3 videos in the same format that did well, with links. Write down the hook, the shot lengths, what the cutaways show, the caption style, and where sounds land. Follow the structure of one. If you couldn't watch it, say so.

### 3. Pick the story
- **First second:** the strongest line, already moving. No title card, logo or greeting before it. It doesn't matter if it was filmed last.
- **Middle:** the problem gets worse, faster.
- **Turn:** one short breath, then the answer, with a clear change in colour, music and energy.
- **Proof:** the real thing working.
- **End:** one action, held for about 3 seconds.

If the speaker's lines don't fit your story, change the story. Never make their words mean something else.

### 4. Write the cut list
One row for every 1 to 2 seconds, before touching the edit:

| Start | End | Exact words | Picture | What the picture says without words | Score | Movement | Caption, key word | Sound |
|---|---|---|---|---|---|---|---|---|
| 0.0 | 0.6 | (before the voice) | race car flying past the crowd | speed, a big day | 2 | fast pan | | music starts |
| 4.6 | 5.9 | make friends | group, hands up at sunset | friends, joy | 3 | punch in | make **friends** | music lifts |

- Score with the meaning test: 0 says something else, 1 same world, 2 shows the thing, 3 shows it and you feel it.
- **Hook, turn and last line score 3. The rest score 2 or more.** A 1 is only for short connecting phrases. Never a 0.
- Fix low scores here. Finding a better picture now costs a minute. After the render it costs an hour.
- No layout twice in a row. Use at least 5 kinds of picture: face, footage, app in action, photos landing, a huge word, a full-colour flash, a cut-out.
- Text on a plain card is not a picture.

### 5. Collect
- Two options for each cutaway, vertical and cinematic, from Pexels or another free library. Keep the links.
- The person has the final say on clips, songs and faces. Use your best pick in the first cut and list the alternatives with codes.
- Real app screens, never redrawn ones. Fonts as local files. Real recorded sounds.
- If a download is blocked, say what is missing. Don't quietly swap in a text card.

### 6. Edit
Tighten the voice, place the pictures on the words, then captions, then sound. The exact moves, sizes and timings are in `references/editing-moves.md`. Read it before building.

Build with whatever is available: HyperFrames (HTML and GSAP, see the `app-explainers` skill for a working starter) with FFmpeg, or give the person the cut list for CapCut or Premiere.

### 7. Check, fix, check again
Do at least two rounds before showing anyone.

1. **Stills** at every row of the cut list. Look for empty space, wrong fonts, covered faces, cropped heads.
2. **Meaning:**
   ```
   python scripts/meaning_sheet.py final.mp4 words.json --hide 0.62-0.78
   ```
   It puts the frame beside each spoken phrase. Set `--hide` to where your captions sit. Fill in "Picture says" from the image alone, then score. Replace every line that misses its target. The transcript must match the **final** edit, so transcribe the finished video.
3. **Numbers:**
   ```
   python scripts/edit_check.py final.mp4
   ```
4. **The eye test** on the frame sheets. Would it look good with the sound off? Do any two seconds look like the two before? Does it look like a slide template?
5. Fix the 3 weakest moments and render again.

Report both results, meaning first. If a line stays at 1 because you couldn't find a better picture, say which one.

### 8. Hand over
One MP4: 1080x1920, H.264, 25 or 30 fps, about -14 LUFS, plus a copy under 25 MB for phones. Say what you couldn't verify and what to listen for. Archive older versions.

## Targets

| | Aim for | A rejected plain edit had |
|---|---|---|
| Lines scoring 2 or 3 for meaning | all but short connectors | not scored, and that was the mistake |
| Big picture changes per 10 s | 6 to 10 (4 for a calm explainer) | 2.5 |
| Longest freeze before the end card | 1 s | 2.8 s |
| Pauses in the voice | under 0.3 s | five over 0.4 s |
| One framing of a face | 2 s at most | |
| Loudness | about -14 LUFS | -20 LUFS |

**Two speeds in one video.** Footage is fast, about 0.6 to 1.3 seconds a shot. App steps and chats play at reading speed. Rushing the app gets called "hella fast and rushed".

## Never
- All-caps headings stacked over a boxed video, tiny spaced-out labels, progress bars, boxed captions, stat cards, made-up app cards
- An empty dark slide with text. Dark is fine as mood, with a cut-out person, fire or a glow
- Wipes, irises and other decorative transitions. Straight cuts carry the energy
- Whooshes, or any computer-made sound effect
- A claim about a person on screen that they didn't say or confirm
- A different format or script from the one that was approved
