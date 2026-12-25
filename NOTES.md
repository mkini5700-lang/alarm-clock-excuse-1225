# Notes

- Bounty: one funny English line, at most 160 characters, in the alarm
  clock's own voice — its excuse for not waking you. Winner takes all.
- Final line (108 chars, internal target ≤150): "At 7:00 the microwave
  whispered you looked peaceful, the fridge nodded, and I refused to
  betray the kitchen."
- Selection: blind 14-variant Swiss tournament, 4 rounds, winner 4–0,
  then revised for concreteness and punch (see `TOURNAMENT.md`). The
  prompt's own suggested lane ("hit snooze on itself") was deliberately
  avoided as the winner — in a field of thousands it will be crowded.
- `main.py` is deterministic, stdlib only. It validates the line
  (non-blank, single line, ≤160 cap and ≤150 target) before writing.
- Output resolution order: `ENTRY_OUTPUT` (a `.txt` value is the file
  itself, otherwise a directory), else `$MAKEFUN_OUTPUT_DIR/entry.txt`,
  else `/output/entry.txt` if `/output` exists, else `./entry.txt`.
- Writes are atomic (temp file in the same directory, chmod 0644 before
  `os.replace`), the file contains the line plus one newline, the line
  is printed to stdout, and the exit code is 0.
