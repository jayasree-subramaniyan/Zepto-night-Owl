# Submission notes

## Team and contributions
This is a solo submission. The repository history includes two git operations on `main`
performed by collaborator Rajavarman57 (revert of a rollback commit, and removal of 18 duplicate
lines in `dashboard/metrics.py`). No application code was authored by that collaborator.
Commit author metadata for those two commits was later rewritten to the submitter's name; the
original commits were made by the collaborator.

## Known limitations
- The Holm-adjusted p-value shows the all-orders margin effect (`all_cm0`) is not significant at 5%
  after correction (p_holm about 0.10). The night margin effect and the night order effect remain significant.
- The live dashboard may take 15 to 45 seconds to wake after idle time (hosting platform behaviour).

## AI-authored commits
Commits authored as "Zippto Analyst <analyst@local>" (25 Dec 2026, 13:40 to 18:59 IST) were made by an AI coding agent in my development environment, under my direction. I reviewed these changes and I am responsible for all of them. The collaborator disclosure above is separate and unchanged.
