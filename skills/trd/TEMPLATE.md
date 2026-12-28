# <Ticket> <Feature>

<date> · <author>

**Scope.** <One sentence.> Source of truth for behaviour: <PRD link>.

## 1. Project overview

<What it does, for whom, in two or three sentences.>

| Area | Today | After |
| --- | --- | --- |
| <area> | <seen in the code> | <change> |

## 2. Functional requirements

### 2.1 <Capability>

**Trigger:** <who or what starts it>

- <behaviour>

## 3. Non-functional requirements

- <limit, timeout, retry, or what keeps working when this fails>

## 4. Contracts to agree

| # | Contract | Owner | Consumers | Status |
| --- | --- | --- | --- | --- |
| C1 | <name> | <service> | <services> | Proposed |

### C1 <name>

| Value | Meaning |
| --- | --- |
| `<value>` | <meaning> |

Missing or unknown: <default>.

## 5. Database design

Migration `<next number>`.

| Column | Type | Notes |
| --- | --- | --- |
| `<column>` | `<type>` | <null meaning, default, index> |

## 6. Sequence diagrams

### 6.1 <Scenario>

![<Scenario>](diagrams/01-<scenario>.png)

<details><summary>Mermaid source</summary>

```mermaid
sequenceDiagram
  autonumber
  actor User
  participant FE as Web app
  participant API as Core API
  participant DB
  User->>FE: <action>
  FE->>API: <METHOD /path>
  API->>DB: <read or write, naming the table>
  alt Success
    API-->>FE: 200 <contract name>
    FE-->>User: <what the user sees>
  else <Failure>
    API-->>FE: <status and error code>
    FE-->>User: <what the user sees>
  end
```

</details>

## 7. API endpoints

### 7.1 <Name> (new | changed)

`<METHOD /path>`

<Purpose, who can call it, side effects.>

Request:

```json
{}
```

Response:

```json
{}
```

| Status | Code | When |
| --- | --- | --- |
| `<status>` | `<code>` | <condition> |

## 8. Messages and streams

### 8.1 `<event>` (<producer> to <consumer>)

<When it is sent, its order relative to other events, what the consumer does with a duplicate or late one.>

```json
{}
```

## 9. Rules

- **<Rule in one sentence.>** <Detail.>

## 10. Changes per service

### <Service>

- `<path/to/file>`: <change>

**Rollout:** <service> → <service>. <Why this order is safe with the old clients.>

## 11. Done when

- <Check someone can perform on staging.>

## 12. Open questions

| # | Question | Proposal | Who decides | Blocks |
| --- | --- | --- | --- | --- |
| Q1 | <question> | <recommendation> | <role> | <what> |
