Progress report: Membership bootstrap repair

Summary:
- Issue: Production login failed with "User has no active memberships." Root cause: missing RBAC/membership rows for hn3torg@gmail.com in the active DB.
- Immediate action: Controlled, minimal repair applied on production DB to add Business, Membership, Owner Role, RolePermissions, and ScopedRoleAssignment rows. Temporary password adjust performed for verification.
- Outcome: Live backend bootstrap and console login for hn3torg@gmail.com validated; /openapi.json, /docs, /api/v1/health returned 200.

Next steps:
- Do not auto-seed on startup. Use idempotent CLI for admin relink (implemented).
- Run PR tests and merge durable seed/relink CLI into mainline.
- Perform production DB reconciliation after PA UI audit.

Files changed (repo):
- apps/api/app/cli/ensure_business_membership.py (new)
- apps/api/app/db/base.py (import-order fix)

Status: Repair applied (manual DB patch) + idempotent CLI prepared for durable fix.