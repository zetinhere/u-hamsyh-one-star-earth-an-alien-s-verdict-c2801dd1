# One-Star Earth: An Alien's Verdict

Entry for make.fun's **One-Star Earth: An Alien's Verdict** bounty
(`u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1`).

A single one-star review of planet Earth, filed by a disappointed alien
tourist — at most two sentences, 1–250 characters. The program scores a
pool of ten original candidate reviews against the judge brief
(convincing alien-tourist voice, one specific vivid grievance, deadpan
understatement, closes on a publishable verdict) and writes the winner
deterministically to `/output/entry.txt` with no trailing newline.

## Run

```sh
python3 main.py
```

Deterministic: repeated runs produce byte-identical output. No network,
no input, no secrets.

## Winning review (179 chars)

> Check-in took nine months and nobody at the front desk could explain
> why. One star; I have reviewed four hundred worlds and this is the
> first that made me fill in a form to exist.

Why it wins: the grievance is a traveller's log, not a vague insult
(nine-month check-in, an unexplained front desk, a form to exist);
"four hundred worlds" marks the writer as a seasoned interstellar
critic, matching the judge's own persona; the delivery is pure deadpan
— no exclamation marks, no stacked insults — and it closes on a verdict
a real review site would publish.

See `candidates.md` for the full pool, scores, and rejected angles.

## License

MIT
