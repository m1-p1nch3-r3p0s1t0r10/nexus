from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
def test_builtin_agent_manifests_have_required_fields():
    files=list((ROOT/"agents").glob("*.yaml"))
    assert len(files)>=6
    for path in files:
        data=yaml.safe_load(path.read_text(encoding="utf-8"))
        assert {"key","version","name","role","system_prompt","capabilities","tools","permissions","limits"}.issubset(data)
        assert data["limits"]["max_iterations"]>0
