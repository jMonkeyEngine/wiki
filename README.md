# jMonkeyEngine documentation

This is the Markdown source of the 3.10 documentation, built with MkDocs Material. Run from this directory:

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
mkdocs serve -a 0.0.0.0:8100
```

The preview is available at `http://<your-computer-address>:8100/docs/<build_version>/`. Binding to `0.0.0.0` makes it accessible to devices on networks that can reach the host. For a local-only preview use `127.0.0.1:8100` instead.

```sh
mkdocs build --strict
python -m unittest discover -s scripts -p 'test_*.py'
```

Search is a client-side full-text index; it does not use a hosted service or semantic model. Published historical versions remain in the Pages branch.

## Versions and deployment

[`docs/version.json`](docs/version.json) is the source of truth:

- `build_version` is the folder overwritten by each build, such as `3.10`.
- `default_version` is the published version selected by the site root and `/docs/latest/`, such as `3.9`. It must already exist in the published site, unless it is the version being built.
- `historical_versions` supplies links to older releases in the local preview. The published selector uses the version folders found on `gh-pages` instead.

Set both to the same version when ready to promote it. For example, use `3.11` and `3.10` to update a preview without changing the default. A successful push to `master` builds the selected version and updates a checkout of `gh-pages`; other version folders and existing site files are retained. The selector on the Markdown site lists the versions found in that checkout. PRs and other branches build and test without publishing. The workflow uses a normal push and never force-pushes the Pages branch.

`/docs/latest/` contains generated redirects for HTML pages in the default release, preserving the corresponding paths, query and fragment. Links to paths absent from that release cannot be redirected automatically. Existing version-specific URLs and legacy resources are retained. The publisher refuses an unmanaged `docs/latest` directory instead of deleting it.

The documentation includes articles carried forward from the 3.9 wiki, with images and internal links. Technical review against 3.10 is tracked in [REVIEW-3.10.md](REVIEW-3.10.md).

The header repository link is configured with `repo_url` in `mkdocs.yml`; `edit_uri` independently points the page edit button to the wiki source.
