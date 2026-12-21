import json
from pathlib import Path
import tempfile
import unittest
from types import SimpleNamespace
import version_hook
from publish import load_config, publish


class PublishingTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        root = Path(self.temp.name)
        self.site, self.build = root / 'site', root / 'build'
        self.site.mkdir()
        self.build.mkdir()
        (self.build / 'index.html').write_text('new build')
        (self.build / 'guide').mkdir()
        (self.build / 'guide/index.html').write_text('guide')
        old = self.site / 'docs/3.9'
        old.mkdir(parents=True)
        (old / 'documentation.html').write_text('legacy home')
        (old / 'other.html').write_text('legacy page')
        (self.site / 'CNAME').write_text('wiki.jmonkeyengine.org')

    def tearDown(self):
        self.temp.cleanup()

    def test_preview_keeps_legacy_default_and_other_files(self):
        publish(self.site, self.build, {'build_version': '3.10', 'default_version': '3.9'})
        self.assertEqual((self.site / 'docs/3.9/other.html').read_text(), 'legacy page')
        self.assertEqual((self.site / 'CNAME').read_text(), 'wiki.jmonkeyengine.org')
        self.assertIn('/docs/3.9/documentation.html', (self.site / 'index.html').read_text())
        self.assertIn('/docs/3.9/other.html', (self.site / 'docs/latest/other.html').read_text())
        self.assertEqual({v['version'] for v in json.loads((self.site / 'versions.json').read_text())['versions']}, {'3.9', '3.10'})

    def test_build_overwrites_only_target_and_promotes(self):
        publish(self.site, self.build, {'build_version': '3.10', 'default_version': '3.9'})
        (self.site / 'docs/3.10/stale').write_text('stale')
        publish(self.site, self.build, {'build_version': '3.10', 'default_version': '3.10'})
        self.assertFalse((self.site / 'docs/3.10/stale').exists())
        self.assertEqual((self.site / 'docs/3.9/other.html').read_text(), 'legacy page')
        self.assertIn('/docs/3.10/guide/index.html', (self.site / 'docs/latest/guide/index.html').read_text())
        self.assertIn('/docs/3.10/index.html', (self.site / 'index.html').read_text())

    def test_root_error_page_follows_default_not_preview(self):
        (self.site / '404.html').write_text('legacy error')
        (self.build / '404.html').write_text('3.10 error')
        publish(self.site, self.build, {'build_version': '3.10', 'default_version': '3.10'})
        self.assertEqual((self.site / '404.html').read_text(), '3.10 error')
        self.assertFalse((self.site / 'docs/latest/404.html').exists())

        (self.build / '404.html').write_text('preview error')
        publish(self.site, self.build, {'build_version': '3.11', 'default_version': '3.10'})
        self.assertEqual((self.site / '404.html').read_text(), '3.10 error')
        self.assertEqual((self.site / 'docs/3.11/404.html').read_text(), 'preview error')

    def test_mkdocs_hook_uses_the_build_version(self):
        source = Path(self.temp.name) / 'source'
        (source / 'scripts').mkdir(parents=True)
        (source / 'docs').mkdir()
        (source / 'docs/version.json').write_text('{"build_version": "3.11", "default_version": "3.10"}')
        original = version_hook.__file__
        try:
            version_hook.__file__ = str(source / 'scripts/version_hook.py')
            config = version_hook.on_config(SimpleNamespace())
            self.assertEqual(config.site_url, 'https://wiki.jmonkeyengine.org/docs/3.11/')
        finally:
            version_hook.__file__ = original

    def test_new_release_does_not_overwrite_previous_build(self):
        publish(self.site, self.build, {'build_version': '3.10', 'default_version': '3.9'})
        (self.build / 'index.html').write_text('next version')
        publish(self.site, self.build, {'build_version': '3.11', 'default_version': '3.10'})
        self.assertEqual((self.site / 'docs/3.10/index.html').read_text(), 'new build')
        self.assertEqual((self.site / 'docs/3.11/index.html').read_text(), 'next version')
        self.assertIn('/docs/3.10/index.html', (self.site / 'index.html').read_text())

    def test_lists_and_preserves_every_historical_version(self):
        legacy = {}
        for version in ('3.2', '3.3', '3.4', '3.8'):
            folder = self.site / 'docs' / version
            folder.mkdir(parents=True)
            (folder / 'index.html').write_text('legacy entry ' + version)
            (folder / 'guide.html').write_text('legacy guide ' + version)
            legacy[version] = (folder / 'guide.html').read_bytes()

        publish(self.site, self.build, {'build_version': '3.10', 'default_version': '3.9'})

        manifest = json.loads((self.site / 'versions.json').read_text())
        versions = {item['version']: item['url'] for item in manifest['versions']}
        self.assertEqual(set(versions), {'3.2', '3.3', '3.4', '3.8', '3.9', '3.10'})
        for version, contents in legacy.items():
            self.assertEqual((self.site / 'docs' / version / 'guide.html').read_bytes(), contents)
            self.assertEqual(versions[version], f'/docs/{version}/index.html')

    def test_rejects_unmanaged_latest_and_invalid_version(self):
        (self.site / 'docs/latest').mkdir()
        with self.assertRaises(ValueError):
            publish(self.site, self.build, {'build_version': '3.10', 'default_version': '3.9'})
        config = self.site / 'config.json'
        config.write_text('{"build_version":"../3.9", "default_version":"3.9"}')
        with self.assertRaises(ValueError):
            load_config(config)

    def test_rejects_missing_default_before_overwriting(self):
        with self.assertRaises(ValueError):
            publish(self.site, self.build, {'build_version': '3.10', 'default_version': '3.8'})
        self.assertFalse((self.site / 'docs/3.10').exists())


if __name__ == '__main__':
    unittest.main()
