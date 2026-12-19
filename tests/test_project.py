import argparse
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import project
import run_checks


class ProjectTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def put(self, rel, text=''):
        f = self.root / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding='utf-8')

    def test_empty(self):
        self.assertIn('未识别', project.inspect(self.root)['next'])

    def test_reference_is_not_the_product(self):
        self.put('SKILL.md')
        self.put('assets/demo/package.json')
        self.put('references/templates/AGENTS.md')
        data=project.inspect(self.root)
        self.assertEqual([m['type'] for m in data['modules']],['Agent Skill'])
        self.assertEqual(data['entries'],[])

    def test_mixed(self):
        self.put('mobile/app/src/main/AndroidManifest.xml')
        self.put('app/package.json',json.dumps({'scripts':{'test':'never-print-or-run'},'version':'1.2.3'}))
        self.put('app/pnpm-lock.yaml')
        self.put('node_modules/other/package.json')
        self.put('secrets/go.mod')
        self.put('.env','never-print-or-run')
        with patch('subprocess.run') as run:
            data = project.inspect(self.root)
            run.assert_not_called()
        self.assertEqual(len(data['modules']),2)
        self.assertIn('Android',str(data))
        self.assertIn('1.2.3',str(data))
        self.assertNotIn('never-print-or-run',str(data))
        self.assertEqual(data['locks'],['app/pnpm-lock.yaml'])

    def test_broken_manifest(self):
        self.put('package.json','{')
        self.assertIn('warning',project.inspect(self.root)['modules'][0])

    def test_deep(self):
        self.put('a/b/c/d/e/f/g/go.mod')
        self.assertTrue(project.inspect(self.root)['limited'])

    def run_check(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return run_checks.cmd_run(argparse.Namespace(project=self.root,only=None,yes=True,json=True,timeout=5))

    def test_docs_never_execute(self):
        self.put('AGENTS.md','- `python example.py`')
        with patch('subprocess.run') as run:
            self.assertEqual(self.run_check(),2)
            run.assert_not_called()

    def test_missing_tool(self):
        self.put('Cargo.toml')
        with patch('shutil.which',return_value=None):
            self.assertEqual(self.run_check(),2)

    def test_success_and_failure(self):
        self.put('package.json','{"scripts":{"test":"ignored"}}')
        with patch('shutil.which',return_value='npm'), patch('subprocess.run') as run:
            run.return_value.stdout=run.return_value.stderr=''
            for code in (0,1):
                run.return_value.returncode=code
                self.assertEqual(self.run_check(),code)
                self.assertFalse(run.call_args.kwargs['shell'])

    def test_links(self):
        import re
        root=Path(__file__).resolve().parents[1]
        for f in [root/'SKILL.md',root/'README.md',*(root/'references').rglob('*.md')]:
            for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf-8')):
                if '://' not in link and not link.startswith('#'):
                    self.assertTrue((f.parent/link.split('#')[0]).exists(),(f,link))

if __name__=='__main__':
    unittest.main()
