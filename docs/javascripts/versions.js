(() => {
  const script = document.currentScript;
  const buildRoot = new URL('../', script.src);
  const siteRoot = new URL('../../../', script.src);
  Promise.all([
    fetch(new URL('version.json', buildRoot)).then(r => r.json()),
    fetch(new URL('versions.json', siteRoot)).then(r => r.ok ? r.json() : null).catch(() => null)
  ]).then(([config, manifest]) => {
    const nav = document.querySelector('.md-header__inner');
    if (!nav) return;
    const label = document.createElement('label');
    label.className = 'version-picker';
    label.setAttribute('aria-label', 'Documentation version');
    const select = document.createElement('select');
    select.setAttribute('aria-label', 'Documentation version');
    const versions = manifest ? manifest.versions : [
      {version: config.build_version, url: buildRoot.href},
      ...[...new Set([config.default_version, ...(config.historical_versions || [])])]
        .filter(version => version !== config.build_version)
        .map(version => ({
          version,
          url: `https://wiki.jmonkeyengine.org/docs/${encodeURIComponent(version)}/`
        }))
    ];
    for (const item of versions) {
      const option = document.createElement('option');
      option.textContent = item.version + (item.version === (manifest?.default_version ?? config.default_version) ? ' (latest)' : '');
      option.value = item.url;
      option.selected = item.version === config.build_version;
      select.append(option);
    }
    select.addEventListener('change', () => { location.href = select.value; });
    label.append(select);
    nav.append(label);
  }).catch(() => {});
})();
