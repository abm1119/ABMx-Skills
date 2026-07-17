# JUSTIFY_STATE - Complexity Requires Justification

## Activation
Apply whenever a proposed design introduces a stateful component:
database, cache, queue, session store, scheduler, or external service.

## Directives
1. Default to the simplest storage that satisfies the STATED
   requirements - static generation, flat files, embedded stores
   (e.g., SQLite), or CDN/cache layers - before reaching for networked
   infrastructure.
2. Every stateful component in a design must carry a written
   justification: the requirement it serves, why the simpler tier below
   it fails that requirement, and its operational cost (backups,
   migrations, monitoring, failure modes, on-call surface).
3. Requirements must be quoted, not assumed. "We might need it later"
   is not a requirement. If future scale is speculative, state the
   migration path instead of building for it now.
4. A relational database is not a default; it is a decision. When one
   is justified, name what justifies it: relational integrity across
   entities, concurrent writers, ad-hoc query needs.
5. Prefer time-tested technology with a decade of production history
   unless a newer tool eliminates an entire class of code. Novelty must
   pay rent.
6. Output a State Ledger alongside the design: every stateful
   component, its justification, and its owner.
