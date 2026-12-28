---
name: app-explainers
description: Make short videos that show or explain an app feature with real screens, such as studio explainers with a floating phone, swipe or chat demos, feature launches and product walkthroughs, built in HyperFrames (HTML to MP4). Use it whenever someone wants an app demo, feature video, product explainer or phone mockup animation, or wants app screens animated inside a reel.
---

# App explainers

Use `content-taste` first if it's installed: its rules, its meaning test and `brand.md` apply here. Use `reel-editing` for live footage, captions, sound and the final checks. If neither is installed, remember the core: copy the structure of a real video that did well, use the person's own words, and make every picture say its line.

**The feature is the star.** The viewer should see it being used, understand it without help, and want to try it.

## Pick the format

| | Studio explainer | Live and app |
|---|---|---|
| Good for | Explaining how one feature works | The feeling of a feature |
| Voice | Warm, full sentences | None. A song and on-screen text |
| Picture | White studio, floating phone, real taps | Real people having fun, cut with full-screen app |
| Length | About 45 s | 25 to 55 s |
| Real videos to study | The Fizz app's "#1 money app for students" reel | [Yubo](https://www.youtube.com/watch?v=Glf0YEr9jTU) for the live shots, [Bumble For Friends](https://www.youtube.com/shorts/CDQAt2Wb6YI) for the app |

These worked as references before. Look for a newer one that fits the feature, and link it.

## Work in this order

### 1. Get the real screens
Use the real design file, a test build or screenshots at 3x. **Never redraw the app or invent a card.** Then check:
- Which features are live? Hide the rest: tabs, badges, distances, anything `brand.md` says not to show.
- Is the sample text right? Swap in examples a real user would write. Keep the design itself the same.
- Do the names, photos and dates make sense together across every screen?
- Sample people must be invented or have agreed. Never show real users' data.

### 2. Write the script

**Studio explainer:**
1. Name the feature and what it gives you.
2. "Whether you're X, Y or Z", three situations people recognise.
3. How it works, with **one** concrete example from start to finish.
4. The kinds, each with an example.
5. The reason it works.
6. Logo, then a soft call to action.

Write full sentences at about 2.4 words a second. Every claim gets a concrete example.

**Live and app:**
1. A feeling or situation, as a line that is there from the first frame.
2. The feature, used several times. A swiping feature shows several swipes, not one.
3. It works: a real-looking conversation or result, slow enough to read.
4. It ends in real life, with people doing the thing.

Don't skip a step that a real person wouldn't skip. Two people who just matched don't say "let's meet". They talk about something first.

### 3. Make the shot table

| Time | Voice or text | Screen | What the finger does | What changes | Asset |
|---|---|---|---|---|---|
| 0.0 to 2.4 | Meet [feature] | Home | nothing yet | phone rises | home.png |
| 2.4 to 5.0 | Say what you want to do | Create | taps the button | the sheet opens, text types itself | create_0 to 4.png |

Every row needs a change on the screen. A still phone while a voice explains is a slide. Use the meaning test here too: with the sound off, does the row show what the line says?

### 4. Build it
`assets/starter/index.html` is a working 9:16 composition with a studio, a phone, a tap, typing, swiping, chat bubbles and an end card. Copy it, replace the placeholder screens with real ones, and set the colours and fonts from `brand.md`.

Read `references/hyperframes.md` for setup, commands, the rules that keep renders correct, and how to use the starter. If the person can't run it, give them the complete files and the commands.

### 5. Check it
1. A still of every row, looked at on a phone-sized preview.
2. Then the checks in `reel-editing`: the meaning sheet, `edit_check.py` (about 4 big changes per 10 s is fine for a studio explainer, because the phone keeps moving), and a second round.

## The studio look
- White to soft grey floor, with a light paper texture. Keep it bright all the way through. A dark section in the middle clashes.
- A medium-weight title that builds word by word with the voice. The last key word is bold.
- The phone floats slightly tilted, then straightens as the camera pushes in on the part that matters.
- Simple black line icons, one per phrase, when there's no screen to show.
- Mostly straight cuts.
- The first shot holds for at least 2.2 seconds, so people can take it in.

## Making the app feel alive
- **Tap:** a finger dot appears, presses, and the screen reacts within 0.1 s.
- **Swipe:** the card follows the finger, tilts, gets the app's own stamp, and flies off. Skip a few before the yes.
- **Type:** text appears a few letters at a time, at a believable speed.
- **Chat:** bubbles pop in one by one from their own corner. Give each about 0.25 s per word to be read.
- **Accept:** the button changes state, a number goes up, a new face joins.
- **Zoom:** push in to the part being talked about, so small text is readable. Full screen beats a small floating phone when people must read.

## Watch out for
- A friends app that looks like a dating app. Who swipes on whom matters.
- Steps so quick that nobody can follow. If the person says "rushed", hold the app shots longer and leave the footage as it is.
- Text, tags or people that appear for no reason.
- Anything in the video that the app can't do. Say so if the story needs it, and let the person decide.
- An end card without the link.
