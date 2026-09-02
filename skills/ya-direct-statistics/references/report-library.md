# Report library

Use this reference to choose a preset and preserve its hidden filters.
Defaults are a dated UI baseline and must be re-observed when precision matters.

## Optimization reports

| Report | Typical default | Key dimensions and rules |
|---|---|---|
| Search placement | 7 days, Search | Condition type, keyword, campaign; traffic, auction, conversion and revenue metrics |
| Search queries | 7 days, Search, clicks > 0 | Query, category, brand, match type, campaign/group/keyword; query required |
| Placements | 30 days, Network, clicks > 10 | Placement type/name and campaign; placement required |
| Regions | 30 days, clicks > 10 | Target and physical-location region hierarchy |
| Audience | 30 days | Placement, gender, age, campaign; gender or age required |
| Devices | 30 days | Placement, device, OS, campaign; device required |
| Ad assets | 30 days | Ad type, title, text, image and video; title or text required |
| Products and catalogs | 30 days | Product/catalog name, category and vendor; one product field required |

Search-query row selection may expose «Добавить в минус-фразы» and «Добавить в
ключевые фразы». Placement rows may expose blocking or placement-management
actions. These are advertising mutations, not report operations.

## Campaign type and strategy reports

| Report | Typical default | Main output |
|---|---|---|
| All campaigns | 7 days, daily | Campaign totals and conversion economics |
| Performance campaigns | 7 days, daily, type filter | Spend, traffic, conversions, revenue, DRR |
| Reach campaigns | 7 days, daily, type filter | Spend, impressions, MRC visibility, CPM, SOV, clicks |
| Messenger reach | 7 days, daily, type filter | Spend, post views, clicks and conversions |
| App promotion | 7 days, daily, app type/system goal | Spend, traffic and conversion metrics; goal selector may be fixed |
| DOOH | 30 days, daily, DOOH type | Screen, OTS, CPT OTS and plays |
| Advertising cost share | 7 days, daily, DRR strategy | Income/value and DRR metrics |
| Maximum profit | 7 days, daily, profit strategy | Conversion value and value-based profit |

## Other optimization surfaces

### Dynamic places on Search

This is a separate overview. It can expose account/dynamic-place modes,
period, attribution and filters; cards for revenue, conversions, additional
clicks and impressions; visibility influence and key metrics.

If the account has no data, do not infer row controls or economics from the
empty shell.

### Call log

The call log exposes period, call status and campaign filters. Recordings are
time-limited. Treat recordings and phone metadata as sensitive personal data.

## Specialized reports

- Conversion-payment report: direct CSV download in the observed UI.
- Acts: period, optional VAT and download.
- Invalid traffic: period and download.
- Account audit: generated XLSX/PDF, updated on its own schedule.
- Industry overview: generated periodic overview.

Generated reports are not ordinary editable cube reports. Inspect what was
actually downloaded before claiming its fields or freshness.

## My reports

The page supports search, creating a report and opening saved reports. Row
actions include duplicate, rename and delete. All of these except opening and
searching change saved state.
