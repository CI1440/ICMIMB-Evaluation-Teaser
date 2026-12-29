# Security scope

## In scope

- The public Python toy evaluator, its synthetic fixtures, frozen expected outputs, and the local verification and mutation-check procedures.
- Integrity checks for the two frozen fixture files.
- Repository contents and the minimal, read-only GitHub Actions validation workflow.

## Out of scope

- Any private ICMIMB core, proprietary algorithm, privileged authorization or state-management mechanism, private infrastructure, customer or partner system, or production deployment.
- Security certification, threat-model validation, penetration testing, independent third-party review, or claims about a private implementation.
- Credentials or access to protected services; the workflow requires none.

The demonstration has no runtime network access and uses only the Python standard library. `pytest` is installed as a test-only dependency in local/CI environments. CI is limited to `contents: read`, does not run on pushes, and uploads generated `results/` artifacts only for a manually dispatched workflow.

Report issues through the repository owner’s approved disclosure process. Do not include secrets, restricted source, customer data, or sensitive operational details in public issues. This scope document is not a security assurance.
