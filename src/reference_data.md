# Reference Data — Use this to fill in the postmortem

## Log Excerpts
[2026-03-15 14:30:00] [INFO] Server started on port 8080
[2026-03-15 14:31:55] [WARN] Connection pool running low (8/10 connections used)
[2026-03-15 14:32:01] [ERROR] Database connection pool exhausted (10/10)
[2026-03-15 14:32:02] [ERROR] Failed to process request: no available DB connections
[2026-03-15 14:32:15] [ERROR] Health check failed: database unreachable
[2026-03-15 14:33:00] [INFO] Auto-scaling triggered: adding 2 new instances
[2026-03-15 14:44:00] [INFO] Connection pool recovered (4/10)
[2026-03-15 14:44:30] [INFO] All services reporting healthy

## Metrics
- Requests/min at incident: 850 (normal: 200)
- Error rate: 95% during incident (normal: 0.1%)
- DB connection pool: 10 max, 10 in use, 340 waiting
- Auto-scaling response time: 11 minutes

## Business Data
- Average order value: 45 USD
- Failed orders during incident: ~120
- Support tickets filed: 47
