"""Apply the shared version configuration to MkDocs builds and previews."""
import json
import re
from pathlib import Path


def on_config(config):
    source = Path(__file__).resolve().parents[1] / 'docs' / 'version.json'
    version = json.loads(source.read_text(encoding='utf-8'))['build_version']
    if not isinstance(version, str) or not re.fullmatch(r'[0-9]+(?:\.[0-9]+){1,2}(?:-[A-Za-z0-9.-]+)?', version):
        raise ValueError('Invalid build_version')
    config.site_url = f'https://wiki.jmonkeyengine.org/docs/{version}/'
    return config


def on_post_page(output, *, page, config):
    """Invalidate Material's source cache once when the repository changes."""
    repo_url = json.dumps(config.repo_url or '').replace('</', '<\\/')
    script = (
        '<script>try{const scope=__md_scope.pathname;'
        'const key=scope+".__source_repository";'
        f'const repo={repo_url};'
        'if(sessionStorage.getItem(key)!==repo){'
        'sessionStorage.removeItem(scope+".__source");'
        'sessionStorage.setItem(key,repo);}}catch(e){}</script>\n'
    )
    return output.replace('</head>', script + '  </head>', 1)
