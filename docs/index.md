# OVOS Dialog Normalizer documentation
<!-- agent-hint
covers: the pages of the documentation in reading order.
source: ovos_dialog_normalizer_plugin/__init__.py, test/test_transform.py
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

The plugin turns the written dialog of a skill into the words that the voice of OpenVoiceOS says.

| Session language | Dialog | Text that goes to the TTS engine |
| --- | --- | --- |
| `de-DE` | `Es ist 14:30 Uhr.` | `Es ist vierzehn Uhr dreißig.` |

The [README](../README.md) gives the install command, the configuration and a Python example.

| Page | What you get there |
| --- | --- |
| [What the plugin reads](reading.md) | Example readings, the language rules and the limits. |
| [Where the plugin runs](ovos-audio.md) | Which dialogs reach the plugin, the session language and the run order. |
