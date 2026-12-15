# Reconcile exports before recommending changes

Prepare two independent exports, one grouped by day and placement or ad, the other by day and campaign. Use identical account, campaign, filters, dates, timezone, currency, VAT basis, goals and attribution. Preserve IDs as strings. A row containing several clicks gives an average CPC. It does not identify the debit for a particular visitor.

While an export is queued, poll the identical request including ReportName and respect retryIn within a bounded deadline. Mark timeouts unavailable. Record response time, returned row count, paging and sampling. Set complete=true only after validating those checks. Never infer a zero row from a missing day. Verify a real zero before providing an explicit zero row. Separate the moving current day and days with attribution lag from closed decision dates.

Run `python scripts/reconcile_reports.py references/reconcile-example.json` inside the skill. Replace the example with a private local input. Each key identifies a unique combination of all non-date dimensions within that export. Supply decimal strings for amounts and an explicit daily rounding tolerance in the same currency. The checker handles integer goal counts and up to 366 dates per window. Reject fractional attribution instead of rounding it away. Split longer windows.

Exit 0 verifies arithmetic only. Exit 1 means unavailable, empty, mismatched scope or discrepancies. Exit 2 indicates invalid input. Opposite discrepancies on different days never cancel. Resolve each day independently before handing off to placement review. An arithmetic match does not prove that the CRM received an individual lead.
