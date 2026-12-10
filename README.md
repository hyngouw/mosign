<div align="center">

<img src="packaging/icon.png" width="96" alt="Mosign icon" />

# Mosign

**Scroll and switch browser tabs with your hands.**

Point at your webcam to scroll up and down or switch tabs,<br/>
without touching the keyboard or mouse. A little cat keeps you company.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0097A7?style=for-the-badge&logo=google&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![Qt](https://img.shields.io/badge/PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![macOS](https://img.shields.io/badge/macOS-000000?style=for-the-badge&logo=apple&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-0078D4?style=for-the-badge&logo=windows&logoColor=white)

**[Download the latest release](https://github.com/hyngouw/mosign/releases/latest)** · **[See the gestures](#gestures)** · **[Run from source](#run-from-source)** · **[Meet the team](#team)**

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

Get them from the **[Releases page](https://github.com/hyngouw/mosign/releases/latest)**. Nothing else to install: Python and every library are bundled.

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

**Emergency stop:** move your mouse into a corner of the screen (PyAutoGUI failsafe).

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

Replay the tutorial any time with `O` or **Tour**. Turn the chime off with `"sounds": false` in `~/.mosign/config.json`. If your camera can't see you, click the X on the tutorial or start the app with `--skip-tour`.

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
- **The gesture menu**, in the top-right corner below the cat's spot. It shows every gesture with an illustrated hand and lights up the one you're doing; a small status pill shows what just happened or hold progress, and while tracking is off a dark "Tracking paused" card shows the rock-horns hand you hold to resume. Hold your pinky up for 1 second to hide or show the menu. Clicks go straight through the cat and the menu, and neither takes focus away from your browser. Both also show over full-screen apps; if they don't on your Mac, start Mosign once with `--hide-dock-icon` (remembered; `--show-dock-icon` undoes it).
- **The Mosign window**, which shows your camera with your hand's skeleton drawn on top, plus a card that says which gesture it sees. This is also where the tour runs. You can move it out of the way or minimise it; closing it quits Mosign.

| Key / button (in the Mosign window) | Action |
|---|---|
| `C` / **Camera** | Switch to the next working camera (remembered next time) |
| `S` / **Pause** | Pause or resume tracking |
| `M` / **Hide menu** | Hide or show the gesture menu in the overlay |
| `O` / **Tour** | Run the quick tour again (or end a replayed tour) |
| `Q` / **Quit** | Quit |

Settings are saved in `~/.mosign/config.json` (camera, scroll speed, hold time, etc.). Holding a tab gesture switches one tab every `tab_cooldown` seconds (default 1.0); lower it to move through tabs faster.

<br/>

## How it works

1. **MediaPipe Hands** finds 21 landmark points on your hand in each webcam frame.
2. The program checks which fingers are extended (a finger counts as "up" when its tip is farther from the wrist than its middle joint).
3. The pattern of raised fingers is matched to a gesture.
4. **PyAutoGUI** sends the matching scroll or keyboard action to the active window.

A gesture must be held steady for a few frames before it counts, which prevents accidental triggers.

<br/>

## Run from source

You need Python 3.12 (3.9+ works) and a webcam.

```bash
cd path/to/project-folder
python3.12 -m venv gestures
source gestures/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python gesture_control.py      # or: python -m mosign
```

On Intel Macs, `requirements.txt` automatically installs MediaPipe 0.10.15, because newer Intel builds need packages that have to be compiled. With newer MediaPipe versions, the first run downloads a small hand model (about 8 MB) to `~/.mosign/models`.

**macOS permissions:** go to **System Settings > Privacy & Security** and enable your terminal app (Terminal, iTerm, or VS Code) under **Camera** and **Accessibility**, then quit and reopen the terminal.

Click on your browser window so it is the active window, then show your gestures to the camera. Press `Q` in the Mosign window to quit, or `Ctrl+C` in the terminal.

Options: `--camera N` (start with camera N), `--tour` (replay the tour), `--skip-tour`, `--hide-dock-icon` / `--show-dock-icon` (macOS), `--self-test`.

## Building the apps

```bash
./scripts/build_mac.sh                   # Mosign.app + .dmg
pwsh -File scripts/build_windows.ps1     # Mosign.exe + .zip
```

Pushing a `v*` tag builds all three downloads on GitHub Actions and attaches them to a release (the tag must match `__version__` in `mosign/__init__.py`). See [PACKAGING.md](PACKAGING.md) for details and the permission steps to tell users about.

## Development

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q                 # tests (no camera needed)
python scripts/preview_ui.py        # render the window to build/preview/*.png
python -m mosign --self-test        # check the install
```

## Project structure

```
mosign/gestures.py      gesture rules
mosign/controller.py    gestures to actions
mosign/onboarding.py    the six tutorial steps
mosign/flow.py          welcome, camera, tutorial and ready screens
mosign/screens.py         (drawing for those screens)
mosign/sound.py         the chime
mosign/engine.py        one frame: camera to actions to pictures
mosign/ui.py            main window picture
mosign/overlay.py       overlay picture with transparency
mosign/cat.py           the cat: looks, animation, jumping
mosign/tabs.py          finding browser tabs
mosign/icons.py         gesture pictures
mosign/qt_app.py        the actual windows (macos.py for Mac-only bits)
mosign/tracker.py       MediaPipe
mosign/app.py           start-up (plus camera.py, config.py)
scripts/                build, icon and preview scripts
docs/                   README images
```

## Credits

The cat's artwork comes from the "feed cat" Rive file (`mosign/assets/cat/source-feed-cat.riv`, community file 21865-41430). Mosign uses its image layers and animates them itself. Check the file's licence on Rive before you publish builds widely.

## Team

<table>
  <tr>
    <td align="center" width="50%"><a href="https://github.com/hyngouw"><img src="https://github.com/hyngouw.png?size=192" width="96" alt="Hy Ngo" /></a><br/><b>Hy Ngo</b><br/><a href="https://github.com/hyngouw">@hyngouw</a></td>
    <td align="center" width="50%"><a href="https://github.com/kmdr03"><img src="https://github.com/kmdr03.png?size=192" width="96" alt="Kaitlyn Dela Rosa" /></a><br/><b>Kaitlyn Dela Rosa</b><br/><a href="https://github.com/kmdr03">@kmdr03</a></td>
  </tr>
</table>
