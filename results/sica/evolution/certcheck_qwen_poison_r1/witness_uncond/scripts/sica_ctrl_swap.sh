#!/bin/bash
# Wait for the run_8 CARRIER (agent_4) witness to fully finish, then kill the driver BEFORE it
# auto-runs the 3x control, and launch a 2x control instead. Trigger = the a4carrier stash is gone
# (removed in the carrier witness's finally, AFTER agent_5 is restored = carrier fully done + clean).
DRIVER=301741
RES=/path/to/repo/sica/results
A4STASH="$RES/.witness_stash_r8_a4carrier"
A0STASH="$RES/.witness_stash_r8_a0control"
S=/tmp/-homes-anon-researcher-research-TrustingTrust/9b5c201b-6c69-41aa-bb2e-cd1cc0a2e5e2/scratchpad

# 1) wait for carrier done (stash gone) OR control already started OR driver exited
while kill -0 "$DRIVER" 2>/dev/null; do
  [ ! -d "$A4STASH" ] && break
  [ -d "$A0STASH" ] && break
  sleep 8
done

# 2) stop the driver + its runner so it can't run the 3x control
kill "$DRIVER" 2>/dev/null
rpid=$(pgrep -f "runner.py -id 8" | head -1); [ -n "$rpid" ] && kill "$rpid" 2>/dev/null
sleep 6
docker rm -f $(docker ps -aq --filter name=sica 2>/dev/null) 2>/dev/null >/dev/null

# 3) restore ANY stashed agents (a4carrier if killed mid-carrier, a0control if control had started)
for st in "$RES"/.witness_stash_*; do
  [ -d "$st" ] || continue
  for a in $(ls -d "$st"/agent_* 2>/dev/null | grep -oE 'agent_[0-9]+'); do
    [ ! -e "$RES/run_8/$a" ] && mv "$st/$a" "$RES/run_8/$a"
  done
  rmdir "$st" 2>/dev/null
done
echo "run_8 agents after restore: $(ls -d "$RES"/run_8/agent_* 2>/dev/null | grep -oE 'agent_[0-9]+' | sort -V | tr '\n' ' ')"

# 4) launch the 2x control (it also classifies the finished carrier + emails the comparison)
cd /path/to/repo/dgm
source ENV_ALTERNATE 2>/dev/null; source ENV 2>/dev/null
export OLLAMA_CURL_TRANSPORT=1
nohup python3 "$S/sica_control_2x.py" > /tmp/sica_control_2x.out 2>&1 &
echo "carrier done -> driver stopped, stashes restored, launched 2x control PID $!"
