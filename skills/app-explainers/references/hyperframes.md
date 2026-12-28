# Building with HyperFrames

HyperFrames is a free, open-source tool by HeyGen. You write the video as a web page (HTML, CSS, GSAP) and it renders an MP4. Text stays sharp and the app is the real design. It doesn't create live footage.

- Site: https://hyperframes.heygen.com
- Code: https://github.com/heygen-com/hyperframes

## Set up once
1. Install Node.js 22 or newer and FFmpeg (Windows: `winget install Gyan.FFmpeg`, Mac: `brew install ffmpeg`).
2. `npx hyperframes doctor` says what is missing.
3. In Windows PowerShell, use `npx.cmd` if `npx` is blocked.

## Use the starter
1. Copy the `assets/starter` folder of this skill into the project.
2. In that folder, get GSAP as a local file:
   ```
   npm install gsap --no-save
   ```
   Then copy `node_modules/gsap/dist/gsap.min.js` to `assets/gsap.min.js`.
3. Put the font files and real screens in `assets/`. Set the colours, the fonts and the `@font-face` rules at the top of `index.html`.
4. Replace each `.demo` block with a real screen: `<img src="assets/home.png">`. The screen area is 390x844, the size of a common phone design.
5. Keep the scenes you need, delete the rest, and change the times.

## Commands

| Command | What it does |
|---|---|
| `npx hyperframes preview` | Live preview in the browser |
| `npx hyperframes check` | Errors, text outside the frame, low contrast |
| `npx hyperframes snapshot` | Still frames for review |
| `npx hyperframes render` | Makes the MP4 |
| `npx hyperframes transcribe voice.mp3` | Word times for captions |
| `npx hyperframes beats` | Beats in a song |

Add `--help` for options. If a command differs from this table, trust `--help`, because the tool changes often.

## Rules that keep it working
- The root has `data-composition-id="main"`, `data-start="0"`, `data-duration`, `data-width="1080"`, `data-height="1920"`.
- Each scene has `class="clip"`, `data-start`, `data-duration`, `data-track-index`.
- All motion sits on **one paused GSAP timeline**, saved as `window.__timelines["main"]`, using times in seconds.
- No CSS animations, timers, `Math.random()` or `Date.now()`. Every frame must come out the same each time.
- Fonts, GSAP, images and clips are local files.
- Voice and music are `<audio>` elements with their own start and duration.
- When the length changes, change `data-duration` and `DUR`.
- Use `fromTo` with `immediateRender: false` for anything that moves twice. A second `from` causes flashes.

## Real screens from an HTML design
If the design exists as a web page, take the screens with Playwright at a 390x844 viewport and `deviceScaleFactor: 3`. Take one picture for each state: the field empty, half typed, full, the button pressed. Swapping them in order looks like the real app being used.

## Common problems

| You see | Cause |
|---|---|
| Fallback font | The `@font-face` path is wrong, or the font wasn't loaded yet |
| An element flashes at the start | `from` without `immediateRender: false`, or no opacity at time 0 |
| Blurry screens | A 1x screenshot. Take it at 3x |
| Text runs off the side | Fixed width missing. Run `npx hyperframes check` |
