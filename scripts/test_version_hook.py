import json
import shutil
import subprocess
import unittest
from types import SimpleNamespace

from version_hook import on_post_page


class SourceCacheTest(unittest.TestCase):
    @unittest.skipUnless(shutil.which('node'), 'Node.js is needed to execute the browser script')
    def test_repository_change_invalidates_cached_source_once(self):
        config = SimpleNamespace(repo_url='https://github.com/jMonkeyEngine/jmonkeyengine')
        html = on_post_page('<html><head></head><body></body></html>', page=None, config=config)
        script = html.split('<script>', 1)[1].split('</script>', 1)[0]
        program = '''
const vm = require('vm');
const cache = new Map([['/docs/3.10/.__source', '{"stars":33,"forks":61}']]);
const sessionStorage = {
  getItem: key => cache.has(key) ? cache.get(key) : null,
  setItem: (key, value) => cache.set(key, value),
  removeItem: key => cache.delete(key)
};
const context = {__md_scope: {pathname: '/docs/3.10/'}, sessionStorage};
const run = () => vm.runInNewContext(SCRIPT, context);
run();
if (cache.has('/docs/3.10/.__source')) throw Error('stale data retained');
cache.set('/docs/3.10/.__source', 'current data');
run();
if (cache.get('/docs/3.10/.__source') !== 'current data') throw Error('current data cleared');
cache.set('/docs/3.10/.__source_repository', 'https://github.com/example/other');
run();
if (cache.has('/docs/3.10/.__source')) throw Error('changed repository was not invalidated');
'''.replace('SCRIPT', json.dumps(script))
        subprocess.run(['node', '-e', program], check=True, capture_output=True, text=True)


if __name__ == '__main__':
    unittest.main()
