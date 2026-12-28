---
name: story-design
description: Design Instagram Stories, carousels, teasers, announcement slides and posters, and write the image prompts that produce them in ChatGPT or another image tool. Use it whenever someone wants a Story, slide, carousel, teaser, poster, thumbnail or social image, wants an image prompt, or says a still looks plain, busy or has no message.
---

# Story and carousel design

Use `content-taste` first if it's installed: its rules, its meaning test and `brand.md` apply here. If it isn't, remember the core of it: copy the structure of something real that did well, use the person's own words, let the picture say the line, and stay between plain and busy.

**What you hand over is a prompt the person can paste into their image tool**, unless they ask you to make the image. Image tools like ChatGPT are good at this, and the person can iterate there. Give one complete prompt per slide, each in its own code block, with a list of what to attach.

## 1. Settle the message

Write three lines before any design:
- **Stranger test:** what someone who has never heard of the brand understands in two seconds.
- **Question:** what they want to know next. For a teaser this is the whole point.
- **Action:** tap, swipe, join, come back later.

A beautiful picture with no message is the most common rejection.

## 2. Find a real reference

Look for a campaign or poster that solved the same problem, and link it. Name the one device you're borrowing. Useful ones:

| Job | Device | Seen in |
|---|---|---|
| Mystery | Clues shown, the answer held back | Gone Girl evidence posters |
| Scarcity | A number that makes each spot feel individual | Nothing Phone 1 "1 of 100" engraving |
| Explaining | One plain sentence and one picture | Robinhood's early waitlist page |
| Reward | The real object, with someone reacting to it | |

Check any reference yourself before you quote facts about it.

## 3. Lay it out

**One focal picture, one hook, at most three short pieces of text.**

- The focal picture fills roughly half the frame and scores 3 on the meaning test against the headline.
- The hook is the biggest thing on the slide, readable at arm's length. It's a real hook, not a title such as "Introducing our app".
- Let one word do something the others don't: it burns, it's crossed out, it's in the accent colour.
- Something is happening. A character points, leans or laughs. Paper tears. A hand reaches in.
- One accent colour, used once or twice.
- Every object earns its place. If you can't say what it means, remove it.

**Plain or busy?** Count the things that compete for attention.
- 1, with no text: plain. Add the hook.
- 2 to 4: right.
- 5 or more: busy. Remove the weakest until four are left.

**Sizes**

| Format | Size | Keep free of text |
|---|---|---|
| Story | 1080x1920 | Top 14%, bottom 20% |
| Feed post or carousel | 1080x1350 | 80 px on every edge |

**Carousels:** slide 1 is the hook. One idea per slide, and a picture on every slide. Each slide gives a reason to swipe. The last one has the action. Keep the background, type and character identical, so it reads as one piece.

## 4. Write the prompt

Put things in this order, because image tools give the most weight to what comes first:

1. **Format and size.**
2. **Style,** in plain words, pointing at an attached reference.
3. **Attachments, numbered, with a job for each.** "Image 1 is our approved style: match its background, type and spacing. Image 2 is the mascot: keep him exactly the same."
4. **The scene:** the focal picture, where it sits, what is happening.
5. **The text, in quotes, with its position and size.** Then "No other text."
6. **What to leave out.**
7. **The empty margins.**

Templates for a hook slide, a teaser, a mascot slide, a carousel and fixes are in `references/prompt-templates.md`. Read it before writing.

**Always attach a picture for style.** Describing a style in words drifts toward the tool's default look. Showing it an example and saying "match this" works.

## 5. Check what comes back

Ask the person to send the result, or look at it if you made it. Check in this order:

1. **Message:** cover the text. Does the picture still point at the idea?
2. **Plain or busy:** count again.
3. **Text:** every letter, number and symbol, and nothing extra.
4. **Mistakes AI makes:** hands, faces, eyes, clocks, which way screens face, the number of people, brand logos that crept in, a mascot whose clothes changed.
5. **Margins:** nothing important under the app's buttons.
6. **Facts:** offers, conditions and dates match `brand.md`.

Fix one thing at a time:
```
Keep this image exactly the same: same people, faces, clothes, layout, lighting and text. Change only this: [one change].
```
If the text keeps coming out wrong twice, ask for the image with that area left blank, and add the words in Canva.

## Get a yes before posting

- A real person's face or a personal line about them needs that person's okay.
- Another company's logo needs its brand rules followed, including any "not a sponsor" line.
- Don't show a feature or reward as live if it isn't. Write "preview" on it.
- Say "today" only when it really goes up today.
