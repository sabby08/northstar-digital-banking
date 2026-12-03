# Northstar Digital Banking — Preparation and Validation Record

Status: recorded observations from the reference implementation, with explicit limits. Customer details and transaction data are fictional. No production or employer-confidential data is included.

## 1. AI-assisted preparation

Generative AI (ChatGPT) was used as a supporting resource during solution design and technical preparation. Recommendations were evaluated against GitHub documentation and validated through hands-on implementation, testing and observed repository behavior.

GitHub Copilot Autofix was separately used within the code scanning workflow. On PR #3, it generated a targeted parameterized-query suggestion. The same suggested change was manually reproduced on PR #4 for rehearsal because a second suggestion was not visible there. No claim is made that PR #4 used the Commit suggestion button. The original suggestion on PR #3 remains available for a live demonstration as of the latest inspection.

## 2. Evidence and observed results

| Scenario | Observed result | Evidence |
|---|---|---|
| Initial functional CI | Successful workflow | [Actions](https://github.com/sabby08/northstar-digital-banking/actions) |
| Initial CodeQL baseline | Successful analysis; zero open alerts on main at inspection | [Code scanning](https://github.com/sabby08/northstar-digital-banking/security/code-scanning) |
| Compliant change | Checks passed and merge became available after refresh | [PR #1](https://github.com/sabby08/northstar-digital-banking/pull/1) |
| First search implementation | Functional checks passed; intended security finding was not reported | [PR #3](https://github.com/sabby08/northstar-digital-banking/pull/3), commit e0433d0 |
| Revised search implementation | CodeQL reported one high-severity SQL injection finding; functional check passed; merge blocked | PR #3, commit a1682a9 |
| Copilot Autofix | Parameterized-query suggestion generated and inspected | PR #3 review comment |
| Rehearsal remediation | Original suggestion manually reproduced; regression tests added; all four checks passed; no new alerts reported in changed code; merge available | [PR #4](https://github.com/sabby08/northstar-digital-banking/pull/4), commits f62c646 and b160490 |
| Dependency inventory | Five graph entries representing four distinct dependencies, including Python packages and Actions | [Dependency graph](https://github.com/sabby08/northstar-digital-banking/network/dependencies) |
| Dependabot and secret scanning | Zero open vulnerability, malware and secret scanning alerts at inspection | Repository Security and quality views |

Business requirement: [Issue #2](https://github.com/sabby08/northstar-digital-banking/issues/2).

The rehearsal adds tests for quoted input and preservation of partial matching. The intended suite contains twelve tests; verify the actual collected/passed count in the Functional Validation logs or a local Pytest run before reporting it as a measured result. A successful workflow is not exhaustive proof of application correctness or security.

## 3. Troubleshooting and learning

- **Policy evaluation delay:** PR #1 initially displayed a merge block while all checks were green. Refreshing revealed merge eligibility. No policy was weakened. The precise underlying cause was not established.
- **Initial detection gap:** The first intentionally vulnerable search example was not flagged. Simplifying the SQLite connection and execution path, then rerunning analysis, produced the intended alert. This established that the revised case was detected, not that the original abstraction was conclusively the root cause.
- **Autofix availability:** PR #3 received a suggestion, but PR #4 did not display a second one. Manual remediation remained available. This reinforces the need for a fallback and independent validation.
- **Validation:** On the rehearsal PR, the proposed fix and additional tests were committed and the security and functional checks subsequently passed. Merge eligibility was observed without dismissing the security finding or lowering the policy threshold.

## 4. What is and is not validated

| Evidence level | Capabilities |
|---|---|
| Exercised in this repository | Functional CI, CodeQL analysis, PR security feedback, high-severity merge blocking, Autofix suggestion generation, manual reproduction of the suggestion, successful reanalysis and restored merge eligibility |
| Configuration / visibility inspected | Dependency graph, Dependabot alert views, Secret Protection and push protection settings, zero open secret alerts at inspection |
| Documentation-based recommendation, not tested here | Dependency review workflow, organization-wide security configurations and rulesets, external CI/SARIF integration, enterprise reporting and broader licensing scenarios |
| Requires further customer validation | Private repository entitlements, AI data governance, scan coverage across languages and build types, independent review, exception controls, runner/network requirements, audit and measurable business outcomes |

No malicious packages or real secrets were introduced. Push protection effectiveness and malware detection were not experimentally tested. Zero open alerts do not establish full coverage or absence of risk. The reference application must remain local-only and is not a production banking service.

## 5. Demonstration protocol

PR #3 is the live starting state: show the business requirement, passing functional check, CodeQL finding, blocked merge and review the actual Autofix suggestion. Commit the suggestion live only during the intended demonstration. PR #4 is a separately validated fallback, with additional regression tests. If live checks are still running, explicitly identify PR #4 as a prior rehearsal result, not the output of the live run. Do not merge either PR during preparation. Do not dismiss genuine alerts or weaken the ruleset to manufacture a passing result.

## 6. Primary product references

- [GitHub Advanced Security overview](https://docs.github.com/en/get-started/learning-about-github/about-github-advanced-security)
- [CodeQL default setup](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning)
- [Code scanning setup types](https://docs.github.com/en/code-security/concepts/code-scanning/setup-types)
- [Evaluating default setup and coverage](https://docs.github.com/en/code-security/tutorials/customize-code-scanning/evaluate-default-setup)
- [Available rules for rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)
- [Code scanning merge protection configuration](https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/manage-your-configuration/set-merge-protection)
- [Autofix for code scanning](https://docs.github.com/en/code-security/concepts/code-scanning/autofix-for-code-scanning)
- [Resolving code scanning alerts](https://docs.github.com/en/enterprise-cloud%40latest/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/resolve-alerts)
- [GitHub security features](https://docs.github.com/en/code-security/getting-started/github-security-features)
- [Repository security and analysis settings](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository)

These references describe product capabilities. The repository evidence above describes observed behavior in this specific environment. Enterprise architecture and success targets are proposed, not validated customer outcomes.
