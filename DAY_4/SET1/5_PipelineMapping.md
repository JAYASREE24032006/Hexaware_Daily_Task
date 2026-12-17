# Definition of Done – Build Pipeline Mapping

**Prepared by:** Jayasree R  
**Record type:** Sprint simulation

| Stage | Activity | Completion check |
|---|---|---|
| Build | Install dependencies and validate code | Build succeeds |
| Test | Run unit and integration tests | Payment, transfer and refund tests pass |
| Review | Peer review pull request | Approval and acceptance criteria verified |
| Merge | Integrate approved code | Required checks pass on main |
Workflow: Code → Build → Test → Review → Merge → Done.
For WAL-111, tests must cover eligible refunds, correct wallet credit, duplicate prevention and transaction recording. A failed check prevents merge. Automated checks support, but do not replace, acceptance testing and review. The story moves to Done only when the agreed quality standards are satisfied.
