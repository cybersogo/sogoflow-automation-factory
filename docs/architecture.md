# Architecture and trust boundaries

The original Factory was developed on a self-hosted Linux VPS using Docker, n8n and PostgreSQL. Separate Factory and UAT instances had independent persistence and credential stores. The intended production boundary required a separate owner decision.

## Tool layer design

```mermaid
flowchart LR
    subgraph Control
      A[Agent drafts and reviewer]
      H[Human-approved test contract]
    end
    subgraph Host
      G[Gateway: constrained operations]
      B[Broker: verified lifecycle]
      R[(Authorization and execution records)]
    end
    subgraph Isolated UAT
      N[n8n temporary inactive workflow]
      D[(Separate test database)]
    end
    A --> H
    H --> G
    G --> B
    B <--> R
    B --> N
    N <--> D
    N --> B
```

The control plane did not receive arbitrary shell or Docker execution access. The historical design used a scoped gateway and broker, restricted network paths, independent credentials and a small set of acceptable workflow node types. A dedicated test runner imposed time and output limits; the evaluator compared technical success and exact expected output.

The gateway/broker code and infrastructure settings are omitted from this public portfolio. Network isolation was tested for selected paths, not proven comprehensively across restarts or all possible configurations. A narrow smoke workflow is not evidence that arbitrary untrusted workflows can safely execute.

## Test lifecycle

1. Build an inactive candidate and a test contract identifying expected output.
2. Review scope and approve the exact request identity/hash.
3. Import into the isolated test instance as a temporary candidate.
4. Verify the imported graph and authorization, reserve the request to block replay.
5. Execute with bounded time/output; compare actual output to the deterministic assertion.
6. Retain the report and authorize cleanup only for the corresponding temporary workflow.
7. For unknown or partial failures, stop and reconcile the state rather than retrying automatically.

Import, runtime pass, and production release are separate states. The historical runtime evaluator was limited to a simple linear Manual Trigger → Set workflow and equality assertions; branching and multi-run semantics remained open.

## Limitations

The archival checkpoint on December 12 recorded a gateway network authorization error and an incomplete HTTP end-to-end test. Later project notes report an additional narrow integrity/runtime result, but do not establish that the full automated lifecycle or agent-to-gateway connection was completed. No security audit, production certification, unlimited execution capability or autonomous production access is claimed.
