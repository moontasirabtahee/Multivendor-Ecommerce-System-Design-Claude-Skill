# Diagramming standard

## When to draw

Draw only when a diagram answers a named design question. One diagram, one question. Never mix business, application, data, deployment and process concerns in one oversized picture.

## Pick the view by the question

| Question | View |
|---|---|
| What is inside the platform, and who or what interacts with it? | System context / C4 context |
| Which actors need which capabilities? | UML use case |
| Who does each step, and where are the hand-offs? | BPMN or BPMN-inspired swimlane |
| Which applications, stores and external systems exist? | C4 container |
| What responsibilities exist inside one container? | C4 component / UML component |
| In what order are messages exchanged, including failures? | UML sequence |
| Which states and transitions are valid (order, payment, reservation)? | UML state machine |
| Which entities, keys and cardinalities are stored? | ERD |
| Where does sensitive data cross trust boundaries? | Data-flow / trust-boundary |
| Which producers, topics and consumers interact? | Event topology |
| Where does each artefact run, and how are nodes connected? | UML deployment / network |
| How does code reach production and roll back? | CI/CD pipeline |
| What happens when a dependency, zone or region fails? | Failure / recovery |

Use C4 levels only where useful; do not mechanically draw every level. Label simplified swimlanes "BPMN-inspired", not BPMN 2.0.2. Use correct UML notation whenever a diagram is labelled UML.

## Every diagram carries

ID and title · the question it answers · scope and boundary · notation and legend · assumptions and pending decisions · named relationships with protocols where known · flow direction · failure and exception paths where relevant · related requirement and ADR IDs · version.

## Pending decisions

Unchosen components stay neutral, e.g. `Relational database — decision pending`. Never draw an unapproved supplier or product as if it were selected.

## Source and validation

Store editable source (Mermaid, PlantUML, Structurizr DSL, draw.io XML or an agreed format) in `diagrams/source/`. Give the rendered file in `diagrams/rendered/` the same base name; the dossier validator warns when a rendered diagram has no source. Claim a diagram is validated only after it has actually been rendered and inspected.

## Consistency checks

- A component has the same name and responsibility in every view.
- Every data store shows its owner and source-of-truth status.
- Every arrow has a defined meaning.
- Sequence diagrams match the API and event contracts.
- State machines match the business rules.
- Deployment views match the chosen, not proposed, infrastructure.
- Failure paths do not disappear from happy-path models.
