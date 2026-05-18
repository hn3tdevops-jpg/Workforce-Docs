Progress report: Tests, PR, and durable fix

Summary:
- Durable fix: idempotent admin CLI added to ensure business + Owner membership + scoped role assignment. CLI lives at apps/api/app/cli/ensure_business_membership.py and is idempotent and two-phase to avoid SQLite FK flush issues.
- Tests added: packages/workforce/workforce/tests/test_seed_relink.py and packages/workforce/workforce/tests/test_auth_membership_flow.py validating seed/relink idempotency and membership resolution.
- Import-order fix: apps/api/app/db/base.py adjusted to prefer canonical imports to avoid SQLAlchemy duplicate-table errors during tests.

Test status (focused):
- Targeted tests for seed/relink and auth membership flow passed locally (3 tests green in focused runs). Broader suite was previously failing due to mixed import paths; import fix mitigated collection errors.

PR status:
- Branch: membership-bootstrap-fix
- PR prepared with CLI, tests, and import-order fix. Live DB repair performed separately (manual) and not included in repo.

Next steps before merge:
- Run the targeted test set in CI and ensure no regressions.
- Add a migration/seed test exercising the new CLI in CI if desired.

Notes:
- No startup auto-seeding added; CLI remains explicit admin action.