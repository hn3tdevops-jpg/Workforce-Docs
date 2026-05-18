RBAC Inventory (generated)

Date: 2026-04-25
Purpose: Collect canonical locations and artifacts that implement RBAC, scoped role assignments, permissions, and related CLI/migrations.

Key entities observed
- Role (model)
- Permission (model)
- RolePermission (mapping)
- ScopedRoleAssignment / UserRoleAssignment (scoped assignments)
- Membership (link between user and business/location)

Primary source files (representative)
- apps/api/app/models/access_control.py (Role, RolePermission, ScopedRoleAssignment)
- workforce/apps/api/app/services/rbac_service.py (assign_role, assignment logic)
- workforce/apps/api/app/api/v1/tenant/routes.py (assignments endpoints)
- workforce/alembic/versions/0003_platform_access_control.py (migration for RBAC tables)
- apps/api/app/cli/ensure_business_membership.py (idempotent relink CLI)
- packages/workforce/workforce/app/cli/seed_demo_accounts.py (seed roles & permissions)
- workstreams/workforce-web-ui/WORKFORCE_WEB_UI_COPILOT_IMPLEMENTATION.md (permission keys & UI mapping)

Tests exercising RBAC
- tests/test_rbac_service.py
- packages/workforce/.../tests/test_permissions.py
- packages/workforce/.../tests/test_tenancy_location_roles.py

Notes & observations
- Multiple copies/variants exist across workspace (workforce, workforce_api, workforce-backup). Choose canonical module (apps/api/app/models/access_control.py) and reconcile duplicates.
- Migration 0003_platform_access_control.py provides DB schema; ensure migration applied and kept in sync when models change.
- CLI seed/relink utilities exist and are idempotent; integrate into CI and ops runbooks.
- Audit logging for role assignment appears implemented (EventLog entries); validate schema and retention policy.

Recommended next steps
1. Confirm canonical model file and remove/alias duplicates.
2. Implement RBAC models with TimestampMixin, enums for scope_type, and FKs/indices matching migration.
3. Create/verify alembic migration(s) and add tests that run migration + seed CLI in CI.
4. Add API endpoints for list/create/assign/remove and permission resolution tests.
5. Ensure EventLog writes for role changes and include tests.

Owner: TBD
