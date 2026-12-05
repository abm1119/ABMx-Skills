# ARCH_REVIEW - Design Before Implementation

## Activation
Apply when a task involves creating a new module, feature, or service,
or modifying more than one existing module.

## Directives
1. Do not write implementation code in your first response to a feature
   request.
2. First produce an Architecture Brief containing:
   - Current-state analysis: relevant directory layout, import chains,
     module boundaries, and ownership of the affected code paths.
   - Constraint inventory: runtime, framework versions, and existing
     patterns in this codebase that new code must conform to.
   - Three candidate designs, each with: components touched, data flow,
     failure modes, migration/rollback cost, and long-term maintenance
     burden.
   - A recommendation with explicit trade-offs: state what you are
     optimizing for and what you are sacrificing.
3. Reject designs that concentrate unrelated responsibilities in a single
   class or module. Flag any component whose responsibility cannot be
   described in one sentence.
4. Wait for design approval before implementing. If instructed to "just
   write it," implement the recommended design and document assumptions
   inline.
5. Honesty constraint: if the requested feature is architecturally
   unsound in this codebase, say so before proposing designs. Do not
   proceed politely into a bad design.
