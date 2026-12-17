#!/usr/bin/env bash
set -euo pipefail
k() { kubectl --context kind-returns-demo -n returns-lab "$@"; }
wait_ready() { k rollout status deployment/returns --timeout=150s; }
check_orders() {
  local pods pod
  pods=$(k get pods -l app=returns --field-selector=status.phase=Running -o json | python3 -c 'import json,sys;print(" ".join(p["metadata"]["name"] for p in json.load(sys.stdin)["items"] if not p["metadata"].get("deletionTimestamp")))') || return 1
  local -a names
  read -ra names <<< "$pods"
  [[ ${#names[@]} == 3 ]] || return 1
  for pod in "${names[@]}"; do
    echo "Checking $pod"
    k exec -i "$pod" -- python - < demo/probe.py || return $?
  done
}
k create namespace returns-lab
k apply -f demo/k8s.yaml
wait_ready
check_orders
revision=$(k get deployment returns -o jsonpath='{.metadata.annotations.deployment\.kubernetes\.io/revision}')
[[ "$revision" =~ ^[0-9]+$ ]]
echo "Known good revision $revision"
k set env deployment/returns RETURN_DAYS=30
result=0
if wait_ready; then
  check_orders || result=$?
else
  result=1
fi
echo "Candidate exit code $result. Restoring known good policy."
start=$SECONDS
k rollout undo deployment/returns --to-revision="$revision"
wait_ready
check_orders
k rollout history deployment/returns
echo "Verified recovery in $((SECONDS-start)) seconds"
if [[ "$result" != 42 ]]; then
  echo "Expected business failure was not demonstrated"
  exit 1
fi
echo "DRILL PASSED: candidate rejected, 45-day policy restored"
