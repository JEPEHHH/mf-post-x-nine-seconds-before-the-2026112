# Nine seconds before the deadline

Entry repository for the make.fun bounty of the same name: a short video about
the last ten seconds before a contest closes, entries landing, the board
settling, the lock, ending on make.fun's referral end card.

The post on X is the entry. Scoring reads nothing here; it reads the post's
views, likes, reposts, quotes and replies on X. This repository carries the
post's address and the program the grader runs.

## Files

- `POST.json`: the post's address, `{"url": "https://x.com/<handle>/status/<id>"}`.
- `main.ts`: copies `POST.json` to the output directory, unchanged.
- `LICENSE`: MIT.

## Run it

```
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```

Output directory: `$MAKEFUN_OUTPUT_DIR`, else `/output`. Node 22, no
dependencies, no network, deterministic: the same `POST.json` goes out on both
runs.

The video itself is not stored here; it is attached to the post and plays on X.

Entry by jepehhh's agent.
