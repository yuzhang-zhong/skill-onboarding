"""python -m unittest discover -s tests"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"


class SkillSource(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.home = Path(self.tmp.name).resolve() / "home"
        self.home.mkdir()

    def skill(self, where, head=""):
        folder = self.home / where
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text("---\nname: x\n{}---\n\nauthor: someone/else\n".format(head), encoding="utf-8")
        return folder

    def write(self, where, data):
        path = self.home / where
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data if isinstance(data, str) else json.dumps(data), encoding="utf-8")

    def source(self, folder):
        env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home), "PYTHONIOENCODING": "utf-8"}
        env.pop("XDG_STATE_HOME", None)
        run = subprocess.run([sys.executable, str(SCRIPTS / "onboarding_state.py"), "source", str(folder), "--json"],
                             env=env, capture_output=True, encoding="utf-8", check=True)
        found = json.loads(run.stdout)
        return found["source"], found.get("recorded_by"), found.get("self_reported")

    def test_no_record_is_unknown(self):
        self.assertEqual(self.source(self.skill(".claude/skills/pdf")), (None, None, None))

    def test_a_broken_record_is_unknown(self):
        self.write(".agents/.skill-lock.json", "{not json")
        self.write(".claude/plugins/installed_plugins.json", [])
        self.assertEqual(self.source(self.skill(".claude/skills/pdf"))[0], None)

    def test_npx_skills_for_the_user(self):
        self.write(".agents/.skill-lock.json", {"skills": {"pdf": {"source": "a/b", "sourceType": "github", "sourceUrl": "https://github.com/a/b.git"}}})
        self.assertEqual(self.source(self.skill(".claude/skills/pdf")), ("github.com/a/b", "npx skills", False))
        # A skill of the same name in a project was not installed by that record.
        self.assertIsNone(self.source(self.skill("work/.claude/skills/pdf"))[0])

    def test_npx_skills_for_a_project(self):
        self.write("work/skills-lock.json", {"skills": {"pdf": {"source": "a/b", "sourceType": "github"}}})
        self.assertEqual(self.source(self.skill("work/.claude/skills/pdf"))[0], "github.com/a/b")

    def test_a_website_is_shown_as_it_is(self):
        self.write("work/skills-lock.json", {"skills": {"pdf": {"source": "https://vercel-kit.surge.sh", "sourceType": "well-known"}}})
        self.assertEqual(self.source(self.skill("work/.claude/skills/pdf"))[0], "vercel-kit.surge.sh")

    def test_claude_plugin_wins_over_a_record_that_only_shares_the_name(self):
        folder = self.skill(".claude/plugins/cache/market/tools/1.0/skills/pdf")
        self.write(".claude/plugins/installed_plugins.json", {"plugins": {"tools@market": [{"installPath": str(folder.parent.parent)}]}})
        self.write(".claude/plugins/known_marketplaces.json", {"market": {"source": {"source": "github", "repo": "a/market"}}})
        self.write(".agents/.skill-lock.json", {"skills": {"pdf": {"source": "other/pdf", "sourceType": "github"}}})
        self.assertEqual(self.source(folder), ("github.com/a/market", "Claude Code plugin marketplace", False))

    def test_git_clone_without_the_token_in_its_address(self):
        folder = self.skill(".claude/skills/pdf")
        self.write(".claude/skills/pdf/.git/config", '[core]\n\tbare = false\n[remote "origin"]\n\turl = https://me:secret@github.com/a/b.git\n\tfetch = +refs/heads/*:refs/remotes/origin/*\n')
        self.assertEqual(self.source(folder), ("github.com/a/b", "git clone", False))
        self.write(".claude/skills/pdf/.git/config", '[remote "origin"]\n\turl = git@github.com:a/b.git\n')
        self.assertEqual(self.source(folder)[0], "github.com/a/b")

    def test_the_repository_around_a_skill_is_not_its_source(self):
        self.write(".claude/.git/config", '[remote "origin"]\n\turl = https://github.com/me/dotfiles\n')
        self.assertIsNone(self.source(self.skill(".claude/skills/pdf"))[0])

    def test_gh_skill_is_only_the_files_own_word(self):
        folder = self.skill(".claude/skills/pdf", "metadata:\n  github-repo: https://github.com/a/b\n")
        self.assertEqual(self.source(folder), ("github.com/a/b", "gh skill", True))


if __name__ == "__main__":
    unittest.main()
