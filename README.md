# Clauditor

Skills that teach an AI to make short-form content with taste: reels, app explainers, Stories and carousels. They come from real edits, and from what got approved, what got rejected, and why.

| Skill | What it does |
|---|---|
| [content-taste](skills/content-taste/SKILL.md) | The rules behind everything, with real good and bad examples. The others build on it |
| [reel-editing](skills/reel-editing/SKILL.md) | Cut lists, pacing, captions, sound, and two scripts that check a finished edit |
| [app-explainers](skills/app-explainers/SKILL.md) | Feature videos with real app screens, and a working HyperFrames starter |
| [story-design](skills/story-design/SKILL.md) | Stories, carousels and teasers, and the image prompts to make them |

## Install

**Claude Code**
```
/plugin marketplace add Jeevansuresh/Clauditor
/plugin install clauditor@clauditor
```

**Codex, Cursor and other coding agents**
```
npx skills add Jeevansuresh/Clauditor
```

**Claude app:** download this repo as a ZIP (Code, then Download ZIP) and unzip it. Zip each folder inside `skills` on its own, then upload each ZIP where Claude lets you add a skill. Code execution has to be on. [Steps from Claude's help center](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

Install all four. The other three lean on content-taste.

## Set up your brand

The skills hold the style, not a brand. Copy [brand-template.md](skills/content-taste/references/brand-template.md) into your project folder as `brand.md` and fill it in: wording, colours, fonts, banned examples, call to action. Keep it private if it covers things you haven't announced.

## Try it

- "Turn these clips into a 30 second reel. Show me the cut list first."
- "Here's my script. Which lines have a weak picture?"
- "Make a video that explains this feature. The screens are in this folder."
- "I need a Story that teases tomorrow's video. Give me the ChatGPT prompt."
- "Tell me honestly what's wrong with this reel."

## What the scripts need

Python 3.9 or newer and FFmpeg. The app-explainers starter also needs Node.js 22 or newer.

## License

[MIT](LICENSE)
