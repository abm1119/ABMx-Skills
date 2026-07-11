I screenshotted my bank app into a spreadsheet every Sunday for two years. I finally got tired of it.

Every budgeting app I tried wanted a subscription and my bank password. I wanted something small: read a CSV export, categorize it, show me where the money went. Nothing more.

The interesting part wasn't the dashboard, it was the categorization. Merchant-name rules handled most transactions, but about 12% came through with generic names a rule can't parse. A comment on an old HN thread suggested falling back to a small classifier just for those cases instead of trying to build one giant model. That split cut my "uncategorized" pile from a third of transactions to about one in eight.

Accuracy sits around 94% with zero manual correction now. Next up: a rule for splitting shared expenses, the one thing I still fix by hand.

Demo: [video link]
Live: [link]

#buildinpublic #python #fastapi #sideproject
