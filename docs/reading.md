# What the plugin reads
<!-- agent-hint
covers: example readings, the language tag, white space, the limits of each language and the failure behaviour.
source: ovos_dialog_normalizer_plugin/__init__.py, test/test_transform.py
generated: no
verify: python3 docs/check_examples.py
see: ovos-audio.md, ../README.md
-->

This page shows what the plugin does to a dialog, and where the reading stops.

## Examples

The tests of the plugin assert each of these readings.

| Session language | Dialog | Text that goes to the TTS engine |
| --- | --- | --- |
| `pt-PT` | `O Dr. Silva pagou 2,50 € às 14:30.` | `O Doutor Silva pagou dois euros e cinquenta cêntimos às catorze e trinta.` |
| `pt-PT` | `Tenho 16 anos.` | `Tenho dezasseis anos.` |
| `pt-BR` | `Tenho 16 anos.` | `Tenho dezesseis anos.` |
| `fr-FR` | `Il a 70 ans.` | `Il a soixante-dix ans.` |
| `de-DE` | `Es ist 14:30 Uhr.` | `Es ist vierzehn Uhr dreißig.` |
| `en-GB` | `We met on 12/03/2024.` | `We met on the twelfth of March twenty twenty-four.` |
| `en-US` | `We met on 12/03/2024.` | `We met on December third twenty twenty-four.` |
| `en-US` | `I'm sure it's 5 km and we can't walk 12 km.` | `I'm sure it's five kilometers and we can't walk twelve kilometers.` |
| `es-ES` | `Cuesta 3 €.` | `Cuesta tres euros.` |
| `fr-BE` | `Il a 70 ans.` | `Il a septante ans.` |
| `fr-CH` | `Il a 90 ans.` | `Il a nonante ans.` |
| `gl-ES` | `Teño 3 gatos.` | `Teño tres gatos.` |

## The language tag

The plugin gives text2spoken the full language tag of the session, such as `pt-BR` or `en-GB`. The tag selects the variety. For example, `en-US` reads `12/03/2024` as December third, and `en-GB` reads it as the twelfth of March.

## What stays as written

- English contractions such as `I'm` and `can't` stay as written, because a speaker says them as written.
- White space at the start and at the end of a dialog stays.
- A dialog that holds only white space stays as it is.

## Limits by language

The forms that text2spoken reads differ by language. A form is a type of written text, such as a date, a sum of money or an abbreviation. The [coverage page of text2spoken](https://github.com/TigreGotico/text2spoken/blob/dev/docs/coverage.md) lists the forms of each language. To print the forms of one language, run this command in the environment that holds the plugin:

```bash
python3 -c "from text2spoken import supports; print(sorted(f.value for f in supports('pt-PT').forms))"
```

A language with no language file in text2spoken reads at most cardinal numbers and decimals, and its other written forms stay as written. See [a language with no file](https://github.com/TigreGotico/text2spoken/blob/dev/docs/how-it-reads.md#a-language-with-no-file).

The plugin gives no parameters to text2spoken, so the defaults of text2spoken apply. The configuration of the plugin cannot change them. [The forms](https://github.com/TigreGotico/text2spoken/blob/dev/docs/how-it-reads.md#the-forms) shows which forms are off by default.

To improve a reading or to add a language, contribute to [text2spoken](https://github.com/TigreGotico/text2spoken).

## Failures

If text2spoken raises an error, the plugin logs a warning with the dialog, the language and the error. The dialog then goes to the TTS engine without a change.

---
[Home](index.md) · [Next →](ovos-audio.md)
