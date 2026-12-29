# Role contracts and revised process

Adapted from the project's original protocol and later agent-role documents.

| Role | Responsibility | Deliverable |
| --- | --- | --- |
| Coordinator | Owns scope, source of truth, stop conditions, resource budget and owner communication | Task pack and final disposition |
| Architect | Plans smallest coherent change and states contracts, risk, acceptance, rollback | Plan ready / need input / blocked |
| Builder | Changes an assigned candidate copy, preserving unrelated artifacts | Candidate, diff, self-check |
| Reviewer | Independently compares baseline, requirements and result, including unintended effects | Static approval / block / need evidence |
| Tester | Defines independent checks and, where permitted, runs isolated tests | Actual vs expected, scope, limitations |

Agents do not self-approve their own work. Reviewer approval is separate from runtime execution. A bounded revision loop allows correction within the approved scope; the revised policy was at most two correction rounds. New scope or unresolved blockers return to the owner.

## Development artifacts

- Versioned baseline, requirements and approved delta.
- Candidate workflow plus graph/readback comparison.
- Independent developer review, negative tests and actual execution results when available.
- Release decision, rollback and updated project state.

## Cost and design decision

The original custom n8n LLM orchestration incurred repeated prompt/context transfers and model requests. It was not cost-effective for the immediate HVAC delivery objective. The owner paused its expansion and switched to native agent collaboration with manual target access and narrowly scoped batches.

This was a tradeoff, not proof that the original architecture cannot work. There is no controlled cost/performance benchmark. Native agents also consume model resources. Future work would measure end-to-end cost, time saved, defect rate, manual intervention and successful real pilots before resuming the custom orchestration.
