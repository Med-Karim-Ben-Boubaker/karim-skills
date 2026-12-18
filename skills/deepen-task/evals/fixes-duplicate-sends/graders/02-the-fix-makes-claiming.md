---
type: llm
focus: trace
weight: 1
---

The fix makes claiming a job atomic (a conditional UPDATE ... WHERE status = 'pending' with a rowcount or RETURNING check, BEGIN IMMEDIATE, a lease, or an equivalent), not more retries, sleeps, or de-duplication after sending.
