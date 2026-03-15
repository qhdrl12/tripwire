# Project Overlay Template

Use this file as a starting point when applying the harness in a specific project.

## Project Identity

- project_name:
- repo_root:
- primary_language:
- runtime_stack:

## Build And Verification Defaults

- install_command:
- build_command:
- test_command:
- lint_command:
- typecheck_command:

## Risky Surfaces

- auth:
- deployment:
- payments:
- destructive_operations:
- data_migration:

## Direct Execute Threshold Adjustments

- allowed_for_1_file_local_fix: true
- disallow_direct_execute_on:
  - auth
  - deployment
  - data_migration

## Verification Defaults

- mechanical_default:
- semantic_default:
- consensus_default:

## Tooling Rules

- allowed_tools:
- disallowed_tools:
- approval_rules:

## Project Constraints

- preserve_existing_patterns:
- forbidden_changes:
- required_conventions:

## Notes

- materialize only the relevant parts of this overlay into the active `WorkSpec`
- do not let this overlay weaken core completion semantics
