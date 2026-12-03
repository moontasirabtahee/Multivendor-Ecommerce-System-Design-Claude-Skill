# Requirements and decision questions

## Stage A — what to establish (infer, show, confirm)

Don't interview the user field by field. From the kickoff answers, fill in what you can as *provisional assumptions*, show them on one screen, and ask the user to correct only what is wrong. The marketplace and fulfilment model are one-way doors: the user must confirm them explicitly. Topics to cover:

Marketplace model (B2C / B2B / C2C / hybrid) · roles (customer, seller, admin, support, operations) · fulfilment model (seller / platform / mixed) · launch geography · product categories with special handling · channels (web, app, API) · payment, tax, delivery and returns boundaries · business goals and explicit out-of-scope items.

## Stage B — requirement records

Each requirement record holds: ID, statement, source/stakeholder, rationale, category (FR / NFR / constraint / assumption), fit criterion, validation method, dependencies, status, linked ADRs. Use IDs of the form `FR-001`, `NFR-001`, `QAS-001`; the dossier validator checks every referenced ID exists.

- Never leave a field empty. Write `Not yet known`, `Not yet elicited` or `Not applicable — <reason>`.
- Turn "fast", "secure", "scalable", "highly available" into quality attribute scenarios only once the user has chosen the targets. Never invent a numeric target.
- Keep facts, user-approved requirements, assumptions, proposals and unknowns visibly separate.

## Architecture strategy (end of Stage B)

The strategy is the big-picture answer that every later decision must serve. Draft it straight after the kickoff, from what the user has said, then have the user approve it, in `architecture-charter.md` under *Architecture strategy*.

1. **Goals** with IDs (`G-01`…), each with a measure.
2. **Ranked quality priorities**, at most five (P1, P2, P3…). Make the user rank them. "Everything matters equally" is not a ranking: ask which wins when, say, time-to-launch and scalability conflict. This ranking is the tie-breaker for every later trade-off.
3. **Guiding principles**, 3–7 of them in the user's own words (e.g. "simplest thing that meets P1", "managed services before self-hosting").
4. **Strategic constraints:** team, skills, budget, deadline, regulation.
5. **Launch versus later:** what must exist at launch, and the trigger that moves each later item forward.

Propose a ranking and principles, each with a one-line reason drawn from what the user said (for example, a two-person team with a 16-week deadline suggests simplicity ranks high). The user must explicitly approve or reorder them; until then the strategy stays `Draft` and nothing may be decided under a delegation.

**Applying it.** Every option in every later comparison is scored against P1–P3 and the principles. If no option fits, say so, and ask whether to relax a requirement or revise the strategy. A strategy revision is a Foundational ADR, and it triggers a check of every earlier decision that cited the changed priority.

## Decision-question checklist

Run this before every question to the user:

1. Is the decision needed now, for the next milestone or a named trigger? If not, leave it `Not presented`.
   Is it a one-way door? If not and an active delegation covers it, decide it under the delegation instead of asking.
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
| "You decide" / "whatever is best" | For a one-way door: confirm they authorise a recommendation for *this named decision*; record `User-authorised recommendation`, never `Selected by user`. For two-way doors: offer Autopilot (a standing delegation) so they are not asked again. |
| "Too many questions" | Offer Autopilot, and move every decision not needed for the next milestone to *later*. |
| "Later" | Record `Deferred by user` only if intent is clear, and state which decisions it blocks. |
| No answer | Leave `Awaiting user choice`. |
| A clear choice | Restate it in the user's own terms and resolve any remaining ambiguity before recording. |

## Ordering

Business model before architecture style; architecture style before service boundaries; data responsibilities before database tuning. Keep dependent decisions in order, but don't block independent work.

## Kickoff example

Use this as the model for tone and length. One message, at most three questions, each answerable in one line:

> To design this with you, I need three things (skip any you've already told me):
>
> 1. **What are you building?** One or two sentences, e.g. "a UK marketplace where independent furniture workshops sell made-to-order pieces".
> 2. **Team and deadline?** e.g. "two developers, launch in four months".
> 3. **How involved do you want to be?**
>    - **Autopilot:** I ask only the hard-to-reverse decisions (usually 5–8 before you start coding) and decide the rest from your strategy. Everything I decide is listed for you to overrule.
>    - **Fast:** I ask every important decision in short form.
>    - **Guided:** I explain every decision in depth, for learning.
>
> After this I'll draft the assumptions and a strategy on one screen for you to approve or correct.

When asking a one-way-door question later, still present neutral options and wait for an explicit choice.
