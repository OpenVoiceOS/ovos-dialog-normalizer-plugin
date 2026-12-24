"""Compare the readings, names and numbers in the pages with the source files.

Standard library only. The source files are read as text, so nothing is imported or run.
Not compared: the loader keys and the run order, which live in ovos-audio and ovos-plugin-manager.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]
HEADER = "| Session language | Dialog | Text that goes to the TTS engine |"
errors = []


def tested_readings():
    """(language, dialog, spoken text) triples that test/test_transform.py asserts."""
    tree = ast.parse((ROOT / "test" / "test_transform.py").read_text(encoding="utf-8"))
    found = set()
    for node in tree.body:
        if isinstance(node, ast.Assign) and node.targets[0].id in ("GOLD", "CLDR_CARDINALS"):
            found.update(ast.literal_eval(node.value))
        if not isinstance(node, ast.FunctionDef):
            continue
        texts, calls = {}, {}
        for sub in ast.walk(node):
            if not isinstance(sub, ast.Assign) or not isinstance(sub.targets[0], ast.Name):
                continue
            name, value = sub.targets[0].id, sub.value
            if isinstance(value, ast.Constant):
                texts[name] = value.value
            elif isinstance(value, ast.Call) and getattr(value.func, "id", "") == "transform":
                calls[name] = value.args[1:3]
        for sub in ast.walk(node):
            if isinstance(sub, ast.Assert) and isinstance(sub.test, ast.Compare):
                left, right = sub.test.left, sub.test.comparators[0]
                if isinstance(left, ast.Name) and left.id in calls and isinstance(right, ast.Constant):
                    text, lang = calls[left.id]
                    found.add((lang.value, texts[text.id], right.value))
    return found


source = (ROOT / "ovos_dialog_normalizer_plugin" / "__init__.py").read_text(encoding="utf-8")
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
entry, target = next(iter(project["entry-points"]["opm.transformer.dialog"].items()))
class_name = target.split(":")[1]
cls = next(n for n in ast.parse(source).body if isinstance(n, ast.ClassDef) and n.name == class_name)
init = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "__init__")
defaults = dict(zip([a.arg for a in init.args.args][-len(init.args.defaults):],
                    [ast.literal_eval(d) for d in init.args.defaults]))
readings = tested_readings()
rows = blocks = priorities = installs = 0

for page in PAGES:
    text = page.read_text(encoding="utf-8")
    name = page.relative_to(ROOT)
    in_table = False
    for line in text.splitlines():
        if line == HEADER:
            in_table = True
        elif in_table and not line.startswith("|"):
            in_table = False
        elif in_table and not line.startswith("| ---"):
            row = tuple(re.findall(r"`([^`]*)`", line))
            rows += 1
            if row not in readings:
                errors.append(f"{name}: no test asserts the reading {row}")
    for block in re.findall(r"^```json\n(.*?)^```", text, re.S | re.M):
        section = json.loads(block)["dialog_transformers"]
        blocks += 1
        if entry not in section and entry not in section.get("order", []):
            errors.append(f"{name}: a JSON block does not name the entry point {entry}")
    for code in re.findall(r"^```python\n(.*?)^```", text, re.S | re.M):
        lang = re.search(r'lang="([^"]+)"', code).group(1)
        dialog = re.search(r'plugin\.transform\("([^"]+)"', code).group(1)
        spoken = re.search(r"^# (.+)$", code, re.M).group(1)
        rows += 1
        if (lang, dialog, spoken) not in readings:
            errors.append(f"{name}: no test asserts the Python example {(lang, dialog, spoken)}")
        if f"import {class_name}" not in code:
            errors.append(f"{name}: the Python example does not import {class_name}")
    for number in re.findall(r"priority (\d+), and no configuration key", text):
        priorities += 1
        if int(number) != defaults["priority"]:
            errors.append(f"{name}: priority {number}, the code has {defaults['priority']}")
    for package in re.findall(r"^uv pip install --prerelease=allow (\S+)", text, re.M):
        installs += 1
        if package != project["name"]:
            errors.append(f"{name}: installs {package}, the project is {project['name']}")

if "self.config" in source:
    errors.append("the plugin reads self.config, but the README says it reads no key of its own")
if not (rows and blocks and priorities and installs):
    errors.append("a comparison found nothing to compare")
print(f"compared {rows} readings, {blocks} JSON blocks, {priorities} priority values, "
      f"{installs} install lines, with {len(readings)} tested readings")
for error in errors:
    print(error)
sys.exit(1 if errors else 0)
