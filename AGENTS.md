# AGENTS.md

`ovos-dialog-normalizer-plugin` is an OpenVoiceOS dialog transformer. It gives each dialog to `text2spoken.normalize` in the language of the session, before TTS.

## Map

| Path | What it holds |
| --- | --- |
| `ovos_dialog_normalizer_plugin/__init__.py` | `DialogNormalizerTransformer`, the whole plugin |
| `ovos_dialog_normalizer_plugin/version.py` | the version, written by the release workflows |
| `pyproject.toml` | dependencies and the `opm.transformer.dialog` entry point |
| `test/test_transform.py` | readings per language, failure and session behaviour |
| `docs/` | user pages, `check_examples.py` compares them with the source |
| `.github/workflows/` | CI, most jobs call `OpenVoiceOS/gh-automations` |

## Setup, tests and lint

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow -e ".[test]"
.venv/bin/pytest test -v
uvx ruff check .
python3 docs/check_examples.py
```

- `build-tests.yml` runs the `test` directory with the `test` extra.
- `lint.yml` runs `ruff check` and actionlint. A ruff finding does not fail the job. An actionlint finding in `.github/workflows/` fails it.
- `opm-check.yml` checks the plugin entry point.
- `license_check.yml` and `pip_audit.yml` check the dependencies.
- `repo-health.yml` checks the required files.

## Rules that a test or a workflow enforces

- The plugin passes the dialog and the full session tag to `text2spoken.normalize`, with no other change (`test_full_session_tag_reaches_text2spoken`, `test_contractions_stay_as_written`).
- A `text2spoken` error leaves the dialog unchanged and logs one warning that names the error and the language (`test_text2spoken_failure_leaves_dialog_unchanged`).
- `transform` returns the context object that it got (`test/test_transform.py:transform`).
- A new test file goes in `test/`, because `build-tests.yml` sets `test_path_strict`.
- `test_every_served_language_has_five_sentences` fixes the sentence count of each language in `SERVED`.

## Change rules

- Fix a wrong reading in [text2spoken](https://github.com/TigreGotico/text2spoken), not here.
- Do not edit `version.py`.
- Open pull requests against `dev`, with conventional commit titles.
