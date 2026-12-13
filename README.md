# Rock, Paper, Scissors

A console game of Rock, Paper, Scissors written in Python 3 (Beginner level final project).
The player plays matches against the computer. The program keeps statistics and a match history and saves them to a JSON file between runs.

## Features

- Match of 1–10 rounds against the computer, with the score after every round
- Statistics: wins, losses, draws, win rate and favourite move
- Match history with date, score and winner
- Search in history by result (won / lost / draw)
- Rules screen
- Reset statistics (with confirmation)
- Automatic save to `rps_data.json` and loading on the next start
- Input validation: the program does not crash on wrong input

## Requirements

- Python 3.10 or newer
- No external libraries: only the standard library (`random`, `json`, `os`, `datetime`)

## How to run

```bash
git clone https://github.com/aruseksenbai1112007-max/rock_paper_scissors.git
cd rock_paper_scissors
python rock_paper_scissors.py
```

## How to play

1. Enter your name.
2. Choose `1` in the menu and enter the number of rounds (1–10).
3. Make a move: `1` / `r` = rock, `2` / `p` = paper, `3` / `s` = scissors.
4. Rock beats scissors, scissors beat paper, paper beats rock. Same moves = draw.
5. Choose `7` to save and exit.

## Screenshots

Main menu

![Main menu](rock_paper_scissors/screenshots/1_menu.png)

A match of 3 rounds

![Match](rock_paper_scissors/screenshots/2_match.png)

Statistics and history

![Statistics](rock_paper_scissors/screenshots/3_statistics.png)

Input validation

![Validation](rock_paper_scissors/screenshots/4_validation.png)

## Project structure

```
rock_paper_scissors.py   # source code
README.md                # this file
screenshots/             # screenshots of the program
rps_data.json            # created automatically after the first save
```

## Use of AI

The code was written with the help of Claude (Anthropic), as allowed by the course rules. See the "Use of AI tools" section of the report.
