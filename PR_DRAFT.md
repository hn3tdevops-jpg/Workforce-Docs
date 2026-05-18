# PR Draft: docs/restructure — Organize documentation into canonical workstreams

Branch: docs/restructure (local)

Summary

- Create canonical docs structure under docs/: 00_START_HERE, planning, workstreams, operations, templates, archive.
- Add starter files in docs/00_START_HERE (README, EXECUTION_QUEUE, CURRENT_STATE, CANONICAL_SOURCES, OPEN_DECISIONS).
- Copy canonical master plans to docs/planning/ (HN3T_MASTER_PLAN.md, workforce_consolidated_master_plan_2026-04-17.md).
- Place active frontend docs in docs/workstreams/workforce-web-ui/ (copied from workforce_frontend_app/docs/ADMIN/frontend).
- Place future-module brief in docs/workstreams/future-modules/.
- Populate docs/archive/ with workspace_quarantine and preclone artifacts for historical reference.

Files touched (created or copied)

- Created: docs/00_START_HERE/README.md (Canonical)
- Created: docs/00_START_HERE/EXECUTION_QUEUE.md (Working)
- Created: docs/00_START_HERE/CURRENT_STATE.md (Working)
- Created: docs/00_START_HERE/CANONICAL_SOURCES.md (Canonical)
- Created: docs/00_START_HERE/OPEN_DECISIONS.md (Working)
- Created: docs/workstreams/README.md (Reference)
- Created: docs/planning/README.md (Reference)
- Copied: HN3T_MASTER_PLAN.md -> docs/planning/HN3T_MASTER_PLAN.md (Canonical)
- Copied: upload/Workforce Docs/workforce_consolidated_master_plan_2026-04-17.md -> docs/planning/ (Working)
- Copied frontend admin docs -> docs/workstreams/workforce-web-ui/ (Working)
- Copied: upload/Workforce Docs/WORKFORCE_WEB_UI_COPILOT_IMPLEMENTATION.md -> docs/workstreams/workforce-web-ui/ (Working)
- Copied AI widget plan -> docs/workstreams/future-modules/ (Working)
- Created archive artifacts: docs/archive/file_hashes.csv, docs/archive/duplicate_groups.csv (Reference/Review)

Status labels (for reviewer)
- Canonical: HN3T_MASTER_PLAN.md, docs/00_START_HERE/README.md, docs/planning/* master plans
- Working: execution queue, CURRENT_STATE.md, frontend workstream docs, consolidated plan
- Reference: workstreams/README.md, planning/README.md, archive files
- Archived: docs/archive/* (historical/preclone/workspace_quarantine)

Duplicates / Conflicts flagged
- upload/Workforce Docs/* and dev_hub/dist/docs_extra/upload/Workforce Docs/* contain duplicate exports. These are left as Reference (.docx/.md exports). See docs/archive/duplicate_groups.csv for full duplicate list.

Verification notes
- CURRENT_STATE.md lists items that "Need verification" (WF_Server_Boundary_Reference_Catalogue.pdf, REFERENCE_CATALOGUE.pdf) because repo copies were not found in the workstreams location.

Suggested PR body (copy into GitHub PR)

Title: docs: canonical docs structure + execution queue

Body:
This PR creates a canonical docs control surface under docs/ and seeds starter files to turn documentation into an execution control-plane. Key points:

- Adds docs/00_START_HERE with governance and the approved near-term execution queue (identity/employee-link, bootstrap/session, shell/navigation, hospitable loop, PythonAnywhere separation, planning/state normalization).
- Moves/copies active frontend and planning docs into workstreams and planning buckets.
- Leaves .docx and export artifacts as reference in upload/ and docs/archive; .md files under docs/ are the editable sources.

Files of interest:
- docs/00_START_HERE/*
- docs/planning/HN3T_MASTER_PLAN.md
- docs/workstreams/workforce-web-ui/*
- docs/archive/duplicate_groups.csv

Testing & review notes:
- Review CURRENT_STATE.md for items marked Needs verification and supply missing artifacts.
- Verify no runtime code was modified.

Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>

Next steps (post-merge):
- Tag duplicate exports with a "REFERENCE / DO NOT EDIT" header (small follow-up PR per file).
- Confirm deployment-boundary PDFs and move them into docs/workstreams/deployment-boundaries/ or docs/planning/ as appropriate.
- Optionally, push branch and open PR on remote. If remote unavailable, maintain local branch and apply remote push later.

Commands to push & open PR (if remote exists):

  git push -u origin docs/restructure
  gh pr create --fill --title "docs: canonical docs structure + execution queue" --body-file docs/PR_DRAFT.md

Reviewer checklist
- [ ] Confirm the execution queue items are correct and approved for near-term work
- [ ] Confirm the HN3T_MASTER_PLAN.md copy matches the canonical source
- [ ] Identify any additional active docs to move into workstreams/hospitable-ops
- [ ] Approve or adjust status labels in START_HERE files

If preferred, I can also run a repo-wide duplicate cleanup (preview-only) that inserts a reference header into duplicates; request before running.
