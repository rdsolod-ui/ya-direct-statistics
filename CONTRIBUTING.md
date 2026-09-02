# Contributing

Contributions are welcome through GitHub issues and pull requests.

Keep the skill focused on Yandex Direct statistics and read-only by default.
Link official sources instead of mirroring their documentation. Use synthetic
examples and never commit advertiser data, credentials, cookies or internal
account identifiers.

Run before opening a pull request:

~~~bash
python3 tools/validate_skill.py skills/ya-direct-statistics
python3 -m unittest discover -s tests -v
python3 -m py_compile skills/ya-direct-statistics/scripts/check_official_docs.py tools/*.py
npx --yes skills add . --list
~~~
