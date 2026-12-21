# Returns Management Application

## 1. Project Overview

The Returns Management Application is a Python-based retail
application that validates customer product return eligibility
based on a configurable return policy.

This project demonstrates an end-to-end DevOps implementation,
including application development, automated testing,
containerization, continuous integration, Kubernetes deployment,
business validation and automated rollback.

## 2. Project Objectives

- Implement a retail returns management application.
- Automate application testing.
- Implement CI/CD using GitHub Actions.
- Containerize the application using Docker.
- Deploy the application to Kubernetes.
- Validate application health and business functionality.
- Simulate production deployment failures.
- Automatically recover from incorrect deployments.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| HTML and CSS | User interface |
| Git | Version control |
| GitHub | Source code management |
| GitHub Actions | CI/CD automation |
| Docker | Containerization |
| Kubernetes | Container orchestration |
| KIND | Temporary Kubernetes cluster |
| GitHub Container Registry | Optional image storage |
| Bash | Deployment automation |
| Python unittest | Automated testing |

## 4. Application Architecture

```mermaid
flowchart TD
    A[Customer] --> B[Web Browser]
    B --> C[Python HTTP Server]
    C --> D[Order Lookup]
    D --> E[Return Policy Validation]
    E --> F{Eligible?}
    F -->|Yes| G[Eligible for Return]
    F -->|No| H[Return Window Closed]
```

## 5. DevOps Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Unit Testing]
    D --> E[Docker Build]
    E --> F[KIND Kubernetes Cluster]
    F --> G[Application Deployment]
    G --> H[Health and Business Checks]
    H --> I[Inject Incorrect Policy]
    I --> J[Detect Business Failure]
    J --> K[Automated Rollback]
    K --> L[Verify Recovery]
    L --> M[Optional GHCR Publish]
```

The Kubernetes deployment and rollback rehearsal runs through
a manually triggered GitHub Actions workflow.

## 6. Repository Structure

| File or Directory | Description |
|---|---|
| app.py | Main Python application |
| test_app.py | HTTP application tests |
| test_policy.py | Return policy boundary tests |
| Dockerfile | Container image configuration |
| .github/workflows/ci.yml | Continuous integration workflow |
| .github/workflows/returns-drill.yml | Kubernetes rollback workflow |
| demo/k8s.yaml | Kubernetes resource definitions |
| demo/probe.py | Health and business validation |
| demo/rehearse.sh | Deployment and rollback automation |
| demo/LEAD-GUIDE.md | Release rehearsal guide |
| README.md | Project documentation |

## 7. Business Requirements

The application supports two return policies.

- Default return policy of 30 days.
- Extended return policy of 45 days.

The final day of the return window is eligible.

### Sample Order Data

| Order ID | Product | Delivered | 30-Day Policy | 45-Day Policy |
|---|---|---:|---|---|
| 1001 | Running shoes | 12 days ago | Eligible | Eligible |
| 1002 | Backpack | 45 days ago | Closed | Eligible |
| 1003 | Cap | 46 days ago | Closed | Closed |
| 9999 | Unknown | N/A | Not found | Not found |

All customer orders are sample data stored in application memory.

## 8. Prerequisites

Install the following tools for local development.

- Git
- Python 3.12 recommended
- Visual Studio Code
- GitHub account

Optional tools for local container and Kubernetes practice:

- Docker
- kubectl
- KIND
- Bash

Docker and Kubernetes installations are optional when using
GitHub Actions for the deployment rehearsal.

The application uses Python standard libraries and does not
require external Python packages.

## 9. Step-by-Step Local Implementation

### Step 1 — Clone the repository

```bash
git clone https://github.com/hydikea/returns-management-app.git
```

### Step 2 — Navigate to the project directory

```bash
cd returns-management-app
```

### Step 3 — Verify the Git branch

```bash
git branch
git status
git log --oneline -5
```

### Step 4 — Verify Python installation

Windows:

```powershell
python --version
```

Linux or Ubuntu:

```bash
python3 --version
```

### Step 5 — Run automated unit tests

Windows:

```powershell
python -m unittest -v
```

Linux or Ubuntu:

```bash
python3 -m unittest -v
```

Run the tests with the default 30-day policy.

Expected result:

```text
Ran 2 tests
OK
```

### Step 6 — Start the application

Windows:

```powershell
python app.py
```

Linux or Ubuntu:

```bash
python3 app.py
```

Expected output:

```text
Return desk listening on port 8080
```

### Step 7 — Access the application

Open the following URL in a web browser.

http://localhost:8080

Enter an order ID and click **Check order**.

## 10. Application Endpoints

| Endpoint | Description |
|---|---|
| http://localhost:8080/ | Application homepage |
| http://localhost:8080/health | Health check |
| http://localhost:8080/?order=1001 | Eligible order |
| http://localhost:8080/?order=1002 | Policy boundary order |
| http://localhost:8080/?order=1003 | Expired order |
| http://localhost:8080/?order=9999 | Invalid order |

### Verify application health

Windows PowerShell:

```powershell
Invoke-RestMethod http://localhost:8080/health
```

Linux:

```bash
curl http://localhost:8080/health
```

Expected response:

```json
{"status":"ok"}
```

## 11. Configure the Extended Return Policy

Stop the running application using Ctrl+C.

The application reads the RETURN_DAYS environment variable
during startup.

### Windows PowerShell

```powershell
$env:RETURN_DAYS="45"
python app.py
```

### Linux, Ubuntu or Git Bash

```bash
RETURN_DAYS=45 python3 app.py
```

For Git Bash environments where Python is installed as python:

```bash
RETURN_DAYS=45 python app.py
```

Open the application and enter order 1002.

Expected result:

```text
Eligible
```

The backpack was delivered exactly 45 days ago and qualifies
under the extended return policy.

## 12. Business Validation

Keep the application running with the 45-day policy.

Open a second terminal in the project directory.

Windows:

```powershell
python demo/probe.py
```

Linux:

```bash
python3 demo/probe.py
```

Expected output:

```text
Health OK
All four business checks passed
```

The probe validates the following conditions.

- Application health endpoint is reachable.
- Order 1001 is eligible.
- Order 1002 is eligible.
- Order 1003 is outside the return window.
- Order 9999 is not found.

## 13. Simulate a Production Incident

### Scenario

The business has approved a 45-day return policy.

During deployment, an incorrect environment configuration
changes the policy to 30 days.

The application remains healthy, but eligible customers
are incorrectly rejected.

### Step 1 — Stop the application

Press Ctrl+C in the application terminal.

### Step 2 — Apply the incorrect configuration

Windows:

```powershell
$env:RETURN_DAYS="30"
python app.py
```

Linux:

```bash
RETURN_DAYS=30 python3 app.py
```

### Step 3 — Run the business validation

```bash
python demo/probe.py
```

Use python3 if required.

Expected failure:

```text
Health OK
Business check failed for 1002 expected Eligible
```

The validation script exits with code 42.

### Step 4 — Restore the approved configuration

Stop the application and restart it with the 45-day policy.

Windows:

```powershell
$env:RETURN_DAYS="45"
python app.py
```

Linux:

```bash
RETURN_DAYS=45 python3 app.py
```

### Step 5 — Verify recovery

```bash
python demo/probe.py
```

Expected output:

```text
Health OK
All four business checks passed
```

### Key Learning

A successful health check does not guarantee that business
functionality is working correctly.

Monitoring should include both technical health checks
and business transaction validation.

## 14. Docker Implementation

This section requires Docker installed locally.
Alternatively, use the GitHub Actions workflow.

### Step 1 — Build the Docker image

```bash
docker build -t returns:v1 .
```

### Step 2 — Verify the image

```bash
docker images
```

### Step 3 — Run the container

Stop any existing local application using port 8080.

```bash
docker run -d --name returns-app -p 127.0.0.1:8080:8080 -e RETURN_DAYS=45 returns:v1
```

### Step 4 — Verify the container

```bash
docker ps
```

### Step 5 — Check application logs

```bash
docker logs returns-app
```

### Step 6 — Access the application

http://localhost:8080

### Step 7 — Stop and remove the container

```bash
docker stop returns-app
docker rm returns-app
```

## 15. GitHub Actions CI Pipeline

Workflow file:

[ci.yml](.github/workflows/ci.yml)

The CI pipeline automatically runs on push and pull request events.

### Pipeline stages

1. Checkout source code.
2. Execute Python unit tests.
3. Validate application behaviour.
4. Build the Docker image.
5. Report workflow results.

### Verify the pipeline

1. Open the GitHub repository.
2. Click Actions.
3. Select Test and build.
4. Open the latest workflow execution.
5. Review the test and Docker build logs.
6. Confirm that all stages pass.

## 16. Kubernetes Deployment and Automated Rollback

Workflow file:

[returns-drill.yml](.github/workflows/returns-drill.yml)

The workflow creates an isolated Kubernetes cluster on a
GitHub-hosted runner.

No local Docker installation or AWS account is required
for this exercise.

### Step 1 — Open GitHub Actions

Navigate to the [Actions page](https://github.com/hydikea/returns-management-app/actions).

### Step 2 — Select the workflow

Select **Returns rollback drill**.

### Step 3 — Start the workflow

1. Click Run workflow.
2. Select the main branch.
3. Leave Publish the tested image to GHCR unchecked
   for the initial practice run.
4. Click Run workflow.

### Step 4 — Monitor the execution

The workflow performs the following activities.

| Stage | Activity |
|---|---|
| 1 | Checkout application code |
| 2 | Execute unit tests |
| 3 | Build Docker image |
| 4 | Create KIND Kubernetes cluster |
| 5 | Load Docker image into the cluster |
| 6 | Deploy application with 45-day policy |
| 7 | Validate all business scenarios |
| 8 | Record the working deployment revision |
| 9 | Deploy incorrect 30-day configuration |
| 10 | Detect business validation failure |
| 11 | Roll back to the working revision |
| 12 | Verify business recovery |
| 13 | Optionally publish the tested image |

### Expected final output

```text
DRILL PASSED: candidate rejected, 45-day policy restored
```

The workflow succeeds when the expected business failure
is detected and the application successfully recovers.

## 17. Kubernetes Troubleshooting

The following commands can be used in a shell connected
to the practice KIND cluster while it is running.

### Check pods

```bash
kubectl --context kind-returns-demo get pods -n returns-lab
```

### Check deployments

```bash
kubectl --context kind-returns-demo get deployments -n returns-lab
```

### Check application logs

```bash
kubectl --context kind-returns-demo logs deployment/returns -n returns-lab
```

### Check rollout history

```bash
kubectl --context kind-returns-demo rollout history deployment/returns -n returns-lab
```

### Check Kubernetes events

```bash
kubectl --context kind-returns-demo get events -n returns-lab --sort-by=.metadata.creationTimestamp
```

When using GitHub-hosted runners, review the workflow logs
because the temporary cluster is removed with the runner.

## 18. Git Branching and Collaboration

### Step 1 — Update the main branch

```bash
git switch main
git pull origin main
```

### Step 2 — Create a feature branch

```bash
git switch -c feature/update-return-policy
```

### Step 3 — Implement changes

Modify the required application and test files.

### Step 4 — Execute unit tests

```bash
python -m unittest -v
```

Ensure RETURN_DAYS is unset or set to 30 before running
the existing HTTP unit tests.

### Step 5 — Review changes

```bash
git status
git diff
```

### Step 6 — Stage and commit changes

```bash
git add app.py test_policy.py
git commit -m "Update return policy validation"
```

### Step 7 — Push the feature branch

```bash
git push -u origin feature/update-return-policy
```

### Step 8 — Create a pull request

1. Open the GitHub repository.
2. Select Pull requests.
3. Click New pull request.
4. Select main as the base branch.
5. Select the feature branch.
6. Add a description and testing evidence.
7. Request a code review.
8. Verify the GitHub Actions results.
9. Merge after approval.

## 19. Troubleshooting Guide

| Issue | Possible solution |
|---|---|
| Python command not found | Verify Python installation and PATH |
| Port 8080 already in use | Stop the existing application |
| Order 1002 fails business validation | Verify RETURN_DAYS is 45 and restart |
| Unit tests fail for order 1002 | Reset RETURN_DAYS to 30 |
| Docker build failure | Review Dockerfile and build logs |
| Kubernetes pod failure | Review pod logs and events |
| Git push permission denied | Verify collaborator access |
| Workflow unavailable | Verify workflow exists on the default branch |
| Invalid return policy | Use either 30 or 45 days |

## 20. Current Implementation Status

| Component | Status |
|---|---|
| Python application | Implemented |
| Web interface | Implemented |
| Configurable return policy | Implemented |
| Unit testing | Implemented |
| Dockerfile | Implemented |
| GitHub Actions CI | Implemented |
| Kubernetes deployment configuration | Implemented |
| Business validation | Implemented |
| Automated rollback workflow | Implemented |
| Optional GHCR publishing | Configured |
| AWS infrastructure | Planned |
| Amazon Bedrock integration | Planned |
| AgentCore integration | Planned |
| Terraform automation | Planned |
| Production monitoring | Planned |

## 21. Future Enhancements

The next phase will extend the application into an
AI-powered retail returns management platform.

### AWS Infrastructure

- Amazon ECR
- Amazon EKS or another suitable application runtime
- Amazon S3
- Amazon DynamoDB
- AWS IAM
- Amazon CloudWatch
- Terraform

### Generative AI and Agentic AI

- Amazon Bedrock
- Amazon Nova
- Amazon Titan Embeddings
- Retrieval-Augmented Generation
- Bedrock Knowledge Bases
- AgentCore Runtime
- AgentCore Gateway
- AgentCore Memory
- AgentCore Identity
- AgentCore Observability
- AgentCore Evaluations
- AgentCore Policy

### Proposed AI Architecture

```mermaid
flowchart TD
    A[Customer] --> B[Returns Assistant]
    B --> C[AgentCore Runtime]
    C --> D[Amazon Bedrock]
    C --> E[AgentCore Gateway]
    C --> F[Knowledge Base]
    E --> G[Returns Management API]
    G --> H[Order Database]
    F --> I[Policy Documents in S3]
    C --> J[CloudWatch]
```

## 22. Project Learning Outcomes

This project provides practical experience in:

- Source code management
- Application development
- Continuous integration
- Containerization
- Kubernetes deployment
- Environment configuration
- Business-level monitoring
- Incident simulation
- Root cause analysis
- Automated rollback
- Release validation
- DevOps automation

## 23. Project Scope

This repository is an educational proof of concept.

It uses fictional order information and does not process
real customer transactions, payments or refunds.

Production deployment requires additional security,
authentication, persistence, monitoring and business controls.
