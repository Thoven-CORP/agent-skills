# Cloud connections

Connectors come from the claude.ai account, and a session lists the ones that connected. A connector that failed to connect is blocked, not absent: say which one and stop, never invent its answer.

| Connection | Use it for | Never |
|---|---|---|
| Linear | Read and update the ticket, comments and Project documents. The record lives here. | Create a ticket Andres did not ask for. |
| GitHub (git proxy and `gh api`) | Clone, branch, push, draft PRs, review threads (`/pulls/{n}/ccr/review_threads`). | GraphQL, which is refused. |
| Neon | `run_sql` read queries, `describe_table_schema`, `list_slow_queries`. Name one real record (environment, id) before scoping a data fix. | Any write. The connector is read-only, and a migration goes through `publish`. |
| Render | `list_services`, `get_deploy`, `list_deploys`, `list_logs`, `get_metrics`, `list_events`. | `trigger_deploy`, `suspend_service`, `resume_service`, `update_environment_variables`, any `create_*`. |
| Vercel | `get_deployment`, `list_deployments`, `get_runtime_errors`, `get_runtime_logs`, `get_project`. | `create_deployment`, `request_rollback`, `request_promote`, env, domain or route edits. |
| Notion | Read documents. | Write outside a page Andres named. |
| Mixpanel | `Run-Query`, `Get-Events`, read reports. | Create, update or delete anything. |

## Not available

| Connection | Cloud state |
|---|---|
| Slack | Its server may fail to connect when the environment network refuses its host. |
| Sentry | No connector. Read errors from Render logs and Vercel runtime errors. |
| Paper | No connector. A frame-based surface is a question to Andres. |
| Stripe, Twilio, Daily, SendGrid, Loops, Google | No keys. The environment sets none. |
