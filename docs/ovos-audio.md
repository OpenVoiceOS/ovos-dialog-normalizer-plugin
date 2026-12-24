# Where the plugin runs
<!-- agent-hint
covers: which speak messages reach the plugin, the session language, the run order and the ovos-audio releases.
source: ovos_dialog_normalizer_plugin/__init__.py, pyproject.toml; the loader is in ovos-audio (ovos_audio/service.py, ovos_audio/transformers.py) and ovos-plugin-manager (transformer_services.py)
generated: no
verify: python3 docs/check_examples.py
see: reading.md, ../README.md
-->

This page says which dialogs reach the plugin and how to set its place among the other dialog transformers.

## The path of a dialog

`ovos-audio` runs the dialog transformers between the `speak` message and the TTS engine.

```mermaid
flowchart LR
    S[speak message] --> Q{skill id present<br>and not blacklisted?}
    Q -- yes --> D[dialog transformers]
    Q -- no --> T[TTS engine]
    D --> T
```

A `speak` message has a skill id in `meta.skill` of its data, or in `skill_id` of its context. A `speak` message with no skill id goes to the TTS engine without a change. So does a message from a skill in `blacklisted_skills`.

## Session language

The plugin reads the language from the session in the message context. A context with no session gets the default session of `ovos-bus-client`. The plugin does not read the `lang` field of the `speak` message data.

## Run order

The plugin sets priority 5, and no configuration key changes it. The `ovos-audio` release decides what the number means.

| `ovos-audio` release | Which priority runs first | `order` list |
| --- | --- | --- |
| before 2.1.1a2 | the higher number | ignored |
| 2.1.1a2 and later | the lower number | sets the order |

With a lower number first, a transformer with a priority above 5 runs after this plugin. The plugin does not read the text that such a transformer writes. To read that text, put this plugin last in the `order` list:

```json
{
  "dialog_transformers": {
    "order": [
      "ovos-dialog-transformer-openai-plugin",
      "ovos-dialog-normalizer-plugin"
    ]
  }
}
```

In `ovos-audio` 2.1.1a2 and later, the `order` list also enables each plugin that it names. Such a plugin needs no entry of its own. An entry with `active` set to `false` still keeps the plugin unloaded. A dialog transformer that is not in the list does not run. Before 2.1.1a2, each plugin needs its own entry in `dialog_transformers`, so this example enables no plugin. The first name in this example is the dialog transformer of [ovos-openai-plugin](https://github.com/OpenVoiceOS/ovos-openai-plugin), which needs its own settings.

## ovos-audio releases

This plugin needs `ovos-plugin-manager` 2.10.0a1 or later. `ovos-audio` from 1.1.0 to 2.2.8a3 needs `ovos-plugin-manager` below 3.0.0, and the resolver can select a higher one. With an `ovos-audio` 2.x release before 2.2.9a1, upgrade `ovos-audio` to 2.2.9a1 or later. With `ovos-audio` 1.1.0 or a later 1.x release, add the bound to the install command:

```bash
uv pip install --prerelease=allow ovos-dialog-normalizer-plugin "ovos-plugin-manager<3.0.0"
```

A stable `ovos-audio` release before 1.1.0 needs `ovos-plugin-manager` below 2.0.0, so this plugin does not install next to it.

---
[← What the plugin reads](reading.md) · [Home](index.md)
