import pathlib
import re
import tomllib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAME = "python-expert-developer"


class AgentDefinitionTests(unittest.TestCase):
    def test_equivalent_host_instructions(self):
        md = (ROOT / ".claude" / "agents" / f"{NAME}.md").read_text(encoding="utf-8")
        toml = tomllib.loads((ROOT / ".codex" / "agents" / f"{NAME}.toml").read_text(encoding="utf-8"))
        self.assertEqual(toml["name"], NAME)
        self.assertRegex(md, rf"(?m)^name: {NAME}$")
        self.assertRegex(md, r"(?m)^model: inherit$")
        self.assertNotIn("model", toml)
        self.assertNotIn("model_reasoning_effort", toml)
        body = re.split(r"<!-- Agent version: [^>]+ -->", md, maxsplit=1)[1]
        self.assertEqual(body.strip(), toml["developer_instructions"].strip())
        self.assertIn("MyDevFactory", body)
        self.assertIn("NOT RUN", body)
        self.assertIn("synthetic", body.lower())

    def test_version_matches(self):
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        for path in (ROOT / ".claude" / "agents" / f"{NAME}.md",
                     ROOT / ".codex" / "agents" / f"{NAME}.toml"):
            self.assertIn(f"Agent version: {version}", path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
