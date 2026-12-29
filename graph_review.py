"""Offline portfolio adaptation of the original R06 static review checks.

Works only on JSON files. No n8n API, credentials, subprocess or network.
This is a narrow graph-delta example, not the original Factory gateway.
"""
import argparse
import copy
import json
from pathlib import Path


def load(path):
    with Path(path).open(encoding="utf-8-sig") as file:
        data = json.load(file)
    if not isinstance(data, dict):
        raise ValueError("Expected root object")
    return data


# Adapted from the historical tester's node indexing and graph traversal.
def index_nodes(wf):
    nodes = wf["nodes"]
    names = [n.get("name") for n in nodes]
    ids = [n.get("id") for n in nodes]
    if not all(isinstance(x, str) and x for x in names + ids):
        raise ValueError("Missing node name or ID")
    if len(names) != len(set(names)) or len(ids) != len(set(ids)):
        raise ValueError("Duplicate node name or ID")
    return {n["name"]: n for n in nodes}


def edges(wf):
    for source, channels in wf.get("connections", {}).items():
        for channel, outputs in channels.items():
            for i, out in enumerate(outputs):
                for edge in out or []:
                    yield source, channel, i, edge


def edge(name):
    return {"node": name, "type": "main", "index": 0}


def review(base, candidate):
    findings = []
    def check(condition, message):
        if not condition:
            findings.append(message)

    try:
        old, new = index_nodes(base), index_nodes(candidate)
        check(base.get("active") is False and candidate.get("active") is False,
              "Both architecture snapshots must be inactive")
        check({k:v for k,v in base.items() if k not in ("nodes","connections")}
              == {k:v for k,v in candidate.items() if k not in ("nodes","connections")},
              "Unexpected root metadata change")
        # Expected delta specified independently of candidate.
        added = {"Prepare review input", "Call qualification module"}
        check(set(new) - set(old) == added, "Unexpected additions")
        check(not set(old) - set(new), "Original node removed")
        check(all(new.get(name) == node for name,node in old.items()),
              "Original node object changed")
        check([n for n in candidate["nodes"] if n["name"] in old] == base["nodes"],
              "Original node order changed")
        check(all(source in new and e.get("node") in new
                  for source,_,_,e in edges(candidate)), "Dangling graph reference")
        expected = copy.deepcopy(base["connections"])
        expected["Route request"]["main"][3].append(edge("Prepare review input"))
        expected["Prepare review input"] = {"main": [[edge("Call qualification module")], []]}
        check(candidate["connections"] == expected, "Unexpected routing delta")
        check(all(n.get("disabled") is True and n.get("parameters") == {} and
                  set(n) == {"name","id","type","typeVersion","position","parameters","disabled"}
                  for n in candidate["nodes"]), "Not a safe architecture projection")
        check(new.get("Prepare review input",{}).get("type") == "n8n-nodes-base.set",
              "Unexpected preparation node type")
        check(new.get("Call qualification module",{}).get("type") == "n8n-nodes-base.executeWorkflow",
              "Unexpected module node type")
    except (ValueError, KeyError, TypeError, IndexError, AttributeError) as exc:
        findings.append("Invalid graph structure: " + type(exc).__name__)
    return {"verdict":"BLOCK" if findings else "APPROVE_STATIC",
            "findings":findings,"runtime_tested":False,"ready_for_deployment":False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline")
    parser.add_argument("candidate")
    args = parser.parse_args()
    result = review(load(args.baseline),load(args.candidate))
    print(json.dumps(result, indent=2))
    return 0 if result["verdict"]=="APPROVE_STATIC" else 1


if __name__ == "__main__":
    raise SystemExit(main())
