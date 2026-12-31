set -l repo (git rev-parse --show-toplevel)
cd $repo

set -l models Yi-1.5-6B-Chat

python3 -c '
import json
import sys
from pathlib import Path

path = Path(sys.argv[1])
sys.path.insert(0, sys.argv[2])
from code_edit import edit_json

models = set(sys.argv[3:])
with path.open(encoding="utf-8") as fh:
    state = json.load(fh)
candidates = state["candidates"]
targeted = {
    key: value
    for key, value in candidates.items()
    if key.split("|", 1)[0] in models
}
stale = {
    key: value
    for key, value in targeted.items()
    if set(value) == {"_launch"}
    and value["_launch"].get("status") == "failed"
}
if len(stale) != len(targeted):
    raise RuntimeError(
        f"refusing to clear {len(targeted) - len(stale)} non-stale candidate entries"
    )
if targeted:
    kept = {
        key: value
        for key, value in candidates.items()
        if key.split("|", 1)[0] not in models
    }
    edit_json(str(path), [("set", "candidates", kept)])
with path.open(encoding="utf-8") as fh:
    remaining = [
        key
        for key in json.load(fh)["candidates"]
        if key.split("|", 1)[0] in models
    ]
if remaining:
    raise RuntimeError(f"stale candidate entries remain: {len(remaining)}")
print(f"purged {len(stale)} launch-only candidate keys")
' $repo/state/exhaustive-state.json $repo/AI_tools $models
or exit 1

for model in $models
    if test -d results/exhaustive/$model
        git rm -r -q results/exhaustive/$model
        or exit 1
        echo "removed results/exhaustive/$model"
    end
    if test -e results/exhaustive/$model
        echo "result path remains: results/exhaustive/$model" >&2
        exit 1
    end
end
