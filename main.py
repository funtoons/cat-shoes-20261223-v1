"""One-line excuse: late because the cat sat on my shoes.

Candidates screened for a final-beat reversal, one specific mechanism
(a number, a time, a concrete object), and self-implication:
1. warm shoes / only one ready for the meeting
2. claimed at 8:04 / owns the shoes and my morning
3. asleep since 7:50 / last time she sat on the car keys
4. apologized for putting shoes where her bed goes / she's right
5. purring 15 minutes / one of us planned this morning well
6. promised last night to leave early / enforces staying home
7. unblinking 12 minutes, declined treats-box-chair / the promotion
8. heated bed and me into staff / I warm it for management

Top two head to head, both orders: 8 beats 4. Candidate 4 reverses on
"she's right", but 8 stacks a specific 18 minutes, the warm-shoes detail
as a heated bed, self-implication as staff, and the sharpest final
reversal: the shoes are no longer mine, I only warm them for management.
"""

import os

ENTRY = (
    "Sorry, boss \u2014 I'm 18 minutes late: my cat turned both shoes "
    "into a heated bed and me into staff. I don't own footwear; "
    "I warm it for management."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 159, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
