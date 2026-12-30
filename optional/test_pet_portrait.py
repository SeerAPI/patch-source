import json
import re
from pathlib import Path


def test_mapping() -> None:
    path = Path(__file__).with_name("pet_portrait.json")
    rules = json.loads(path.read_bytes())["rules"]
    index = {r["display_id"]: r for r in rules}
    assert len(index) == len(rules) == 31
    assert sum(r["candidate"]["source"] == "unity" for r in rules) == 24
    assert index[15829]["candidate"]["source"] == "h5_fight"
    for display_id, rule in index.items():
        original, candidate = rule["original"], rule["candidate"]
        assert len(original["model_hashes"]) == 3
        for value in [original["bundle_hash"], *original["model_hashes"]]:
            assert re.fullmatch("[a-f0-9]{32}", value)
        for value in [
            original["pixels_sha256"],
            candidate["pixels_sha256"],
            candidate["png_sha256"],
        ]:
            assert re.fullmatch("[a-f0-9]{64}", value)
        target = candidate["resource_id"]
        assert type(display_id) is int and display_id > 0
        assert type(target) is int and target > 0
        if candidate["source"] == "unity":
            assert display_id != target
            partner = index[target]["candidate"]
            assert partner["source"] == "unity"
            assert partner["resource_id"] == display_id
        else:
            assert candidate["source"] == "h5_fight"
            assert target == (70 if display_id == 15829 else display_id)
