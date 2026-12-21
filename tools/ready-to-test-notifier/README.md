# Ready to test notifier

Local job for the ticket-intake waiting step: when Jira or OpenProject has a ticket in status `Ready to test` assigned to `Ngan Nguyen`, send a Windows toast and refresh the local QC dashboard.

The job is designed to run every 5 minutes. Each matching ticket is notified once. If the ticket later leaves that status or assignee and then matches again, it is notified again.

This tool is operational helper code. It does not change canonical QA-AI skills or workflows.

Jira and OpenProject are not connected yet. Keep the files in place and fill credentials later.

## Dashboard

Phase 1 dashboard is a local inbox. It shows ticket source, key, title, status, assignee, link, and notify time. Use **Copy ID** or **Copy link**, then paste into the agent chat.

Start the dashboard:

```powershell
powershell -ExecutionPolicy Bypass -File .\start_dashboard.ps1
```

Or:

```powershell
python .\dashboard\serve.py
```

Then open [http://127.0.0.1:8765](http://127.0.0.1:8765).

Until Jira/OpenProject credentials are filled, the dashboard still opens and shows an empty inbox plus the missing-credential state.

To preview the inbox with 2 local sample tickets:

```powershell
python .\poll.py --sample
```

## Files to fill later

Edit `.env` in this folder:

- `JIRA_BASE_URL`
- `JIRA_EMAIL`
- `JIRA_API_TOKEN`
- `JIRA_AUTH_MODE` (`cloud` or `pat`)
- `OPENPROJECT_BASE_URL`
- `OPENPROJECT_API_KEY`

Optional: edit `config.json` if the real status or assignee name is different.

Until those values are filled, `python .\poll.py --dry-run` skips both trackers and exits cleanly.

## After credentials are filled

1. Dry-run the scan:

```powershell
python .\poll.py --dry-run
```

2. Install the 5-minute Windows task:

```powershell
powershell -ExecutionPolicy Bypass -File .\install_task.ps1
```

The scheduled task runs only while this Windows user is logged on, because the notification is a local toast.

## Matching rules

- Status name: `Ready to test`
- Assignee display name: `Ngan Nguyen`
- Trackers: Jira and OpenProject, all projects visible to the API account

## Stop

```powershell
powershell -ExecutionPolicy Bypass -File .\uninstall_task.ps1
```
