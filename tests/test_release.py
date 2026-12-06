"""Focused checks for the current-source candidate; no services or network."""
import copy
import hashlib
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
ACTIVE = {'otc', 'obc', 'opc', 'ofr', 'olr', 'ovr', 'oucc', 'osr'}


def read(path):
    return json.loads((ROOT / path).read_text())


def validator(family, version='0.2.0'):
    root = Path('archive/0.1.0') if version == '0.1.0' else Path('.')
    return Draft202012Validator(read(root / f'schemas/{family}/{version}/schema.json'),
                               format_checker=FormatChecker())


class CandidateRelease(unittest.TestCase):
    def test_historical_versioned_bytes_are_preserved(self):
        files = read('archive/0.1.0-files.json')
        self.assertEqual(len(files), 192)
        for entry in files:
            with self.subTest(path=entry['path']):
                self.assertEqual(hashlib.sha256((ROOT / 'archive/0.1.0' / entry['path']).read_bytes()).hexdigest(), entry['sha256'])

    def test_active_directories_list_only_current_families(self):
        for area in ('schemas', 'specs', 'examples'):
            directory = ROOT / area
            self.assertEqual({p.name for p in directory.iterdir() if p.is_dir()}, ACTIVE)
            for family in ACTIVE:
                editions = {'0.2.0', '0.3.0'} if family in ('ofr', 'osr') else {'0.2.0'}
                self.assertEqual({p.name for p in (directory / family).iterdir()}, editions)

    def test_active_discovery_is_separate_from_history(self):
        entries = read('registry/contracts.json')['contracts']
        self.assertEqual({entry['id'] for entry in entries}, ACTIVE)
        self.assertEqual(len(entries), 8)
        latest = read('registry/latest.json')
        self.assertEqual(set(latest), ACTIVE)
        for entry in entries:
            self.assertEqual(entry['versions'], ['0.2.0'])
            self.assertEqual(entry['status'], 'draft')
            self.assertEqual(latest[entry['id']], {'latest': '0.2.0', 'stable': None})
        history = read('archive/registry-at-108c0db/contracts.json')['contracts']
        self.assertEqual(len(history), 20)
        self.assertIn('occ', {entry['id'] for entry in history})
        release = read('registry/release.json')
        self.assertEqual(release['version'], (ROOT / 'VERSION').read_text().strip())
        self.assertEqual(release['status'], 'release-candidate')
        self.assertEqual(release['published_at'], '2026-12-02')
        self.assertEqual(set(release['foundations']), {'obc', 'opc', 'ofr', 'otc'})
        self.assertEqual(set(release['specialised']), ACTIVE - set(release['foundations']))

    def test_current_schemas_and_manifest_targets(self):
        for family in ACTIVE:
            with self.subTest(family=family):
                schema = read(f'schemas/{family}/0.2.0/schema.json')
                Draft202012Validator.check_schema(schema)
                self.assertEqual(schema['$id'], f'https://okham.org/schemas/{family}/0.2.0/schema.json')
                base = ROOT / f'schemas/{family}/0.2.0'
                manifest = read(f'schemas/{family}/0.2.0/manifest.json')
                self.assertEqual((manifest['contract'], manifest['version']), (family, '0.2.0'))
                for path in [manifest['schema'], manifest['spec'], *manifest['examples']]:
                    self.assertTrue((base / path).is_file(), path)

    def test_representative_current_artifacts(self):
        for family in ACTIVE:
            with self.subTest(family=family):
                validator(family).validate(read(f'examples/{family}/0.2.0/current.json'))

    def test_historical_ovr_disagreement_is_explicit(self):
        original = read('archive/0.1.0/examples/ovr/0.1.0/valid-report.json')
        self.assertFalse(validator('ovr', '0.1.0').is_valid(original))
        validator('ovr').validate(original)
        object_refs = copy.deepcopy(original)
        object_refs['run']['rulesets'] = [{'rulesetId': 'okham.core.mvp', 'version': '0.1.0'}]
        validator('ovr', '0.1.0').validate(object_refs)
        self.assertFalse(validator('ovr').is_valid(object_refs))

    def test_ovr_rejects_invalid_structure(self):
        original = read('examples/ovr/0.2.0/current.json')
        invalid = []
        value = copy.deepcopy(original); del value['run']; invalid.append(value)
        value = copy.deepcopy(original); value['run']['rulesets'] = []; invalid.append(value)
        value = copy.deepcopy(original); value['summary']['errors'] = -1; invalid.append(value)
        value = copy.deepcopy(original); value['run']['timestamp'] = 'yesterday'; invalid.append(value)
        value = copy.deepcopy(original); value['extra'] = True; invalid.append(value)
        for index, value in enumerate(invalid):
            with self.subTest(case=index):
                self.assertFalse(validator('ovr').is_valid(value))

    def test_ovr_count_equality_is_a_semantic_check(self):
        value = read('examples/ovr/0.2.0/current.json')
        value['summary']['errors'] = 1
        # Deliberately demonstrates the schema boundary. The existing Memory
        # report-store test separately proves rejection by its semantic layer.
        self.assertTrue(validator('ovr').is_valid(value))
        self.assertEqual(value['issues'], [])

    def test_ofr_requires_the_envelope_its_consumers_read(self):
        self.assertFalse(validator('ofr').is_valid({}))
        self.assertFalse(validator('ofr').is_valid({'unrelated': True}))
        value = read('examples/ofr/0.2.0/current.json')
        validator('ofr').validate(value)
        del value['ofr']['operations']
        self.assertFalse(validator('ofr').is_valid(value))

    def test_osr_execution_profile_is_required(self):
        value = read('examples/osr/0.2.0/current.json')
        self.assertTrue(value['snippets'])
        del value['snippets'][0]['execution']
        self.assertFalse(validator('osr').is_valid(value))

    def test_schema_provenance_hashes(self):
        sources = read('release/source-selection.json')['definitions']
        self.assertEqual({entry['contract'] for entry in sources}, ACTIVE)
        for entry in sources:
            path = ROOT / f"schemas/{entry['contract']}/0.2.0/schema.json"
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), entry['candidate_schema_sha256'])

    def test_current_document_links_resolve(self):
        docs = [ROOT / 'README.md', *ROOT.glob('release/*.md'), *ROOT.glob('*/README.md'),
                *ROOT.glob('specs/*/0.2.0/spec*.md')]
        for path in docs:
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                url = urlsplit(link)
                if url.scheme or not url.path:
                    continue
                with self.subTest(document=str(path.relative_to(ROOT)), link=link):
                    self.assertTrue((path.parent / unquote(url.path)).exists())

    def test_field_tables_match_the_schema_for_each_object(self):
        for family in sorted(ACTIVE):
            schema = read(f'schemas/{family}/0.2.0/schema.json')
            directory = ROOT / f'specs/{family}/0.2.0'
            self.assertEqual(list(directory.glob('spec*.md')), [directory / 'spec.md'])
            document = (directory / 'spec.md').read_text()
            tables = {}
            for section in re.split(r'(?m)^#{2,3} ', document)[1:]:
                title, _, body = section.partition('\n')
                if title != 'Document' and not title.startswith('`'):
                    continue
                rows = re.findall(r'^\| `([^`]+)` \| ([^|]+?) \| (Yes|No) \| (.+?) \|$', body, re.M)
                fields = {name: (kind, presence) for name, kind, presence, meaning in rows if meaning.strip()}
                self.assertEqual(len(fields), len(rows))
                for path in re.findall(r'`([^`]+)`', title) or ['']:
                    self.assertNotIn(path, tables)
                    tables[path] = fields
            self.assertEqual(tables, self.schema_field_tables(schema), family)

    @staticmethod
    def schema_field_tables(schema):
        tables = {}

        def resolve(node):
            return schema['$defs'][node['$ref'].split('/')[-1]] if '$ref' in node else node

        def kind(node):
            node = resolve(node)
            if node.get('type') == 'array':
                item = kind(node.get('items', {}))
                return 'array of ' + {'any JSON value': 'values', 'object': 'objects', 'string': 'strings'}[item]
            if 'type' in node:
                return node['type']
            if 'oneOf' in node:
                return ' or '.join(kind(branch) for branch in node['oneOf'])
            return 'string' if 'enum' in node else 'any JSON value'

        def visit(node, path):
            node = resolve(node)
            if 'properties' in node:
                tables[path] = {
                    name: (kind(child), 'Yes' if name in node.get('required', []) else 'No')
                    for name, child in node['properties'].items()
                }
                for name, child in node['properties'].items():
                    visit(child, f'{path}.{name}' if path else name)
            if 'items' in node:
                visit(node['items'], path + '[]')
            for branch in node.get('oneOf', []):
                visit(branch, path)

        visit(schema, '')
        return tables

    def test_documented_ofr_signature_matches_the_published_example(self):
        operation = read('examples/ofr/0.2.0/current.json')['ofr']['operations'][0]
        document = (ROOT / 'specs/ofr/0.2.0' / 'spec.md').read_text()
        blocks = re.findall(r'```json\n(.*?)\n```', document, re.S)
        self.assertEqual(len(blocks), 1)
        registry = json.loads(blocks[0])
        validator('ofr').validate(registry)
        [signature] = registry['ofr']['operations']
        for key in ('id', 'name', 'intent', 'inputs', 'outputs', 'sideEffects'):
            self.assertEqual(signature[key], operation[key])


if __name__ == '__main__':
    unittest.main()
