# Northstar Digital Banking — Reference Architecture

**Secure at Speed | Developer-centric application security**  
Status: repository-level proof of value; enterprise target state proposed.

## 1. Customer context and design objective

Northstar Financial is a fictional regulated financial services organization. For planning purposes, assume 1,500 developers, 800 repositories, 50 engineering teams, GitHub Enterprise Cloud, mixed GitHub Actions and legacy CI/CD, and existing security investments. These are illustrative assumptions, not measured customer data.

The objective is to reduce avoidable software risk and remediation friction while preserving delivery velocity and establishing consistent governance. The recommendation is GitHub-first, hybrid-compatible and progressively enforced. It does not require a wholesale CI/CD migration or immediate replacement of existing security tools.

Discovery priorities: establish the customer’s 90-day success criteria; identify the main bottleneck (detection, prioritization or remediation); confirm non-negotiable policies and AI constraints; clarify ownership, existing entitlements and adoption blockers. Validate these assumptions before committing to rollout scope.

## 2. Reference implementation

A local-only Python Flask transaction API with a synthetic SQLite database and Pytest regression suite. The sample deliberately excludes production identity, authorization, payment processing and deployment. Controlled vulnerable changes exist only in demonstration branches; do not deploy or merge them.

```mermaid
flowchart TD
    D[Developer change] --> P[GitHub pull request]
    P --> C[GitHub Actions / Pytest]
    P --> Q[CodeQL default setup]
    Q --> F{Qualifying finding?}
    F -->|Yes| A[Review Copilot Autofix or manual fix]
    A --> P
    F -->|No| G[Repository ruleset]
    C --> G
    G -->|Requirements satisfied| M[Eligible to merge]
    G -->|Requirements unmet| B[Merge blocked]
```

The diagram describes logical validation and enforcement, not a guarantee that a scanner detects every vulnerability. Functional test success and successful scanner execution are distinct from a passing security-results check.

### Implemented components

| Component | Purpose |
|---|---|
| GitHub Issues / PRs | Trace business requirements to code changes and validation evidence |
| Flask / SQLite | Minimal, reproducible reference workload with synthetic data |
| GitHub Actions / Pytest | Independent functional validation on pushes to main and PRs |
| CodeQL default setup | Managed static analysis of Python and GitHub Actions, using the default query suite |
| Repository ruleset | Protect main; require PRs, Functional Validation and CodeQL results at the high-or-higher security threshold |
| Copilot Autofix | Suggest remediation for eligible findings; developers review before applying |
| Dependency graph / Dependabot | Dependency inventory and known vulnerability / malware alerts |
| Secret Protection | Secret scanning and push protection configuration |

## 3. Architectural decisions

| Decision | Alternatives considered | Rationale and trade-off |
|---|---|---|
| GitHub-first, hybrid-compatible | Replace all existing tools; retain fragmented tooling | Reduce developer context switching while retaining specialized coverage. Evaluate overlap, licensing and integration effort before consolidation. |
| Default-first CodeQL | Custom advanced setup everywhere | Reduce onboarding and maintenance effort; customize when builds, queries or analysis requirements justify it. |
| Independent validation and enforcement | Single CI job or advisory-only checks | Separate functional and security signals from policy decisions; additional checks introduce latency and must be monitored. |
| Progressive risk-based rollout | Enforce all findings immediately; never enforce | Start with visibility, then enforce agreed thresholds on new changes; establish exception ownership and expiry. |
| Human-reviewed AI remediation | Manual-only fixes; blindly accept generated changes | Reduce potential remediation effort without making AI the trust boundary. Preserve manual remediation as fallback. |
| Minimal local reference app | Full cloud deployment | Isolate the developer workflow and avoid infrastructure dependencies. Production controls are explicitly out of scope. |

## 4. Enterprise target state (proposed)

```mermaid
flowchart LR
    GOV[Security configurations / risk-based rulesets] -.-> PR[GitHub pull request]
    DEV[Developer] --> PUSH[Push protection]
    PUSH --> PR
    PR --> CHECK[CodeQL / tests / dependency review]
    CHECK --> GATE[Merge policy]
    GATE --> CD[Existing delivery platform]
    CHECK -.-> REPORT[Security reporting / ownership]
    DEP[Dependency graph / Dependabot] -.-> REPORT
```

Centralize control enablement and branch policy where supported; federate application and remediation ownership to engineering teams. Preserve existing CI/CD, specialized scanners and runtime controls where required. Evaluate compatible SARIF ingestion, repository classification, security configurations, organization rulesets and reporting integrations. These enterprise-level elements are proposed, not demonstrated in the public repository.

## 5. Delivery and adoption plan

| Period | Activities | Exit criteria |
|---|---|---|
| Days 1–30 | Inventory repositories, confirm licensing and stakeholders, baseline metrics, choose representative pilot teams, enable visibility | Agreed scope, owners, baseline and validated scan coverage |
| Days 31–60 | Enable selected controls, train champions, tune triage, validate enforcement and exception process | Compliant changes flow; qualifying findings block; remediation and escalation paths work |
| Days 61–90 | Expand in waves according to risk and pilot evidence; review metrics and feedback | Agreed adoption and effectiveness targets met without unacceptable delivery impact |

The CSA coordinates technical enablement, tracks blockers and reviews outcomes with the customer. AppSec owns security policy and risk acceptance; platform engineering owns rollout and integration; application teams own code remediation; executive sponsors own prioritization and resourcing.

## 6. Success measurement (illustrative targets, not achieved results)

| Metric | Proposed pilot target | Measurement |
|---|---|---|
| Healthy security coverage | 100% of in-scope pilot repositories | Successful, appropriately configured analysis / eligible pilot repositories |
| Median time to remediate eligible findings | 50% reduction from baseline | Comparable finding cohorts and timestamps |
| New high/critical findings reaching main | 50% reduction from baseline | Normalize by change volume; review exceptions and detection gaps |
| Security workflow adoption | 90% of pilot teams using agreed workflow | Active teams / in-scope teams, with evidence of usage |
| PR lead time | No material deterioration against agreed guardrail | Track median and tail latency, alongside scan duration and developer feedback |

Agree targets with stakeholders after measuring baselines. Do not equate modeled engineering capacity savings with actual cash savings. Validate impact using comparable workloads and avoid attributing all changes to one product.

## 7. Scope boundaries and next steps

The proof demonstrates a single-repository control loop, not production readiness or complete security coverage. Before enterprise rollout, validate private repository entitlements, AI governance/data handling, language coverage, runner architecture, package registry access, tool integration, independent review, exception controls, audit evidence, policy drift, scan latency and total cost. Pin third-party Actions to verified commit SHAs and establish dependency update and integrity controls for production.

The demonstration uses zero mandatory independent PR approvals because it is a solo repository; production separation of duties must be agreed with the customer. No customer-specific compliance claim is made.

See [PREPARATION.md](PREPARATION.md) for observed results, AI use and official references.
