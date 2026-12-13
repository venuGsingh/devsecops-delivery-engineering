# DevSecOps Delivery Engineering

[![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-OIDC_Reusable-2088FF?style=for-the-badge&logo=githubactions&logoColor=white)](https://github.com/features/actions)
[![OPA Conftest](https://img.shields.io/badge/OPA_Conftest-Policy_as_Code-7D9199?style=for-the-badge&logo=openpolicyagent&logoColor=white)](https://www.openpolicyagent.org/)
[![Checkov](https://img.shields.io/badge/Checkov-Security_Scan-00D2FF?style=for-the-badge&logo=prisma&logoColor=white)](https://www.checkov.io/)
[![Infracost](https://img.shields.io/badge/Infracost-FinOps_Gate-10B981?style=for-the-badge&logo=cashapp&logoColor=white)](https://www.infracost.io/)

Enterprise CI/CD pipeline orchestration featuring reusable YAML templates, OIDC passwordless authentication, PR-based validation, TFLint/tfsec/Checkov static analysis, OPA/Conftest Policy-as-Code gates, Infracost budget checks, deployment risk scoring, immutable Plan Artifact promotion across `Dev -> UAT -> Prod`, automated rollback, and scheduled drift detection.

---

## Delivery Pipeline Architecture

```mermaid
flowchart LR
    PR["Pull Request"] --> LINT["TFLint + tfsec + Checkov"]
    LINT --> PLAN["Terraform Plan JSON"]
    PLAN --> OPA["OPA / Conftest Policy Gate"]
    PLAN --> COST["Infracost Budget Gate"]
    PLAN --> RISK["Blast-Radius Risk Scorer"]
    OPA --> ART["Immutable Plan Artifact"]
    COST --> ART
    RISK --> ART
    ART --> DEV["Deploy Dev (OIDC)"]
    DEV --> UAT["Deploy UAT (Approval Gate)"]
    UAT --> PROD["Deploy Prod (Approval + Rollback Ready)"]
    PROD -.->|"Scheduled Cron"| DRIFT["Drift Detection & Issue Alert"]
```

---

## Repository Structure

```text
devsecops-delivery-engineering/
├── .github/
│   └── workflows/
│       ├── terraform-cicd.yml       # Reusable OIDC multi-stage Plan Artifact promotion
│       └── drift-detection.yml      # Scheduled infrastructure drift detection
├── policies/
│   └── opa/
│       └── terraform_guardrails.rego # Conftest OPA rules (tags, TLS, private access)
├── scripts/
│   └── risk_assessment.py           # Automated blast-radius risk scoring on plan JSON
├── .checkov.yaml                    # Checkov baseline & framework configuration
├── .tflint.hcl                      # TFLint enterprise ruleset
├── infracost.yml                    # Multi-environment FinOps cost estimation config
├── .gitignore
└── README.md
```

---

## Quick Start

```bash
# 1. Run static analysis locally
tflint --config=.tflint.hcl
checkov --config-file .checkov.yaml -d .

# 2. Evaluate Terraform plan JSON against OPA guardrails
conftest test plan.json -p policies/opa/

# 3. Compute deployment blast-radius risk score
python3 scripts/risk_assessment.py --plan-json sample_plan.json
```

---

> **Author:** Venu Gopal · [GitHub](https://github.com/venuGsingh) · [LinkedIn](https://www.linkedin.com/in/venu-gopal-4335a1aa/)
