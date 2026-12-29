# Tetris Terminal

A classic Tetris clone that runs entirely in your terminal. Written in Python
using only the standard library (`curses`).

## Features

- All 7 standard tetrominoes (`I`, `O`, `T`, `S`, `Z`, `J`, `L`) with wall-kick rotation
- Ghost piece showing where the current piece will land
- Line clears with classic scoring (`100` / `300` / `500` / `800` × level)
- Levels that speed up every 10 lines cleared
- Next-piece preview and hold slot
- Pause, game over, and instant restart
- Cross-platform terminal size safety

## Installation

```bash
git clone git@github.com:kibria-miran/tetris-terminal.git
cd tetris-terminal
pip install -r requirements.txt
```

## Usage

```bash
python3 tetris.py
```

## Controls

| Key              | Action               |
| ---------------- | -------------------- |
| `←` / `a`        | Move left            |
| `→` / `d`        | Move right           |
| `↓` / `s`        | Soft drop (+1/row)   |
| `↑` / `w`        | Rotate clockwise     |
| `Space`          | Hard drop (+2/row)   |
| `c`              | Hold piece           |
| `p`              | Pause / Resume       |
| `r`              | Restart (game over)  |
| `q` / `ESC`      | Quit                 |

## Testing

```bash
python3 -m unittest test_tetris.py
```

## License

MIT — see [LICENSE](LICENSE).
