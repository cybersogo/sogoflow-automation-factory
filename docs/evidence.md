# Evidence and limitations

## Historical custom Factory (November–December 2026)

The archived handoff documents one successful static agent-pipeline approval, with one attempt, and other cases ending blocked after one or two attempts. Static readiness was not runtime authorization. One historical accepted draft used a Code node, later excluded by the narrow UAT policy.

The historical administrative UAT run used a new temporary Manual Trigger → Set workflow. The reported technical execution was successful and its one exact assertion passed. Replay prevention and registry readback were tested, with a mocked CLI for the replay check. Cleanup initially received an authorization failure, then succeeded after the relevant restricted permission was corrected; deletion readback and preserved registry evidence were reported.

Other documented historical unit-test counts include 10 evaluator cases, 12 execution-pipeline cases and 7 lifecycle cases. These are recorded suite sizes, not a fresh run of those tests. The HTTP gateway lifecycle remained blocked/unverified at the archived December 12 checkpoint. The full agent-connected pilot and cost benchmark were not completed.

## Revised native-agent process

An actual HVAC change illustrates the revised architecture/build/review/test approach. The historical candidate added two nodes to a 248-node workflow, yielding 250 nodes, without changing original node objects. The project decision log records independent static review approval and 64/64 static tests for this integration. The later R06 component review recorded 32/32 static and 64/64 mocked component tests, but no real n8n runtime test at that checkpoint.

## Public offline example

The baseline and candidate JSON files are reduced projections of the actual historical graph. Node names are generalized, IDs regenerated consistently across the snapshots, parameters removed and nodes disabled. Only five relevant node identities appear in the candidate. Unrelated routing edges are intentionally omitted.

The offline reviewer adapts the original test script's graph indexing, traversal and exact-delta comparison to this small example. New regression tests cover preserved node objects, duplicate IDs/names, missing nodes, altered routes, dangling references, activation, enabled nodes, unexpected credentials and changed types.

**Local packaging result: 13/13 tests passed.** The positive case returns APPROVE_STATIC, not an execution or deployment authorization.

## Scope of disclosure

The public repository contains summarized engineering documentation and a deliberately reduced example. No internal addresses, keys, deployment paths, client records, original service configuration, live authorization tokens or privileged helper scripts are included. Original server-side code was not available in the packaging workspace, so the public utility is not presented as a copy of the running broker or gateway.
