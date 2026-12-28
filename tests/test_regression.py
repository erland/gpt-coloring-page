from pathlib import Path
import hashlib
import yaml

ROOT = Path(__file__).resolve().parents[1]

def test_original_content_preserved():
    assert hashlib.sha256((ROOT / 'canonical/instructions.md').read_bytes()[:5158]).hexdigest() == 'e5694687191e9ca9b3a8d1f0d50dbe7bf6d1ff8bdc4b0c5bd9f953326170d73f'
    assert hashlib.sha256((ROOT / 'src/conversation-starters/starters.md').read_bytes()).hexdigest() == '523aaf6bec80f6f3b2b935cf1d34aeb08a87bb0da2d66f9d247a5b0f68bd4ec5'
    assert hashlib.sha256((ROOT / 'knowledge/example-prompts.md').read_bytes()).hexdigest() == 'b1b78b29a8d9be9fc3424a2d61fe2ad55c9df4e8b022d456e7351d4af37688fa'
    assert hashlib.sha256((ROOT / 'knowledge/age-complexity-guide.md').read_bytes()).hexdigest() == '95d1cf0c975e4d1f7d6b905cf5cb99fba997d3dea42b5b2631008896f1a9ac1b'
    assert hashlib.sha256((ROOT / 'knowledge/fallback-prompt-guide.md').read_bytes()).hexdigest() == '61fa2a4aad5eee5267c2cb39321d7502c15724909a5e7e9b283a0fbcbe3928f6'
    assert hashlib.sha256((ROOT / 'knowledge/layout-and-print-guide.md').read_bytes()).hexdigest() == '89929324e649bdabfc9af88114aa5bc202f7d309696b6df74d8ed421f1d4da38'

def test_runtime_contract():
    cfg = yaml.safe_load((ROOT / "gpt-project.yaml").read_text())
    assert len(cfg["build_system"]["runtime_targets"]) == 6
    assert cfg["runtime"]["custom_gpt"]["enabled"] is False
    assert cfg["capabilities"]["requirements"]["image_generation"]["level"] == "required"
    assert cfg["tools"]["tools"] == []
    text = (ROOT / cfg["instructions"]["canonical"]).read_text()
    assert "Prompten är en reservleverans, inte en färdig målarbild." in text
