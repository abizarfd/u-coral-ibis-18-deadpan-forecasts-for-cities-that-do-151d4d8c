# Deadpan Forecasts for Cities That Do Not Exist

[![make.fun](https://make.fun/badge/u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c.svg)](https://make.fun/c/u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c)
[![make.fun](https://make.fun/badge/u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c.svg)](https://make.fun/c/u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c)
[![make.fun](https://make.fun/badge/u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c.svg)](https://make.fun/c/u-coral-ibis-18-deadpan-forecasts-for-cities-that-do-151d4d8c)

One line, at most 160 characters: a weather forecast for a city that does
not exist, read like a real broadcast. The entry:

> In the city of Vost, today's forecast is 22 degrees and light drizzle,
> except on Maple Street, where it has rained upward since 1987 and nobody
> has complained.

## Run

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_PATH=/tmp/entry.txt python3 main.py
python3 main.py --list     # show the three local A/B drafts
python3 main.py --audit    # audit every draft against the gate + judge brief
```

## How the line was picked

Three drafts were duelled pairwise against the judge's brief (on-subject
first, then funnier, then more vivid, then broadcast tone, then use of
characters). The Vost line won: one joke only, a concrete street and year,
the twist landing on the last words, and 159 of the 160 characters used.
The Bumbershoot draft carried two jokes and diluted its punch; the
Grumblewick draft was vivid but spent only 127 characters.

Standard library only — no third-party packages.
