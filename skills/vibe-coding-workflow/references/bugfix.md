# Stage 0 — Bugfix path

A reported bug gets a **diagnosis first**, no unit breakdown, then joins the pipeline at stage 2.
For a hard bug, use **superpowers:systematic-debugging**.

If the **reproducer** role is staffed, dispatch it first: reproduce against the real system and
report to a file (exact request, status, body, log lines, and the regression test case: input,
action, expected result). It writes no code — no fix and no test. You read the report and name the
cause; the implementer writes the regression test with the fix in stage 2.

A screenshot of an error is a symptom. Reproduce against the real thing and read the actual status
and body. HTTP API:

```bash
curl -sk -X <METHOD> '<url>' -H 'Accept: application/json' \
  -H 'Authorization: <auth>' -d '<the real payload>' -w '\nHTTP:%{http_code}\n'
```

CLI: run with the real arguments, keep the exit code. UI: read the response body in the network tab,
not the toast. Then check the server or application log at that timestamp.

A generic message ("Something went wrong. Please try again.") usually hides a 500 or a blocked
request. Find which before theorising.

**Exit:** you can state the failing line and why it fails. Then write a one-task plan into the
feature file (failing line, cause, fix, regression test, tier — usually `cheap`), then run the
**plan gate** from `references/plan-implement.md` (same menu). Approved: go to stage 2.
