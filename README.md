# 🍅 pomo — Pomodoro CLI

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![Platform: macOS / Linux](https://img.shields.io/badge/platform-macOS%20%7C%20Linux-lightgrey.svg)]()

An interactive Pomodoro timer that lives in your terminal: big ASCII digits for the time left, visual session tracking, desktop notifications and a stats dashboard.

![pomo demo: Pomodoro timer with big ASCII digits](demo.gif)

> The GIF is regenerated with `vhs`: `HOME=$(mktemp -d) vhs demo.tape`.

---

## ✨ Features

- **Full-screen curses UI**: large ASCII digits for the countdown.
- **Visual session tracking**: progress bar with several styles:
  - Boxes: `[✓] [▶] [ ] [ ]`
  - Blocks: `[■] [▣] [ ] [ ]`
  - Dots: `● ◐ ○ ○`
  - Tomatoes: `🍅 ⏳ ⚪ ⚪`
- **Live controls**:
  - `Space`: pause / resume.
  - `+` / `=`: add 1 minute to the current session.
  - `-`: remove 1 minute.
  - `q`: quit cleanly.
- **Desktop notifications & sounds**: native notifications on macOS (`osascript` / `afplay`) and Linux (`notify-send`).
- **Optional voice announcements (`--voice`)**: speech when a session or a break ends.
- **Stats dashboard (`--stats`)**: total focus hours, daily goal with a progress bar, and recent tasks.
- **Automatic or manual cycles**: automatic or confirmed alternation between work, short break and long break.

---

## 🚀 Installation

### Option 1: one-line automatic install (recommended)

```bash
curl -fsSL https://raw.githubusercontent.com/HinBenjamin/pomo/main/install.sh | bash
```

The script installs the `pomo` executable (and a `pomodoro` symlink) into `~/.local/bin/`.

> [!NOTE]
> Make sure `~/.local/bin` is in your `PATH` (add `export PATH="$HOME/.local/bin:$PATH"` to your `~/.zshrc` or `~/.bashrc` if needed).

---

### Option 2: Homebrew (macOS / Linux)

```bash
brew install HinBenjamin/tap/pomo
```

> On recent Homebrew, if the install asks you to trust the tap: `brew trust HinBenjamin/tap`.

---

### Option 3: `pipx` or `pip` (from Git)

```bash
pipx install git+https://github.com/HinBenjamin/pomo.git
```

or:

```bash
pip install git+https://github.com/HinBenjamin/pomo.git
```

> PyPI release planned under the name `focus-cli` (`pip install focus-cli`).

---

### Option 4: manual install

```bash
git clone https://github.com/HinBenjamin/pomo.git
cd pomo
mkdir -p ~/.local/bin
cp pomo.py ~/.local/bin/pomo
chmod +x ~/.local/bin/pomo
```

---

## 📖 Usage

### Standard run

```bash
pomo
```
> Starts a standard 25-minute work session, followed by a 5-minute break.

### Quick custom durations

```bash
# 50 minutes of work, 10 minutes of break
pomo 50 10
```

### Attach a project / task name

```bash
pomo -t "Ecology report" -w 30 -b 5
```

### Useful options

| Command | Description |
|---|---|
| `pomo --stats` | Show the stats dashboard and history |
| `pomo --style tomatoes` | Use tomato emojis (`🍅 ⏳ ⚪`) |
| `pomo --voice` | Enable voice announcements at the end of sessions |
| `pomo --auto` | Chain work and breaks automatically, no confirmation |
| `pomo -n 6` | Use 6 sessions per cycle instead of 4 |
| `pomo -l 20` | Set the long break to 20 minutes |
| `pomo --reset` | Reset the current cycle progress to zero |
| `pomo --done 2` | Declare that 2 sessions are already done |
| `pomo --add 1 -t "Literature review"` | Manually add a session to the history |

---

## 📊 Stats dashboard

To see today's stats and your cumulative history:

```bash
pomo --stats
```

Sample output:

```text
╭────────────────────────────────────────────────────────╮
│  📊 TABLEAU DE BORD POMODORO                           │
├────────────────────────────────────────────────────────┤
│  📅 Aujourd'hui : 4 session(s)  •  1.7h (100m)
│  🎯 Objectif    : ■■■■■■■□□□□□□□ 50% (4/8)
│  🏆 Total cumul : 24 session(s)  •  10.0h (600m)
├────────────────────────────────────────────────────────┤
│  Dernières sessions du jour :
│    14:30  ✓  Analyse de données       (25m)
│    15:05  ✓  Rédaction stage          (25m)
│    15:40  ✓  Code C++                 (25m)
│    16:15  ✓  Revue biblio             (25m)
╰────────────────────────────────────────────────────────╯
```

Data is stored locally as JSON in `~/.pomodoro_history.json`.

---

## ⌨️ Keyboard shortcuts (during a session)

| Key | Action |
|---|---|
| `Space` | Pause or resume the countdown |
| `+` or `=` | Add 1 minute |
| `-` | Remove 1 minute |
| `q` | Quit the session |

---

## 📦 Optional dependency

The program only uses the Python standard library (`curses`, `argparse`, etc.).  
For an even nicer ASCII font, you can optionally install `pyfiglet`:

```bash
pip install pyfiglet
```

---

## 📄 License

This project is released under the [MIT](LICENSE) license.
