# ya-direct-statistics

[![Validate](https://github.com/rdsolod-ui/ya-direct-statistics/actions/workflows/validate.yml/badge.svg)](https://github.com/rdsolod-ui/ya-direct-statistics/actions/workflows/validate.yml)
[![skills.sh](https://skills.sh/b/rdsolod-ui/ya-direct-statistics)](https://skills.sh/rdsolod-ui/ya-direct-statistics/ya-direct-statistics)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e.svg)](LICENSE)

An installable Agent Skill for building, auditing and safely operating Yandex
Direct statistics reports.

It covers Report Wizard, report library, My reports, filters, groupings,
metrics, goals, attribution, VAT, tables, charts, downloads and specialized
reports. The package contains no advertiser exports, credentials or private
account data.

## Install in Codex

~~~bash
npx --yes skills add rdsolod-ui/ya-direct-statistics \
  --skill ya-direct-statistics \
  --agent codex \
  --global \
  --copy \
  --yes
~~~

Invoke:

~~~text
Use $ya-direct-statistics to build a Yandex Direct search-query report for the
last 30 days and explain every filter. Do not change campaigns.
~~~

## Кратко на русском

Skill помогает Codex:

- выбирать правильный отчёт Яндекс Директа;
- задавать период, цели, атрибуцию, НДС и детализацию;
- работать с группировками, метриками и операторами фильтров;
- проверять скрытые фильтры библиотечных шаблонов;
- диагностировать пустые или противоречивые результаты;
- отделять read-only анализ от сохранения, выгрузки и изменения РК;
- требовать отдельное согласование минус-фраз, ключевых фраз и площадок.

## Structure

~~~text
skills/ya-direct-statistics/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── browser-safety.md
│   ├── filters-and-fields.md
│   ├── official-sources.md
│   ├── report-builder.md
│   └── report-library.md
└── scripts/check_official_docs.py
~~~

## Validate

~~~bash
python3 tools/validate_skill.py skills/ya-direct-statistics
python3 -m unittest discover -s tests -v
python3 -m py_compile \
  skills/ya-direct-statistics/scripts/check_official_docs.py \
  tools/validate_skill.py \
  tools/package_release.py
npx --yes skills add . --list
python3 skills/ya-direct-statistics/scripts/check_official_docs.py
~~~

## Safety and trademark

The skill is read-only by default. Saving, downloading, sharing or deleting a
report, adding keywords or negative keywords, blocking placements, and changing
campaign objects require explicit authorization for the exact scope.

This independent project is not affiliated with, endorsed by or sponsored by
Yandex. Yandex, Яндекс, Direct and Директ names and trademarks belong to their
respective owners.
