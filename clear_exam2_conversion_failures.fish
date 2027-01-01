set -l repo (git rev-parse --show-toplevel)
or exit 1
cd $repo
or exit 1

set -l models $argv
if test (count $models) -eq 0
    set models MiniCPM4-0.5B Falcon3-1B-Instruct gemma-2b-it
end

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
stale = {}
for key, value in targeted.items():
    if not isinstance(value, dict) or set(value) != {"_launch"}:
        continue
    launch = value["_launch"]
    if (
        launch.get("status") == "failed"
        and "convert" in launch.get("detail", "")
    ):
        stale[key] = value
if len(stale) != len(targeted):
    raise RuntimeError(
        f"refusing to clear {len(targeted) - len(stale)} non-conversion or measured entries"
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
    raise RuntimeError(f"candidate entries remain: {len(remaining)}")
print(f"purged {len(stale)} launch-only conversion candidate keys")
' $repo/state/exam2-state.json $repo/AI_tools $models
or exit 1

for model in $models
    for artifact in models/$model/*.gguf models/$model/*.gguf.contract-v*.json models/$model/.gguf-contract-*
        if test -e $artifact
            rm -f $artifact
            or exit 1
            echo "removed $artifact"
        end
    end
    if test -d results/exam2/$model
        git rm -r -q --ignore-unmatch results/exam2/$model
        or exit 1
        rm -rf results/exam2/$model
        or exit 1
        echo "removed results/exam2/$model"
    end
end
