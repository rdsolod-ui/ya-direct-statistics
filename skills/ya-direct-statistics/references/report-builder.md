# Report Wizard

Use this reference for custom reports and shared controls.

## Common controls

### Period

The current interface supports exact start and end dates plus presets such as
today, yesterday, previous/current week or month, and the last 7, 30, 90 or
365 days. Record whether «Включая сегодня» is enabled.

Basic statistics are generally available for the last three years. Full
search-query data has a shorter horizon; verify the current official limit
before promising historical coverage.

### Comparison and charts

A second comparison period may be added. Confirm both ranges and do not assume
they are disjoint.

Chart types include line, stacked line, bar and stacked bar. Current
documentation allows up to five metrics for ordinary line/bar charts and one
metric for stacked charts.

### Goals and attribution

Goals can be «Любые цели» or an explicit set from available Metrica counters.
When explicit selection is used, keep at least one goal.

Observed attribution choices:

1. Automatic.
2. Last significant click, cross-device.
3. Last click.
4. First click, cross-device.
5. First Direct impression, cross-device, for reach reporting.
6. Last Direct impression, cross-device, for reach reporting.

Goal metric families can be shown as a sum, separately per goal, or both:
conversions, CR, CPA, conversion value/profit, and value-based DRR/ROI.

### VAT

VAT is controlled in grouping and metric settings. Confirm it for every
financial comparison. Current official documentation states 22% for dates
from 2026-01-01; refresh this rule when it matters.

## Groupings and metrics dialog

The dialog provides All, Groupings and Metrics tabs, search, a checkbox tree,
selected-field pane, drag ordering, remove and remove-all actions.

Rules:

- select at least one metric;
- preserve required fields in a library template;
- read incompatibility messages instead of forcing unavailable combinations;
- treat selected-field order as table-column order.

## Data table

Common controls include:

- flat and tree views;
- row density M and S;
- detail by day, week, month, quarter, year or none;
- full-screen mode;
- sort, move, pin and remove column;
- metric filter and display settings in the column menu;
- links from campaign, group or ad identifiers into their editors.

Clicking an editor link is read-only only until a field is changed.

## Download and saved state

Supported table downloads include XLSX and CSV. If the user requests a file,
record its exact format, period, settings and path. A downloaded file is not a
saved report, and a saved report is not a campaign change.

Saved reports can have owner-only or representative-wide access. Saving,
sharing, overwriting and deleting are state changes.
