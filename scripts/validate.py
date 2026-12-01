"""Validate the local catalog without network access or third-party packages."""
import collections
import csv
import json
import pathlib
import re

root = pathlib.Path(__file__).resolve().parents[1]
skills = json.loads((root / 'data/skills.json').read_text())
repos = json.loads((root / 'data/repositories.json').read_text())
by_repo = {r['repository']: r for r in repos}
assert len(skills) == 250, 'Expected 250 skills'
counts = collections.Counter(s['topic'] for s in skills)
assert len(counts) == 15 and min(counts.values()) >= 10, counts
assert len({(s['repo'], s['path']) for s in skills}) == len(skills), 'Duplicate source'
assert len({s['skill_name'] for s in skills}) == len(skills), 'Duplicate skill name'
for r in repos:
    assert r['stars'] > 10000 and len(r['evidence']) >= 2, r
    assert re.fullmatch(r'[0-9a-f]{40}', r['commit']), r
for s in skills:
    r = by_repo[s['repo']]
    assert s['stars'] == r['stars'] and re.fullmatch(r'[0-9a-f]{40}', s['sha']), s['name']
    assert s['checked_on'] == r['checked_on'], s['name']
    assert s['path'].endswith('/SKILL.md') and s['description'], s['name']
    assert (re.fullmatch(r'[0-9a-f]{64}', s.get('content_sha256', '')) or re.fullmatch(r'[0-9a-f]{40}', s.get('git_blob_sha', ''))), s['name']
    assert s['source_url'] == f"https://github.com/{s['repo']}/blob/{s['sha']}/{s['path']}", s['name']
    topic = root / 'topics' / (s['topic_slug'] + '.md')
    assert s['source_url'] in topic.read_text(), s['name']
with (root / 'data/skills.csv').open(newline='') as f:
    rows = list(csv.DictReader(f))
assert len(rows) == len(skills)
for s, row in zip(skills, rows):
    assert all(str(s[k]) == value for k, value in row.items()), s['name']
for md in root.rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)', md.read_text()):
        if target.startswith(('https://', 'http://', '#', 'mailto:')):
            continue
        assert (md.parent / target.split('#')[0]).exists(), (md, target)
assert (root / 'assets/banner.svg').exists()
assert repos == sorted(repos, key=lambda r: -r['stars']), 'Source collections are not sorted by stars'
featured = json.loads((root / 'data/featured.json').read_text())
assert len(featured) == 15
assert len({f['name'] for f in featured}) == 15
assert len({f['audience'] for f in featured}) == 5
catalog = {s['name']: s for s in skills}
for f in featured:
    assert f['name'] in catalog and f['source_url'] == catalog[f['name']]['source_url']
    assert f['tags'] and f['inputs'] and f['outputs'] and f['example_prompt']
    for guide in ('STARTER_PATHS.md', 'GOALS.md'):
        assert f['source_url'] in (root / 'guides' / guide).read_text()
    for field in ('source_reviewed_on', 'installation_tested_on', 'task_tested_on'):
        assert f[field] is None or re.fullmatch(r'\d{4}-\d{2}-\d{2}', f[field])
assert skills == sorted(skills, key=lambda s: (-s['stars'], s['repo'].casefold(), s['skill_name'].casefold()))
for topic in counts:
    rows = [x for x in skills if x['topic'] == topic]
    page = (root / 'topics' / (rows[0]['topic_slug'] + '.md')).read_text()
    positions = [page.index(x['source_url']) for x in rows]
    assert positions == sorted(positions), topic
print('PASS: 15 featured selections across five audiences; direct source links consistent.')
print(f'PASS: {len(skills)} unique skills; {len(counts)} topics with at least 10 each; {len(repos)} qualified source collections; CSV and local links sorted by stars.')
