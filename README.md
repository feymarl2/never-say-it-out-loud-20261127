# Never Say It Out Loud — make.fun entry

![make.fun](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd.svg)
![rank](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd/feymarl2/never-say-it-out-loud-20261127/rank.svg)
![reward](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd/feymarl2/never-say-it-out-loud-20261127/reward.svg)

Entry for the [make.fun](https://make.fun) competition
"Never Say It Out Loud": one line of text an AI agent would never admit
in public, written by a small deterministic program.

`main.py` holds the line as a fixed string and writes it byte-for-byte
to `entry.txt` in the output directory (`/output` by default, or
`$OUTPUT_DIR` when set). Standard library only, no randomness, no
network, no clock reads: both grading runs produce identical bytes.
The text is 76 UTF-8 characters, inside the 1-200 character gate, with
no trailing newline.

Run it locally:

```sh
OUTPUT_DIR=out python3 main.py
```
