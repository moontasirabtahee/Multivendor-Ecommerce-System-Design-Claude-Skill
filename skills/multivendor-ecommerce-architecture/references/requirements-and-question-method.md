# Requirements and decision questions

## Stage A — what to establish (ask; never assume)

Marketplace model (B2C / B2B / C2C / hybrid) · roles (customer, seller, admin, support, operations) · fulfilment model (seller / platform / mixed) · launch geography · product categories with special handling · channels (web, app, API) · payment, tax, delivery and returns boundaries · business goals and explicit out-of-scope items.

## Stage B — requirement records

Each requirement record holds: ID, statement, source/stakeholder, rationale, category (FR / NFR / constraint / assumption), fit criterion, validation method, dependencies, status, linked ADRs. Use IDs of the form `FR-001`, `NFR-001`, `QAS-001`; the dossier validator checks every referenced ID exists.

- Never leave a field empty. Write `Not yet known`, `Not yet elicited` or `Not applicable — <reason>`.
- Turn "fast", "secure", "scalable", "highly available" into quality attribute scenarios only once the user has chosen the targets. Never invent a numeric target.
- Keep facts, user-approved requirements, assumptions, proposals and unknowns visibly separate.

## Architecture strategy (end of Stage B)

The strategy is the big-picture answer that every later decision must serve. Draft it from the confirmed requirements, then have the user approve it, in `architecture-charter.md` under *Architecture strategy*.

1. **Goals** with IDs (`G-01`…), each with a measure.
2. **Ranked quality priorities**, at most five (P1, P2, P3…). Make the user rank them. "Everything matters equally" is not a ranking: ask which wins when, say, time-to-launch and scalability conflict. This ranking is the tie-breaker for every later trade-off.
3. **Guiding principles**, 3–7 of them in the user's own words (e.g. "simplest thing that meets P1", "managed services before self-hosting").
4. **Strategic constraints:** team, skills, budget, deadline, regulation.
5. **Launch versus later:** what must exist at launch, and the trigger that moves each later item forward.

Ask for the ranking and the principles as decisions in their own right, with options and trade-offs, like any other Foundational decision. Never infer them.

**Applying it.** Every option in every later comparison is scored against P1–P3 and the principles. If no option fits, say so, and ask whether to relax a requirement or revise the strategy. A strategy revision is a Foundational ADR, and it triggers a check of every earlier decision that cited the changed priority.

## Decision-question checklist

Run this before every question to the user:

1. Is the decision needed now, or can it wait without blocking anything?
2. Is the scope precise? ("database category" ≠ "database product"; "delivery style" ≠ "broker vendor"; "cloud provider" ≠ "orchestration").
3. Is the problem explained in familiar language before any jargon, with every technical term defined?
4. Are all options genuinely viable for the agreed requirements, and are excluded options explained?
5. Are advantages and disadvantages specific to this marketplace, not generic, and is each option scored against the approved strategy (goals served, effect on P1–P3, principle conflicts)?
6. Are cost, operations, security, reliability and scaling effects covered?
7. Is the wording and ordering neutral, with no hidden preference or "recommended" badge?
8. Can the user ask for more detail, suggest another option, or defer?
9. Can the user answer without doing their own research?

## Option comparison format

| Choice | Plain explanation | Advantages | Disadvantages | Cost and operations | Reliability / security | Strategy fit (goals, P1–P3) | Appropriate when |
|---|---|---|---|---|---|---|---|

Two well-explained options beat ten unexplained ones. If the user asks for a recommendation, give it and still show the alternatives.

## Interpreting replies

| User says | Do |
|---|---|
| "Okay" / "continue" / "sounds good" | Not a selection. Ask which option. Status stays `Awaiting user choice`. |
| "I like both" | Ask which rule or preference should decide between them. |
| "You decide" / "whatever is best" | Confirm they authorise a recommendation for *this named decision*; record `User-authorised recommendation`, never `Selected by user`. |
| "Later" | Record `Deferred by user` only if intent is clear, and state which decisions it blocks. |
| No answer | Leave `Awaiting user choice`. |
| A clear choice | Restate it in the user's own terms and resolve any remaining ambiguity before recording. |

## Ordering

Business model before architecture style; architecture style before service boundaries; data responsibilities before database tuning. Keep dependent decisions in order, but don't block independent work.

## First-question example

Use this as the model for tone and depth:

> We need to decide what kind of marketplace we are building, because it changes seller workflows, pricing, checkout, fulfilment and the data model.
>
> **A. Consumer marketplace (B2C):** businesses sell products to individual shoppers. For example, a customer buys clothing from several independent sellers in one checkout. This is easier to explain and launch, but does not cover all business-buyer workflows.
>
> **B. Business marketplace (B2B):** companies buy from suppliers. It may need bulk quantities, quotations, minimum order sizes, negotiated prices and purchase-order workflows. It supports more complex trade, but pricing and checkout are more involved.
>
> **C. Hybrid marketplace:** both individual shoppers and business buyers can purchase. This gives broader reach, but creates more complex account types, prices, approval rules and order handling.
>
> **D. I have a different model:** I will describe how customers and sellers should work.
>
> Which model do you want to design? I will not choose one for you.

Do not ask the next foundational question until the user has answered this one.
