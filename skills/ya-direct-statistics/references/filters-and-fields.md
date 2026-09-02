# Filters and fields

Use this reference for complex report construction and validation.

## Filter logic

- Report settings contain grouping filters.
- Column settings contain metric filters.
- Different filter blocks combine with AND.
- Multiple values for Equals or Contains combine with OR.
- Multiple values for Not equals or Not contains combine with AND.
- Text filters can be repeated to create compound conditions.
- Lists can be pasted with commas or newlines.
- In Contains patterns, ^ matches one character and * matches any number.
- Older accounts may receive a default archived-campaign exclusion.

Observed operator families:

| Field type | Operators |
|---|---|
| Numeric metrics | >, ≥, <, ≤, =, ≠ |
| Dates/time | >, ≥, <, ≤, = |
| IDs/enums | =, ≠ |
| Strings | contains, not contains, equals, not equals |
| Exact-only | = |

Always report both visible and hidden template filters.

## Grouping families

- Detail: year, quarter, month, week, day.
- Campaigns: ID, name, type, status.
- Strategies: portfolio/package strategy, strategy type.
- Groups: ID, name.
- Targeting: condition type, keyword, audience/retargeting condition and
  target-audience adjustment.
- Search queries: query, category, brand mention, match type and matched phrase.
- Ads: ID, status, type, title, text, link, image, image name, video ID,
  preview, click place, format and text source.
- Products/catalogs: name, vendor and category.
- Placements: type, placement view, name, external network and messenger
  channel category.
- Target and physical regions: country, district, area, city and region.
- Technology: device, operating system and connection type.
- Audience: gender, age, purchasing power and category-spend level.
- Reach: genres/topics and inventory type.
- Apps: device manufacturer and OS version.
- DOOH: construction type, partner, address, screen/side and partner category.

## Metric families

- Traffic: spend, impressions, clicks, CTR, CPC, CPM and average bid.
- Search auctions: weighted impressions/CTR, average traffic volume,
  impression/click position and auction win rate.
- Unique users: reach and average frequency.
- Site behavior: bounce rate and page depth.
- Conversions: conversions, CR and CPA.
- Revenue: income, DRR, ROI and profit.
- Conversion value: value, value DRR/ROI and value profit.
- Engaged sessions: engagement level, cost and ratio.
- Reach: post views and SOV.
- Video: views, rate, price, 25/50/75/100% progress, completion cost and
  mute/unmute actions.
- Visibility: MRC visible, non-visible and undetermined impressions, measured
  share and visible share.
- DOOH: OTS, CPT OTS, play count and cost per thousand plays.

The live field catalog is larger and can vary by report type and account.
Discover current compatible fields rather than hard-coding a frozen count.

## Diagnostic checklist

Before explaining a missing row or mismatch:

1. Confirm account and report template.
2. Confirm period, timezone and inclusion of today.
3. Inspect hidden type/status filters and archived-object exclusion.
4. Confirm goals, attribution and VAT.
5. Check time detail and row granularity.
6. Check metric filters such as clicks or spend thresholds.
7. Distinguish no data from still loading, access denied or incompatible fields.
