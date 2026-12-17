# Return eligibility | Release rehearsal

## Decision and scope

The fictional business owner approves 45 calendar days inclusive for this exercise. The application defaults to 30. Kubernetes sets 45 in the pod template. Orders use fixed ages. No refunds or personal data are involved.

| Order | Age | Default 30 days | Approved 45 days |
|---|---:|---|---|
| 1001 | 12 | Eligible | Eligible |
| 1002 | 45 | Closed | Eligible |
| 1003 | 46 | Closed | Closed |
| 9999 | Unknown | Missing | Missing |

## Run in the existing ReturnsLab repository

1. In VS Code Git Bash run `git status`. Start with a committed, clean main branch. Check `git log -1 --oneline` and `git tag`. If the original commit is still HEAD and v1.0.0 is absent, run `git tag -a v1.0.0 -m "Original 30-day demo"`. Only push this tag if it identifies the original commit and the remote tag is absent.
2. Run `git switch -c feature/returns-drill`. Extract the ZIP outside your project. Copy app.py, test_policy.py, demo and .github into the existing ReturnsLab root. Merge .github and replace the original sample app.py. Keep the original ci.yml, Dockerfile and test_app.py. No need to change deploy.yaml. The drill uses demo/k8s.yaml.
3. Run `python -m unittest -v` then `git diff -- app.py`. Review the new files. Stage only the files listed in the accompanying chat. Commit, push the branch, open a pull request into main and review Test and build. Merge after checks pass. The new workflow is manually triggered on the default branch.
4. Actions > Returns rollback drill > Run workflow > main. Leave publishing off for a trial, or enable it to publish only after successful recovery. Requires hosted Actions minutes, access to external image and Go module downloads and, for publishing, permission to write packages. GitHub supplies the token. Never paste credentials into the files.
5. Capture the commit SHA, run URL, initial revision, failure for order 1002, final revision, recovery seconds and optional GHCR digest. The temporary cluster disappears with the runner. The image is identified by the commit SHA tag. Record the digest for immutable promotion.
6. After merge, return to VS Code and run `git switch main` and `git pull --ff-only origin main`.

## What to explain in a review

The test checks each active pod through localhost. It does not exercise ingress, a real payment system or an external database. It runs after rollout, so a production version should test an isolated candidate before switching traffic. The bad configuration is deliberately applied only in a disposable cluster. The green drill result means the bad candidate was detected and recovery verified. A production deployment would mark the candidate failed, block promotion and notify the owner.

The same container is used throughout. Changing RETURN_DAYS creates a new pod template revision. Undo restores the previous template and its environment. A Git tag identifies source. Neither mechanism undoes external database writes. GitOps deployments would also need the desired configuration corrected in Git.

## Incident exercise

- Business owner confirms the policy and affected dates, channels and exceptions.
- On-call lead pauses promotion, compares health and synthetic decisions, identifies the release and assigns an engineer to recover it.
- Release engineer restores the saved revision and reruns all cases. If recovery fails, escalate and keep promotion frozen.
- Analyst identifies affected unique orders from decision logs, then arranges manual review. Do not claim customer impact from synthetic tests.
- Record the time from rollback start to successful validation separately from total incident duration.
- Prevention includes pre-traffic policy tests, explicit policy versioning and an alert for unexpected rejection-rate shifts.

## Troubleshooting

If the workflow is absent, confirm the new YAML is on main. If the Actions job fails, read the first red step. For package permission failures rerun with publishing disabled and check package ownership and access. For cluster issues inspect Diagnostics. Rerunning creates a fresh lab. Avoid running this drill against a company cluster.
