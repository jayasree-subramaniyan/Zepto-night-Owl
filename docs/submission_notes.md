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
