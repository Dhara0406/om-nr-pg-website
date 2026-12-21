from conftest import ROOT


def test_readme_sections():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    for heading in ["## Edit content", "## Add photos", "## Set up the reviews widget", "## Deploy"]:
        assert heading in text, heading
