# Directives That Ship - Ed. 01
### 4 system directives · 23 rules · by Muhammad Ahsan Ayaz

Viral "AI secret codes" are party tricks. They change the *tone* of the
output, not the *engineering*. Your AI assistant will still happily ship a
God Object, skip the failure paths, and reach for a database it doesn't
need - politely.

Professionals don't type magic words into a chat box. They set **system
directives** in the workspace configuration - `CLAUDE.md`, `.cursorrules`,
or your agent's system prompt - once, so the discipline applies to every
session, every teammate, every agent.

## How to install
Copy the contents of any directive file into your workspace config:

    cat 01-ARCH_REVIEW.md >> CLAUDE.md      # Claude Code / Claude projects
    cat 01-ARCH_REVIEW.md >> .cursorrules   # Cursor

They compose - run all four together, or start with ARCH_REVIEW + PROD_HARDEN.
Adapt the activation rules to your team's workflow.

## The four directives
1. **ARCH_REVIEW** - Design before implementation. No code on turn one.
2. **PROD_HARDEN** - Adversarial production review. Attacks your happy path.
3. **PRECEPTOR** - Socratic mentor mode. Grows juniors instead of replacing them.
4. **JUSTIFY_STATE** - Complexity must be earned. A database is a decision.

---
These directives govern a single AI session. The next problem - governance
across *many* agents - is what my upcoming course **"Ship With AI: Product
Engineering for Developers"** is built around.

Newsletter & waitlist: https://blog.codewithahsan.dev
- Ahsan · Software Architect · 4x author · GDE in AI & Angular
