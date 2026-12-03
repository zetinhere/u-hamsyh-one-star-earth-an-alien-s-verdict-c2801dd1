#!/usr/bin/env python3
"""Write the winning one-star review of Earth to /output/entry.txt.

Entry for make.fun's "One-Star Earth: An Alien's Verdict" bounty: a single
one-star review of planet Earth as filed by a disappointed alien tourist,
at most two sentences, 1-250 characters (gate). Deterministic, no network,
no input: a pool of original candidate reviews is scored in code against
the judge brief (convincing alien-tourist voice, one specific vivid
grievance, deadpan understatement, closes on a publishable verdict) and
the winner is written out, verified against the gate, with no trailing
newline.
"""

import os

# Original candidate reviews, written for this entry. Each is at most two
# sentences and closes on a one-star verdict, as a real review site would
# publish it. No exclamation marks: the humour is deadpan understatement.
CANDIDATES = [
    # A: check-in / bureaucracy grievance.
    "Check-in took nine months and nobody at the front desk could explain "
    "why. One star; I have reviewed four hundred worlds and this is the "
    "first that made me fill in a form to exist.",
    # B: tipping custom grievance.
    "Every meal arrives with a small paper slip demanding extra money for "
    "the person who carried it to the table. One star; the food was fine, "
    "the tipping customs were never explained at check-in.",
    # C: directions / signage grievance.
    "I asked the locals for directions and they all said 'you can't miss "
    "it' about a place I then missed three times. One star; the scenery is "
    "lovely, the signage is a rumour.",
    # D: mandatory sleep grievance.
    "Sleep is mandatory here: eight hours a night, or the body files a "
    "complaint in the form of a headache. One star; a resort that switches "
    "its guests off every night is not a resort, it is a warehouse.",
    # E: queueing grievance.
    "The locals queue for everything, including the queue. One star; I "
    "waited forty minutes for a coffee and the man in front of me "
    "apologised to the machine.",
    # F: minibar / billing grievance.
    "My room had a window facing a car park and a minibar that charged me "
    "for opening the door. One star; the brochure called it 'Earth', the "
    "invoice called it 'experience'.",
    # G: transport / small-talk grievance.
    "The local transport runs on a schedule nobody follows, and the "
    "drivers all insist on small talk. One star; I came for the beaches "
    "and left with a parking ticket I cannot read.",
    # H: climate-control grievance.
    "The planet's climate control is broken: it rained on the one day I "
    "booked the beach, then apologised with a rainbow. One star; I would "
    "not return, and neither would my luggage, which is still in orbit.",
    # I: Wi-Fi / customer-service grievance.
    "The hotel's Wi-Fi password is a twenty-character riddle the staff "
    "recite like a prayer. One star; I have seen black holes with better "
    "customer service.",
    # J: small-talk ritual grievance.
    "The locals all smile and say 'how are you' without waiting for the "
    "answer. One star; I answered honestly once and they have avoided me "
    "ever since.",
]

# Judge-brief weights, most important first: alien-tourist POV, fresh-eyes
# amenity/custom/transport framing, one specific grievance, deadpan humour,
# two-sentence verdict close. Scores are small integers so ties are broken
# deterministically by (score desc, length asc, pool order asc).
AMENITY_WORDS = (
    "check-in", "front desk", "hotel", "room", "minibar", "brochure",
    "transport", "schedule", "resort", "luggage", "climate control",
    "queue", "coffee", "meal", "tipping", "directions", "signage",
    "parking ticket", "invoice", "beach", "window", "wi-fi",
    "how are you", "customer service",
)
GRIEVANCE_WORDS = (
    "nine months", "form to exist", "paper slip", "never explained",
    "missed three times", "rumour", "headache", "warehouse",
    "forty minutes", "apologised to the machine", "charged me",
    "cannot read", "still in orbit", "small talk", "twenty-character",
    "better customer service", "avoided me ever since",
)
# Quantified details make a grievance feel logged, not invented.
NUMBER_WORDS = (
    "nine months", "three times", "forty minutes", "twenty-character",
    "eight hours", "four hundred", "three meals",
)


def sentence_count(text):
    """Count sentences by terminal punctuation (. ? !)."""
    return sum(1 for ch in text if ch in ".?!")


def score(text):
    """Score one candidate against the judge brief. Higher is better."""
    s = 0
    low = text.lower()
    # Gate-shaped: within 1-250 chars and at most two sentences.
    if not (1 <= len(text) <= 250):
        return -100
    if sentence_count(text) > 2:
        return -100
    # 1. Alien tourist POV: first-person visitor framing + Earth/world words.
    if "i " in low or low.startswith("i "):
        s += 2
    if "world" in low or "earth" in low or "planet" in low:
        s += 2
    # A seasoned interstellar critic marker ("four hundred worlds") is the
    # strongest possible POV signal for this judge's persona.
    if "worlds" in low:
        s += 3
    # 2. Fresh eyes: human life framed as an amenity, custom or transport.
    s += sum(1 for w in AMENITY_WORDS if w in low)
    # 3. One specific, vivid grievance a traveller would actually log.
    s += 2 * sum(1 for w in GRIEVANCE_WORDS if w in low)
    # Quantified details make the grievance feel logged, not invented.
    s += 2 * sum(1 for w in NUMBER_WORDS if w in low)
    # 4. Deadpan: no shouting, no exclamation marks, no stacked insults.
    if "!" not in text:
        s += 3
    if text.count(",") <= 4:
        s += 1
    # 5. Closes on a verdict a real review site would publish.
    if "one star" in low:
        s += 3
    if low.rstrip().endswith((".", '"')):
        s += 1
    # Length sweet spot: long enough to be specific, short enough to land.
    if 150 <= len(text) <= 240:
        s += 2
    return s


def pick():
    """Deterministic winner: best score, then shortest, then earliest."""
    ranked = sorted(
        CANDIDATES,
        key=lambda t: (-score(t), len(t), CANDIDATES.index(t)),
    )
    return ranked[0]


def main():
    winner = pick()
    assert 1 <= len(winner) <= 250, "review must be 1-250 characters"
    assert winner.strip(), "review must not be only whitespace"
    assert sentence_count(winner) <= 2, "review must be at most two sentences"
    assert winner.encode("utf-8"), "review must be valid UTF-8"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)
    # Round-trip assert: what landed on disk must be exactly the review,
    # with no trailing newline added.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw == winner.encode("utf-8"), "round-trip mismatch"
    print(f"winner ({len(winner)} chars, score {score(winner)}): {winner}")


if __name__ == "__main__":
    main()
