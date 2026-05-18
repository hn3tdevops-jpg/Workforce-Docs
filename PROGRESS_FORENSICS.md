Progress report: Forensic collection (host-side)

Collected artifacts summary (location: /home/hn3t/db-forensics/):
- Multiple candidate dev.db files captured with timestamps, sizes, and sha256 hashes.
- Forensic extracts: sqlite_master dumps and targeted CSV/SQL dumps for users, memberships, roles, role_permissions, scoped_role_assignments.
- History scans: session-state and history_scan.txt entries showing host-side commands that inspected and backed up dev.db (notably a cp dev.db -> dev.db.pre_0004_fix.bak on 2026-03-28 and forensic snapshot of /home/hn3t/workforce_api/dev.db on 2026-04-18 09:41 UTC).

What is proven (host-side only):
- dev.db was inspected and backed up on the host; multiple copies exist with divergent content.
- Repaired membership rows have 2026-04-18 timestamps in the captured dev.db.

What remains to prove (requires PythonAnywhere UI):
- Whether an upload/restore via PA file manager or SFTP overwrote the active dev.db, or whether the webapp was pointed at a different DB path. Request PA UI logs for confirmation.

Next step: correlate PA UI exports (reload history, env/WSGI edits, SFTP logs) with host timestamps to complete the timeline.