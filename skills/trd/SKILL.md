---
name: trd
description: >
  Write a Technical Requirements Document from a PRD and the real code: database design, one sequence
  diagram per scenario, API and event contracts, rules, and changes per service, with every shape the
  teams must agree on stated explicitly. Saves to Confluence as a draft, or to Markdown.
  Use when the user says "/trd", "buatin TRD", "tulis TRD", "write a TRD", "technical design",
  "tech spec", "design doc for this PRD", or asks for the sequence diagrams and contracts of a feature
  or change request.
---

# TRD — how it gets built, and what the teams must agree on

Respond in the user's language. Write the document in the language of the team's existing TRDs, else plain English.

A TRD is done when two engineers on different services can build from it without asking each other what a field is called.

## Inputs

| Input | If missing |
| --- | --- |
| PRD, ticket or description | Ask. There is nothing to design without it. |
| Repos the feature touches | Work it out from the code, then list them. |
| Target page or file | Write `TRD.md` in the working directory. |
| Example TRDs to copy | Use the skeleton below. |

If the user names people or pages to imitate, read those pages in full first. Their structure beats this skeleton.

## Workflow

1. **Read the PRD.** List every scenario, rule, limit, piece of UI copy and open question.
2. **Read the code.** For each service find the current routes, DTOs, tables, latest migration number, stream events, config keys and error codes that the feature touches. Check history for earlier attempts and disabled code.
3. **Never invent what exists.** An endpoint, field or table described as current must have been seen in the code. Anything new is marked as new. If you could not check something, say so in the document.
4. **List the scenarios** (see Sequence diagrams) and the contracts before writing prose.
5. **Write**, using the skeleton. Use [`TEMPLATE.md`](./TEMPLATE.md) as the starting point.
6. **Render the diagrams** and look at every image.
7. **Save as a draft, read it back, report** the link, the decisions still open, and any assumption.

Writing a TRD does not include changing code. Do that only when asked.

## Skeleton

| Section | Holds |
| --- | --- |
| 1. Project overview | What it does in a few sentences, what the system supports, today vs after |
| 2. Functional requirements | One subsection per capability: trigger, input, behaviour, access |
| 3. Non-functional requirements | Limits, timeouts, retries, retention, what must keep working when this fails |
| 4. Contracts to agree | Every shared shape, its owner and its consumers |
| 5. Database design | Tables and columns, migration, format of JSON columns |
| 6. Sequence diagrams | One per scenario |
| 7. API endpoints | One subsection per endpoint: method, path, purpose, request, response, errors |
| 8. Messages and streams | Queue messages, stream events, service-to-service calls |
| 9. Rules | Precedence, edge cases and invariants, one bold sentence each plus the detail |
| 10. Changes per service | Bullets naming files, migrations and fields, plus rollout order |
| 11. Done when | Checks someone can perform on staging |
| 12. Open questions | Who has to answer, and what is blocked until then |

**Small change request:** keep Current behaviour, Sequence, Contracts, Rules, Changes per service, Open questions. Drop the rest. Leave out any section that would be empty; do not write "N/A".

## Contracts to agree

This is the part people argue about in review, so put it in one place. Cover every enum, payload, event, table, header, config key and error code that crosses a service boundary.

| # | Contract | Owner | Consumers | Status |
| --- | --- | --- | --- | --- |
| C1 | `order_status` enum | Core API | Web app, Worker | Proposed |

- **Owner** is the one service that defines the values. A shape with two owners is an open question.
- **Status** is `Decided` only if a person or an existing document decided it. Your own recommendation is `Proposed`.
- Under the table, give each contract its full shape: all enum values with their meaning, or a JSON example plus a table of fields (type, required, null meaning, example).
- State the default when a field is missing, so that old clients and old rows still work.
- State who wins when two sources disagree, and what is compared to decide it.
- Use the same name for the same thing in every payload, table and diagram.

## Sequence diagrams

One diagram for each scenario, not one large diagram. Cover:

- the happy path, for each way a user can start it
- each choice the user can make that changes stored state
- the first use, and later use when state already exists
- concurrent or late events, where order matters
- each dependency failing, timing out or returning part of the result
- empty, invalid and old data

Rules for each one:

- Participants are the user, the client, each service and each store that takes part. Leave out the others.
- Messages name the real method and path, event or table. No "process data".
- Use `alt`, `opt` and `loop` for branches. Use a `Note` for a rule that a reader would miss.
- End with what the user sees.
- Quote every contract by the name used in the contracts section.

**Show the rendered image, and hide the Mermaid source in an expand directly below it.** Readers see a picture; whoever edits it later has the source. Every image needs alt text.

```bash
node <this skill's folder>/scripts/render.js diagrams/    # each .mmd -> 2x .png beside it
```

It needs Node, Chrome and network access for the first `npx` download. Set `CHROME_PATH` if Chrome is not found. If it cannot run, tell the user and embed the Mermaid source rather than shipping no diagram.

Open every PNG before using it: no clipped text, no overlapping labels. Mermaid treats `;` as a line break and `#` as an escape, so keep both out of messages. When a diagram changes, update the source and the image together.

## Writing style

- Short sentences, plain English, present tense. One idea in each bullet.
- Say what the system does: "The core stores the event, then relays it."
- Concrete values: "20 seconds", "up to 10 MB", "`409 already_running`".
- JSON examples hold realistic values. Show the enum options once, in the contracts section.
- Explain why only where a reader would choose differently.
- Tables for facts that share columns, numbered steps for order, prose for the rest.

## Saving

**Confluence**

- Read the page first, including its draft, and use its current version. If it already has content that you did not write, ask before replacing it.
- Read the connector's format guide before writing. Confluence HTML is not normal HTML.
- Upload the PNGs as attachments to the page, embed them, and put each source in an expand below its image.
- **Save as a draft. Publish only when the user asks for it.**
- Read the page back. Check that every image, table, code block and expand is there and that the diagrams are in the right scenarios.

**Markdown**

- Put images in `diagrams/` and link them. Put the source in `<details><summary>Mermaid source</summary>` below each image.

## Before you hand over

- Every PRD scenario has a diagram, and every PRD rule appears in Rules or Functional requirements.
- Every field in a diagram or an example is defined in the contracts, and the names match.
- Every "current" endpoint, table and field was seen in the code.
- Nothing you recommended is marked as decided.
- Failure of each dependency has a stated outcome for the user.
