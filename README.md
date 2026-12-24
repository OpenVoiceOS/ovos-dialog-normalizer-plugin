# OVOS Dialog Normalizer
<!-- agent-hint
covers: what the plugin does, install, configuration, one example, links into docs/.
source: ovos_dialog_normalizer_plugin/__init__.py, pyproject.toml, test/test_transform.py
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

A dialog transformer plugin for [OpenVoiceOS](https://openvoiceos.org) (OVOS). It rewrites the written forms in a dialog into the words a speaker says, before the text goes to the text-to-speech (TTS) engine. For example, in `pt-PT` the engine gets `catorze e trinta` for `14:30`, and `Doutor` for `Dr.`. [text2spoken](https://github.com/TigreGotico/text2spoken) does the reading, in the language of the session.

## Install

Run this command in the environment that runs `ovos-audio`:

```bash
uv pip install --prerelease=allow ovos-dialog-normalizer-plugin
```

The release that uses text2spoken is a prerelease, and text2spoken publishes only prereleases, so the command needs `--prerelease=allow`. For an `ovos-audio` release before 2.2.9a1, read [the version bound](docs/ovos-audio.md#ovos-audio-releases) first.

## Configuration

An entry in `mycroft.conf` enables the plugin. Then restart `ovos-audio`.

```json
{
  "dialog_transformers": {
    "ovos-dialog-normalizer-plugin": {}
  }
}
```

The plugin reads no key of its own. The dialog transformer loader reads these keys:

| Key | Where it goes | Default | Effect |
| --- | --- | --- | --- |
| `active` | in the plugin entry | `true` | `false` keeps the plugin unloaded. |
| `blacklisted_skills` | in `dialog_transformers` | `["skill-ovos-icanhazdadjokes.openvoiceos"]` | No dialog transformer changes the dialogs of these skills. Your list replaces the default list. |
| `order` | in `dialog_transformers` | not set | The run order of the dialog transformers. See [run order](docs/ovos-audio.md#run-order). |

## Example

This Python code calls the plugin without `ovos-audio`:

```python
from ovos_bus_client.session import Session
from ovos_dialog_normalizer_plugin import DialogNormalizerTransformer

plugin = DialogNormalizerTransformer()
context = {"session": Session("test", lang="pt-PT").serialize()}
dialog, context = plugin.transform("O Dr. Silva pagou 2,50 € às 14:30.", context)
print(dialog)
# O Doutor Silva pagou dois euros e cinquenta cêntimos às catorze e trinta.
```

## Documentation

| Page | What you get there |
| --- | --- |
| [What the plugin reads](docs/reading.md) | Example readings, the language rules and the limits. |
| [Where the plugin runs](docs/ovos-audio.md) | Which dialogs reach the plugin, the session language and the run order. |
| [Dialog transformers](https://openvoiceos.github.io/beta-technical-manual/dialog-transformers/) | The page of the OVOS technical manual on this type of plugin. |

## Related projects

- [TigreGotico/text2spoken](https://github.com/TigreGotico/text2spoken) reads the written forms. To improve a reading, contribute there.
- [OpenVoiceOS/ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager) defines the `DialogTransformer` base class of this plugin.

## Contributing

Pull requests are welcome. Run the tests with `pytest test`.

## Credits

[TigreGotico](https://tigregotico.pt) developed this plugin for OpenVoiceOS under the [ILENIA](https://proyectoilenia.es) project.

<img src="img.png" width="128"/>

> This plugin was funded by the Ministerio para la Transformación Digital y de la Función Pública and Plan de Recuperación, Transformación y Resiliencia. It was funded by the EU, NextGenerationEU, within the framework of the project [ILENIA](https://proyectoilenia.es), reference 2022/TL22/00215337.

## License

MIT, as `pyproject.toml` declares.
