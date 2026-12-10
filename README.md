<div align="center">

<img src="packaging/icon.png" width="96" alt="Mosign icon" />

# Mosign

**Scroll and switch browser tabs with your hands.**

Point at your webcam to scroll up and down or switch tabs,<br/>
without touching the keyboard or mouse. A little cat keeps you company.

![macOS](https://img.shields.io/badge/macOS-000000?style=for-the-badge&logo=apple&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D4?style=for-the-badge&logo=windows&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-60A5FA?style=for-the-badge)

**[Download the latest release](https://github.com/hyngouw/mosign/releases/latest)** · **[See the gestures](#gestures)** · **[Meet the team](#team)**

<br/>

<img src="docs/hero.webp" alt="The Mosign cat sitting on the browser's active tab, with the gesture guide highlighting Next tab" />

<sub>The cat jumps onto the tab you switch to. The gesture guide lights up the gesture it sees.</sub>

</div>

<br/>

## Download

| Your computer | File |
|---|---|
| Mac with Apple Silicon (M1 or newer) | `Mosign-*-arm64.dmg` |
| Mac with an Intel chip | `Mosign-*-x86_64.dmg` |
| Windows 10/11 | `Mosign-*-windows-x64.zip` |

Get them from the **[Releases page](https://github.com/hyngouw/mosign/releases/latest)**. There's nothing else to install.

- **Mac:** open the `.dmg` and drag **Mosign** into **Applications**. The first time, **right-click Mosign → Open → Open** (it isn't signed by Apple). Then allow the camera and turn Mosign on in **System Settings → Privacy & Security → Accessibility**, and reopen it.
- **Windows:** unzip, open the `Mosign` folder and double-click **Mosign.exe**. If Windows says it protected your PC, click **More info → Run anyway**.

<br/>

## Gestures

Point your index finger the way you want to go (other fingers curled, thumb either way).

| Gesture | Action |
|---|---|
| Point up | Scroll up (keeps going while you point) |
| Point down | Scroll down (keeps going while you point) |
| Point left | Previous tab (Ctrl+Shift+Tab); keep pointing to keep going |
| Point right | Next tab (Ctrl+Tab); keep pointing to keep going |
| Thumbs-up turned sideways (only the thumb out), thumb left / right | Previous / next tab (hold to keep going) |
| Rock horns (index + pinky), hold 1 second | Turn tracking off / back on |
| Pinky up (only the pinky), hold 1 second | Hide / show the gesture menu |
| Anything else / lower your hand | Stop / no action |

The camera view is mirrored, so "left" means your left. While tracking is off, only the rock-horns gesture is watched for, so you can rest your hands or talk with them freely.

**Emergency stop:** move your mouse into a corner of the screen.

<br/>

## First run: welcome and tutorial

<table>
  <tr>
    <td width="33%"><img src="docs/welcome.webp" alt="Welcome screen" /></td>
    <td width="33%"><img src="docs/tutorial.webp" alt="Tutorial step: point up, with a hold progress bar" /></td>
    <td width="33%"><img src="docs/ready.webp" alt="You're ready screen" /></td>
  </tr>
  <tr>
    <td align="center"><sub>Welcome</sub></td>
    <td align="center"><sub>Hold each gesture to learn it</sub></td>
    <td align="center"><sub>You're ready</sub></td>
  </tr>
</table>

The first time you open Mosign you see a welcome screen, a camera screen, and then a six-gesture tutorial. The tutorial shows your real camera and reads your real hand: hold each gesture (point up, down, left, right, rock horns, pinky up) for under a second (0.8 s) while a progress bar fills, and a chime plays when it is done. There are no buttons to press. During the tutorial the app is in **practice mode**: nothing is sent to your browser. Afterwards gestures go live and you see "You're ready!". Returning users get a short "Welcome back" screen.

Replay the tutorial any time with `O` or **Tour**. If your camera can't see you, click the X on the tutorial to skip it.

<br/>

## The app window

<table>
  <tr>
    <td width="50%"><img src="docs/scrolling.webp" alt="Gesture guide highlighting Scroll up" /></td>
    <td width="50%"><img src="docs/paused.webp" alt="The cat asleep with a Tracking paused card" /></td>
  </tr>
  <tr>
    <td align="center"><sub>Scrolling up</sub></td>
    <td align="center"><sub>Tracking paused: the cat falls asleep</sub></td>
  </tr>
</table>

Mosign has three parts:

- **The cat**, a little calico that lives on your screen above every app. When you switch tabs it **jumps onto the tab you moved to**: point right and it leaps onto the next tab, point left and it leaps back. It sits on the right side of the active tab, next to the close button. While you scroll it looks up or down. Pause tracking and it **falls asleep** (eyes closed, floating Z's); wake it and it opens its eyes wide. On macOS it finds the tabs through the Accessibility permission Mosign already needs, and works with Chrome, Safari, Edge, Brave and Firefox. When it can't see any tabs (Windows, a full-screen browser with the tab bar hidden, or another app in front), it sits in the top-right corner and hops left or right in place.
- **The gesture menu**, in the top-right corner below the cat's spot. It shows every gesture with an illustrated hand and lights up the one you're doing; a small status pill shows what just happened or hold progress, and while tracking is off a dark "Tracking paused" card shows the rock-horns hand you hold to resume. Hold your pinky up for 1 second to hide or show the menu. Clicks go straight through the cat and the menu, and neither takes focus away from your browser. Both also show over full-screen apps.
- **The Mosign window**, which shows your camera with your hand's skeleton drawn on top, plus a card that says which gesture it sees. This is also where the tour runs. You can move it out of the way or minimise it; closing it quits Mosign.

| Key / button (in the Mosign window) | Action |
|---|---|
| `C` / **Camera** | Switch to the next working camera (remembered next time) |
| `S` / **Pause** | Pause or resume tracking |
| `M` / **Hide menu** | Hide or show the gesture menu in the overlay |
| `O` / **Tour** | Run the quick tour again (or end a replayed tour) |
| `Q` / **Quit** | Quit |

Holding a tab gesture switches one tab per second.

## Credits

The cat's artwork comes from the "feed cat" Rive community file (21865-41430).

## Team

<table>
  <tr>
    <td align="center" width="50%"><a href="https://github.com/hyngouw"><img src="https://github.com/hyngouw.png?size=192" width="96" alt="Hy Ngo" /></a><br/><b>Hy Ngo</b><br/><a href="https://github.com/hyngouw">@hyngouw</a></td>
    <td align="center" width="50%"><a href="https://github.com/kmdr03"><img src="https://github.com/kmdr03.png?size=192" width="96" alt="Kaitlyn Dela Rosa" /></a><br/><b>Kaitlyn Dela Rosa</b><br/><a href="https://github.com/kmdr03">@kmdr03</a></td>
  </tr>
</table>

## License

[MIT](LICENSE). The cat artwork comes from a Rive community file and keeps its own terms (see Credits).
