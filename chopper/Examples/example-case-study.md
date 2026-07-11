# Pocket Ledger: a budgeting app built out of Sunday-night spite

Every Sunday for two years I screenshotted my bank app into a spreadsheet by hand. Pocket Ledger exists because I finally got tired of that.

**See it in action:** [demo video] · [live app]

---

## The problem

My bank's app has decent transaction history but no real categorization, and every "budgeting app" I tried wanted a subscription to link accounts I didn't trust it with. I wanted something small: read a CSV export, sort it, show me where the money actually went. Nothing more.

## Building it

I started with the CSV parser because it was the part I was least sure would work. Bank export formats are inconsistent enough that I burned the first evening just handling three different date formats from the same bank across two years of exports. Once that was solid, the rest came fast.

Categorization was the real design decision. I didn't want to hand-tag every transaction, so I built a rules engine first (merchant name matching) and only reached for a small classifier when the rules genuinely couldn't handle it, about 12% of transactions, mostly generic-named ones like "SQ *" square payments. That hybrid approach came from a comment on a HN thread about a similar tool someone else had built. I wouldn't have thought to split it that way on my own, and it cut the "uncategorized" pile from a third of transactions down to about one in eight.

The dashboard went through three rewrites. The first version tried to show everything at once and was unreadable. The version that stuck shows one month at a time with a single category breakdown: less information, more clarity.

## Tech stack

- **Frontend:** React, Recharts for the category breakdown
- **Backend:** Python, FastAPI
- **Categorization:** rule-based matching first, falls back to a lightweight scikit-learn classifier for the ~12% of unmatched transactions
- **Storage:** SQLite, local-only. No account linking, no cloud sync, by design.

## Results & what's next

I've used it on eighteen months of my own transaction history and it's replaced the spreadsheet entirely. The categorization accuracy sits around 94% without any manual correction, which was good enough that I stopped tuning it. Next up: a rule for splitting shared expenses, since that's the one category I still fix by hand every month.

## See it for yourself

**Demo:** [demo video link]
**Live project:** [live link]

If you've ever wanted a budgeting tool that doesn't need your bank password, the code's up and the CSV format docs are in the README.

---

*Built by [name]. [GitHub link]*
