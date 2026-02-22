# Incident Postmortem: Database Connection Pool Exhaustion

**Incident ID:** INC-2026-0315
**Date:** March 15, 2026
**Duration:** 12 minutes (14:32 - 14:44 UTC)
**Severity:** P1  

---

## Summary

TODO: Write a 2-3 sentence summary of what happened, the impact, and how it was resolved.

---

## Impact

- **Users Affected:** ~2,400 users received 500 errors
- **Pages Affected:** Checkout, cart, user profile

---

## Timeline (UTC)

| Time | Event |
|------|-------|
| 14:30:00 | Server started normally |
| 14:31:55 | TODO: What happened? (hint: check the logs) |
| 14:32:01 | TODO: What happened? |
| 14:32:02 | TODO: What happened? |
| 14:32:15 | TODO: What happened? |
| 14:33:00 | Auto-scaling triggered |
| 14:44:00 | Connection pool recovered |
| 14:44:30 | All services healthy |

---

## Root Cause

TODO: Explain the root cause in 3-4 sentences. Why did the connection pool run out?
Was it a traffic spike? A connection leak? A missing timeout?

---

## Detection

TODO: How was the incident detected? (Monitoring alert? User reports? Health check?)

---

## Resolution

TODO: What steps were taken to resolve the incident?

---

## Action Items

| # | Action | Owner | Priority | Due Date |
|---|--------|-------|----------|----------|
| 1 | TODO: First action item | TODO | High | TODO |
| 2 | TODO: Second action item | TODO | Medium | TODO |
| 3 | TODO: Third action item | TODO | Low | TODO |

---

## Lessons Learned

### What Went Well
- TODO: At least 2 things

### What Went Poorly
- TODO: At least 2 things

### Where We Got Lucky
- TODO: At least 1 thing
