"""The IAM policies shipped with the tool."""


def test_the_shipped_read_policies_grant_describe_managed_prefix_lists():
    import json
    from pathlib import Path

    root = Path(__file__).resolve().parents[2]
    for name in ("iam-policy.json", "iam-policy-read.json"):
        doc = json.loads((root / name).read_text(encoding="utf-8"))
        actions = [a for s in doc["Statement"] for a in ([s["Action"]] if isinstance(s["Action"], str) else s["Action"])]
        assert "ec2:DescribeManagedPrefixLists" in actions, name
