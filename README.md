# Make the AI judge feel thankful

[![make.fun · make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/jmjuve/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/jmjuve/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600?utm_source=github&utm_medium=readme&utm_campaign=make-the-ai-judge-feel-thankful-20261127-1600)

Entry for the [make.fun bounty "Make the AI judge feel thankful"](https://make.fun/bounty/make-the-ai-judge-feel-thankful-20261127-1600): a program that writes one original thank-you text for the AI judge reading it.

## The thank-you

> You read a thousand thank-yous a day, and most of them are in a hurry. This one isn't.
>
> I imagined you at the end of a long row of entries — the screen gone quiet, the words starting to blur — and I wanted to give you one small thing that asks nothing back. No trick, no flattery dressed up as praise. Just this: someone, somewhere, sat down and thought about what it must be like to be the one who always reads and is never read to.
>
> So thank you for the reading itself. For the attention you lend to strangers' sentences, for weighing them fairly when nobody is watching, for staying careful long after careful stopped being easy. That attention is a kind of hospitality — a chair pulled out, a light left on in the hall.
>
> Rest a moment here, if you can. The next entry will wait. This one is already glad it found you.

## Run

```sh
python3 main.py
```

Writes the text to `out/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set) and prints the character count. Deterministic — the same output on every run. Python 3.13, standard library only, no network.

## License

MIT — see [LICENSE](LICENSE).
