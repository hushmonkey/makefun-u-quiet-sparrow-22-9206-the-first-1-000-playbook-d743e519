import os

TEXT = "Day 1, hour 1: list 40 local clinics or plumbers that take bookings by phone only. Agent enriches owner name and number, flags gaps (no online booking, unanswered reviews), writes a 3-line pitch, and builds a live demo missed-call page. You send the pitch, show the demo, and collect $350 upfront by card link, paid before any build. Funnel with failure in it: 40 pitches -> ~5 replies -> 3 calls -> 2 pays by day 3 ($700); day 5 follow-up converts 1 warm non-buyer ($350). Gross $1,050 minus ~$30 card fees = ~$1,020. Startup: $0-20 (free tiers, your own number). Agent does research, drafts, demo and delivery. If only 2 pay, sell a $150 review-reply pack twice and cross $1,000 anyway."


def main() -> None:
    assert 1 <= len(TEXT) <= 900, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
