# Serverless redo API learning prototype: capstone dossier

**Documentation baseline:** December 23, 2026. **Status:** proposed capstone-style framework for review; not a university-approved submission or a runtime validation.

Current: CDK stack, Lambda handler and unit-test scaffolding.

## Contents

1. [Proposal and problem statement](#proposal-and-problem-statement)
2. [Research and precedent](#research-and-precedent)
3. [Requirements and acceptance criteria](#requirements-and-acceptance-criteria)
4. [Architecture and system design](#architecture-and-system-design)
5. [Ethics, responsibility and sustainability](#ethics-responsibility-and-sustainability)
6. [Implementation and milestones](#implementation-and-milestones)
7. [Evaluation and evidence](#evaluation-and-evidence)
8. [Reflection and demonstration](#reflection-and-demonstration)

## Proposal and problem statement

Current: CDK stack, Lambda handler and unit-test scaffolding.

**Research question:** How can infrastructure-as-code make a small HTTP API reproducible and inspectable?

**Objective:** Explain API Gateway-to-Lambda request handling and evaluate the synthesized resources before an authorized deployment.

**Scope:** Document and evaluate existing artifacts or explicitly planned work. New functionality, deployments and academic submissions require a separate decision.

## Research and precedent

Use the repository artifacts below as primary project evidence. Distinguish design/learning notes from implemented code and test results. For the next research iteration, record author or organization, publication date, source, relevance, limitations and access date for each external source. Do not treat planned criteria or illustrative examples as measured evidence.

- [README.md](../../README.md)
- [lambda/handler.py](../../lambda/handler.py)
- [aws_cdk_redo_api/aws_cdk_redo_api_stack.py](../../aws_cdk_redo_api/aws_cdk_redo_api_stack.py)
- [tests/unit/test_aws_cdk_redo_api_stack.py](../../tests/unit/test_aws_cdk_redo_api_stack.py)

## Requirements and acceptance criteria

- **CAP-01:** Document response contract.
- **CAP-02:** Assert synthesized resources.
- **CAP-03:** Handle unsupported request paths and errors as future requirements.

These CAP labels are documentation-review criteria only, not replacements for existing requirement IDs. Keep a trace from each criterion to an artifact, test, or documented gap.

## Architecture and system design

The following is a conceptual evidence map for the project, not a claim of deployment. Components and transitions must be confirmed against the existing artifacts or marked as planned/historical.

```mermaid
flowchart TD
    N0["HTTP client"] --> N1["API Gateway GET redos"]
    N1["API Gateway GET redos"] --> N2["Lambda handler"]
    N2["Lambda handler"] --> N3["HTTP response"]
    N3["HTTP response"]
```

**Design decision:** prefer explicit boundaries and traceable inputs/outputs over introducing unnecessary new components; review alternatives against the research question, requirements, effort and risk.

## Ethics, responsibility and sustainability

Use synthetic requests, least privilege, no secrets; avoid deployment or AWS charges without explicit approval.

Sustainability includes environmental impact (bounded resource use), social impact (equitable access, privacy and harm reduction), and institutional durability (maintainable code, traceable decisions and honest evidence). Review these dimensions alongside each requirement and keep a decision record when they conflict.

## Implementation and milestones

1. Inspect handler and stack.
2. Write local handler tests.
3. Synthesize locally under existing project instructions.
4. Review IAM and logging.

**Illustrative code example** — original teaching snippet, not a claim that the repository uses this exact code. It has not been executed for this documentation change.

```python
# Proposed handler-contract test, adapt to the actual return schema.
import json

def assert_json_response(response):
    assert response['statusCode'] == 200
    json.loads(response['body'])
```

Use small reviewable changes with explicit tests; preserve the current implementation and applicable milestone and deployment restrictions.

## Evaluation and evidence

**Proposed acceptance targets / checks** (not test results): Expected JSON response and status; stack synthesis matches intended API and handler; no cloud deployment needed for these checks.

| Evidence to record | Current dossier status |
| --- | --- |
| Existing source baseline | Linked in research section |
| Test run, command, environment and commit | Not executed in this documentation pass |
| Measured results and exceptions | Pending an approved evaluation |
| Independent walkthrough and limitations | Pending review |

Record expected versus observed outcomes, test fixtures, date, and unresolved issues. Do not promote an unverified target to a verified result.

## Reflection and demonstration

Show the synthesized architecture and a locally evaluated response; identify auth and error-handling gaps.

After evaluation, record: what worked; what did not; which design choice changed and why; how ethical and sustainability constraints affected the result; what evidence supports the conclusion; and the next decision. A capstone is complete only when its claims and limitations can be independently explained.
