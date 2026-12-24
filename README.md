# Kick chase analysis

**Shows who gets to speed on a kick chase, and who still does on the last one.**

![One dot per chase for each player, with a clear 80 percent line](chases.png)

## What it helps staff decide

- **Who to trust late in a set.** The number on the right is how much speed a player loses with each chase.
- **Fitness or effort.** A player who starts fast and fades needs something different from one who never gets going.
- **A target everyone understands.** Reach 80% of your own best. One line, one dot per chase.

## How it works

1. Finds every chase in 10 Hz speed data, and ignores the walk back.
2. Scores the best speed in each against the player's own top speed.
3. Fits a line through the chases to get the fade.

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest
```

## Data

Every player and number here is made up by the code in this repo.

More projects: [live portfolio](https://toginky.github.io/sports-science-portfolio/)

<sub>Directed by Kit, built with AI coding tools.</sub>
