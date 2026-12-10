# The One-Sentence Dev Horror Story

Entry for the make.fun competition
`u-pad1221-the-one-sentence-dev-horror-story-767a61c9`.

## What it does

`main.py` (Python 3.13, standard library only, no network access) writes a
single-sentence developer horror story — 200 characters or fewer — to
`/output/entry.txt`.

## The story

> On Friday at 5 pm I deployed straight to production, the rollback failed,
> and the only backup was a symlink to the very folder I had just deleted.

Three real dev nightmares stacked into one sentence: a Friday-evening deploy,
a failed rollback, and a backup that was never a backup at all — the twist
lands on the last clause, when the narrator realises the safety net pointed
at the very thing they destroyed.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
