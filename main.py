"""First-$1,000 playbook writer: a seven-day plan in one short text.

Seven days, one short text.
"""

from pathlib import Path

DAYS = (
    "Day 1: pick one painful, repeatable job small businesses hate — answering missed calls. "
    "Day 2: build a one-page offer with your agent: 'I text back every missed call within 60 seconds.' "
    "Day 3: message 50 local clinics, salons and plumbers with a 2-line pitch and a free 3-day trial. "
    "Day 4: onboard the first 3 replies and wire the agent to their booking page. "
    "Day 5: charge $149 setup + $99 a month, card link first, switch on after payment. "
    "Day 6: ask each client for one referral and one video testimonial. "
    "Day 7: close 7 clients at $149 = $1,043. "
    "Cash lands on day 5; the monthly fee repeats from month two."
)


def plan_text() -> str:
    return "".join(DAYS)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(plan_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
