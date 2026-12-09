import os

ENTRY = """Sell booking pages to clinics that still book by phone.
Day 1: your agent lists 120 local dentists, physios and vets with good reviews and no online booking, then builds each a working booking page from its services, hours and logo, hosted free, form to its inbox. You approve each.
Days 2-5: email all 120: "I built your booking page - here it is live." Walk into the 40 nearest with a tablet. The agent drafts day-3 and day-5 follow-ups; you take the 15-minute calls. Pitch: patients book after hours instead of ringing a rival.
$250 flat by instant bank transfer, live the same day, refund if not live in 48 hours. No retainer, no contract.
Maths: 120 pitches -> 12 replies -> 8 calls -> 4 sales = $1,000. Only 2 closed by day 5? The agent builds 80 salon and gym pages; repeat days 6-7 at $125 and 4 more sales still make $1,000.
Cost: $0. Start today: list clinics on one busy street."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
