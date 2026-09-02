# Browser safety and state changes

Use this reference when operating the authenticated Yandex Direct interface.

## Selector strategy

Prefer:

1. accessible role and name;
2. visible label associated with a control;
3. stable test ID when present;
4. verified page structure;
5. text fallback plus confirmation of the current report title.

Avoid generated CSS classes, absolute coordinates, element index, temporary
report-state IDs and advertiser-specific values as the only selector.

After navigation or a filter change, wait for the current report to settle and
re-read the visible title, period and table state.

## Read-only actions

- Open Report Wizard, library and My reports.
- Select a report.
- Change period, comparison, chart, goals, attribution, VAT, fields, filters,
  detail and table view.
- Read the table and diagnose empty results.

The web application may create an ephemeral server-side report state while
performing these actions. Do not describe that as a saved report.

## Approval-gated actions

Require explicit authorization for the exact scope immediately before:

- saving or overwriting a report;
- changing report access;
- renaming, duplicating or deleting a saved report;
- downloading account data;
- adding negative keywords or keywords from search-query rows;
- blocking placements;
- changing a campaign object reached through a table link;
- running an external AI summary when sensitive data can be transmitted.

Deletion is destructive. Resolve the exact saved-report target first.

## Downloads

Before downloading, state the requested format and whether the file can contain
personal or advertiser-sensitive data. After downloading, verify:

- file exists at the reported path;
- format matches the request;
- size is non-zero;
- period and report settings are identifiable;
- no unintended file is added to a public repository.

Do not publish report exports, call recordings or account audit files.

## Public implementation boundary

Web operations such as CubeConfig, LibraryReportTypes, CubeReportConfig,
CreateNewReportState, CubeReportFacts and OverviewCampaignGoalsV2 have been
observed in the UI. Treat them as unstable implementation details, not as
public versioned APIs. Prefer supported Yandex Direct API v5 interfaces for
durable integrations.
