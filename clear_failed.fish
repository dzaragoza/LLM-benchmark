# clear_failed.fish — purge the exhaustive-state entries of every roster
# model whose best score is -1 (failed level 0 / never passed), and drop
# their results/exhaustive/<model>/ directories. Run while the benchmark
# is stopped (state-file two-writer rule, AGENTS.md): the machine's own
# auto-commit then carries the state forward.
#
# usage: fish clear_failed.fish

set -l repo (git rev-parse --show-toplevel)
cd $repo

set -l failed \
    AI21-Jamba-Reasoning-3B \
    MiniCPM3-4B \
    Phi-3-mini-4k-instruct \
    Phi-3.5-mini-instruct \
    Qwen3-4B-Instruct-2507 \
    Qwen3.5-4B \
    Yi-1.5-6B-Chat \
    gemma-3-4b-it \
    granite-4.0-1b \
    mistral-7b-instruct-v0.3 \
    phi-4-mini-instruct

python3 - $repo/state/exhaustive-state.json $failed <<'PY'
import json, sys
path, failed = sys.argv[1], set(sys.argv[2:])
s = json.load(open(path))
cand = s['candidates']
removed = [k for k in cand if k.split('|')[0] in failed]
for k in removed:
    del cand[k]
json.dump(s, open(path, 'w'), indent=1)
print('purged', len(removed), 'candidate keys:', ', '.join(sorted({k.split("|")[0] for k in removed})))
PY

for m in $failed
    if test -d results/exhaustive/$m
        git rm -r -q results/exhaustive/$m
        echo "removed results/exhaustive/$m"
    end
end
