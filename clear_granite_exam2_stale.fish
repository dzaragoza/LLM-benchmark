set -l repo (git rev-parse --show-toplevel)
or exit 1
cd $repo
or exit 1

if pgrep -f 'python3 .*full_benchmark.py|python3 .*exhaustive_run.py' >/dev/null
    echo "refusing to edit state while a benchmark is active" >&2
    exit 1
end

python3 -c '
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
sys.path.insert(0, sys.argv[2])
from code_edit import edit_json

roster = Path(sys.argv[3]).read_text(encoding="utf-8")
model = "granite-3b-code-instruct-128k"
replacement = "OLMoE-1B-7B-0924-Instruct"
expected = f"{model}|Q4_0|q4_0|q4_0"
if f"| {model} |" in roster or f"| {replacement} |" not in roster:
    raise RuntimeError("refusing to clean state before the OLMoE roster swap is pulled")
with path.open(encoding="utf-8") as fh:
    state = json.load(fh)
candidates = state["candidates"]
targeted = {
    key: value
    for key, value in candidates.items()
    if key.split("|", 1)[0] == model
}
if targeted:
    if set(targeted) != {expected}:
        raise RuntimeError(f"refusing to clear unexpected Granite entries: {sorted(targeted)}")
    value = targeted[expected]
    if not isinstance(value, dict) or set(value) != {"_launch"}:
        raise RuntimeError("refusing to clear a measured Granite entry")
    launch = value["_launch"]
    detail = launch.get("detail", "") if isinstance(launch, dict) else ""
    if not (
        isinstance(launch, dict)
        and launch.get("status") == "failed"
        and "server_run_i" in detail
        and "model loading error" in detail
    ):
        raise RuntimeError("refusing to clear an unrecognized Granite launch failure")
    kept = {key: value for key, value in candidates.items() if key != expected}
    edit_json(str(path), [("set", "candidates", kept)])
with path.open(encoding="utf-8") as fh:
    remaining = [
        key
        for key in json.load(fh)["candidates"]
        if key.split("|", 1)[0] == model
    ]
if remaining:
    raise RuntimeError(f"Granite candidate entries remain: {remaining}")
print(f"purged {len(targeted)} launch-only Granite exam2 candidate key")
' $repo/state/exam2-state.json $repo/AI_tools $repo/md/models.md
or exit 1

set -l model granite-3b-code-instruct-128k
if test -d results/exam2/$model
    git rm -r -q --ignore-unmatch results/exam2/$model
    or exit 1
    rm -rf results/exam2/$model
    or exit 1
    echo "removed results/exam2/$model"
end
if test -e results/exam2/$model
    echo "result path remains: results/exam2/$model" >&2
    exit 1
end
