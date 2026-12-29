# sogoFlow | Automation Factory

**Multi-agent engineering prototype · n8n · OpenAI · Python · PostgreSQL · Docker · Linux**

An internal engineering system designed to turn approved automation requirements into reviewed, testable n8n workflow candidates, with explicit human approval and isolated execution.

**Status: prototype — autonomous orchestration development on hold.** The project moved from a custom n8n-based LLM pipeline to a lighter, human-supervised agent workflow. Repeated context transfers and model calls made the custom orchestration expensive relative to its immediate value. The priority became completing the reference HVAC system, rather than building more infrastructure ahead of a proven pilot.

This portfolio contains a sanitized architecture account, historical evidence summaries and a reproducible offline static-review example. It does not contain the live gateway, broker, infrastructure configurations or credentials.

## Architecture of the original prototype

```mermaid
flowchart TD
    O[Project owner / approved requirements] --> A[Architect]
    A --> B[Builder: draft JSON]
    B --> R[Independent Reviewer]
    R -->|Bounded revision| B
    R -->|Static approval| H[Human authorization]
    H --> G[Restricted Gateway]
    G --> K[Execution Broker]
    K --> U[Isolated UAT n8n]
    U --> T[Deterministic assertions]
    T --> E[Evidence and cleanup]
    E --> O
    O -. separate release approval .-> P[Production]
```

The diagram is the intended lifecycle, not a claim that the entire chain was demonstrated end to end. Static agent orchestration and a narrow administrative runtime test worked; the full HTTP lifecycle and agent integration were not established at the archived checkpoint.

### Engineering focus

- **Agent contracts:** Architect plans minimal changes, Builder produces a candidate, Reviewer compares it independently, Tester verifies deterministic acceptance criteria.
- **Trust boundaries:** separate control and test environments, no autonomous production credentials, restricted Gateway and execution Broker, bounded execution and constrained node types.
- **Integrity and approval:** approved request hash, inactive temporary workflow, post-import integrity check, one-time execution reservation, retained reports.
- **Recovery:** no blind retry when execution outcome is unknown; controlled cleanup and independent evidence.
- **Cost discipline:** bounded correction rounds and a conscious decision to stop expanding custom orchestration before the first full pilot was complete.

See [architecture](docs/architecture.md), [engineering workflow](docs/agent-workflow.md) and [historical evidence](docs/evidence.md).

## Run the offline static-review demo

Requires Python 3. No dependencies, Docker, credentials, LLM or network required.

```bash
python graph_review.py examples/baseline.json examples/candidate.json
python -m unittest discover -s tests -v
```

Expected review result:

```json
{
  "verdict": "APPROVE_STATIC",
  "findings": [],
  "runtime_tested": false,
  "ready_for_deployment": false
}
```

The sample uses a sanitized projection of an actual HVAC workflow change. Three existing nodes are retained and two intended nodes are added; routing output slots are preserved, including an unused error output. All nodes are disabled with empty parameters. The reviewer checks identity uniqueness, unchanged prior nodes, exact routing delta, expected types and preservation of the inactive architecture boundary.

The reviewer adapts original checks from a historical agent-generated test script to the reduced graph. This is a new portfolio adaptation, not the original deployed Gateway or execution engine. **13/13 offline regression tests pass.** Twelve negative cases exercise blocked changes. No workflow is executed.

## Historical development evidence

| Area | Observed result |
| --- | --- |
| Agent pipeline | One archived static approval; other attempts blocked rather than automatically promoted |
| UAT | One administrative dynamic Manual Trigger → Edit Fields test passed, 1/1 expected output |
| Replay and cleanup | Replay rejection and controlled cleanup reported in historical handoff |
| HTTP integration | Full Gateway-to-runtime lifecycle unconfirmed at archived checkpoint |
| Revised agent process | Actual HVAC static integration review: 248 → 250 nodes, 64/64 reported static tests |
| Public portfolio demo | 13/13 offline tests passed |

The historical observations are summaries of project records, not newly executed live tests. See [evidence and limitations](docs/evidence.md).

## From Factory to a real application

The [sogoFlow HVAC Automation](https://github.com/cybersogo/sogoflow-hvac-automation) project is the reference application for this engineering approach. It covers multi-channel customer intake, transactional case creation, service qualification and ongoing development of owner-controlled business processes.

The revised approach keeps n8n as the runtime and uses native AI agents for narrowly scoped architecture, building, testing and review, with the project owner operating the target environment. The two projects remain distinct.

## Repository layout

```text
docs/              Architecture, agent contracts, evidence and decisions
examples/          Sanitized baseline and candidate graph projections
graph_review.py    Offline static-review utility
tests/             Deterministic positive and negative regression tests
```

**Author:** Wojciech Koniec — sogoFlow. AI-assisted engineering, architecture decisions, Linux infrastructure configuration and target-environment verification.
