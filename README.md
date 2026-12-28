# Målarbilds-generatorn

Skapar utskrivbara A4-målarbilder från motiv, ålder och önskad detaljnivå. Välj endast svartvit målarbild eller en liten färglagd referens (max 25 % av sidans höjd) ovanför en stor målarbild.

## Användning

- ChatGPT: bifoga Chat-ZIP och be att assistentkontexten används.
- ChatGPT Plugin, Claude Projects, Claude Skills, Claude Plugin och OpenCode: använd respektive pakets installationsanvisningar. Faktisk bildgenerering kräver bildverktyg i värden; annars levereras en prompt, inte en bild.
- Custom GPT: se [manuell installation](docs/custom-gpt-manual.md). Automatisk Custom GPT-distribution är borttagen i GPT Byggaren 1.7.1.

## Utveckling och release

Canonical instruktion: `canonical/instructions.md`. Referensmaterial och exempel: `knowledge/`. Projektkontrakt: `gpt-project.yaml`.

Motor: GPT Byggaren **1.7.1**, kanonisk installation versionshanterad i projektet. Projektversion: **1.1.0**.

```bash
python -m pip install pyyaml jsonschema pytest
PYTHONDONTWRITEBYTECODE=1 python scripts/lint_gpt_project.py
PYTHONDONTWRITEBYTECODE=1 python -m pytest -q -p no:cacheprovider
PYTHONDONTWRITEBYTECODE=1 python scripts/build_distributions.py --version "$(cat VERSION)"
PYTHONDONTWRITEBYTECODE=1 python scripts/validate_distributions.py
```

GitHub Actions bygger projekt-ZIP, sex runtimes och leveransmetadata. Release-taggen styr versionsnumret. Se [status](STATUS.md), [projekt](PROJECT.md) och [migrationsrapport](docs/migration-1.7.1.md).
