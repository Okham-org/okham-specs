"""Check the draft using the native examples and an offline JSON-LD 1.1 processor."""
import json
from pathlib import Path
import unittest

from jsonschema import Draft202012Validator
from pyld import jsonld

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / 'profiles/jsonld/0.1.0'
MANIFEST = json.loads((PROFILE / 'manifest.json').read_text())
BASE = MANIFEST['id']
TERMS = BASE + MANIFEST['vocabulary'] + '#'
CATALOG = 'https://catalog.example/definitions/'


def read(path):
    return json.loads(path.read_text())


def example(family):
    return read(ROOT / 'examples' / family / MANIFEST['families'][family]['nativeEdition'] / 'current.json')


def loader(url, options):
    resources = {BASE + 'contexts/' + p.name: p for p in (PROFILE / 'contexts').glob('*.jsonld')}
    return {'contextUrl': None, 'documentUrl': url, 'document': read(resources[url])}


def expand(family, document):
    context = BASE + MANIFEST['families'][family]['context']
    return jsonld.expand({'@context': context, **document},
                         options={'documentLoader': loader, 'base': CATALOG})[0]


class FoundationProfile(unittest.TestCase):
    def test_draft_index_and_bundled_example(self):
        drafts = read(ROOT / 'registry/drafts.json')
        self.assertEqual(set(drafts['families']), {'ofr', 'osr'})
        self.assertEqual(set(MANIFEST['families']), {'obc', 'opc', 'ofr', 'otc', 'osr'})
        for family, entry in drafts['families'].items():
            path = ROOT / 'registry' / entry['manifest']
            manifest = read(path)
            self.assertEqual((manifest['contract'], manifest['version']), (family, '0.3.0'))
            for target in [manifest['schema'], manifest['spec'], manifest['jsonldContext'], *manifest['examples']]:
                self.assertTrue((path.parent / target).is_file(), target)
        sample = read(PROFILE / 'examples/classify.jsonld')
        Draft202012Validator(read(PROFILE / MANIFEST['families']['ofr']['schema'])).validate(sample)
        self.assertEqual(expand('ofr', sample), expand('ofr', example('ofr')))

    def test_native_constraints_preserved_and_context_optional(self):
        for family, entry in MANIFEST['families'].items():
            with self.subTest(family=family):
                schema = read(PROFILE / entry['schema'])
                native = read(PROFILE / entry['nativeSchema'])
                Draft202012Validator.check_schema(schema)
                validate = Draft202012Validator(schema)
                doc = example(family)
                uri = BASE + entry['context']
                validate.validate(doc)
                validate.validate({'@context': uri, **doc})
                wrong_family = 'opc' if family == 'obc' else 'obc'
                for value in (None, {}, [uri], BASE + f'contexts/{wrong_family}.jsonld'):
                    self.assertFalse(validate.is_valid({'@context': value, **doc}))
                self.assertFalse(validate.is_valid({'@context': uri}))
                extra = {**doc, 'unrecognised': True}
                self.assertEqual(validate.is_valid({'@context': uri, **extra}),
                                 Draft202012Validator(native).is_valid(extra))
                if family in ('ofr', 'osr'):
                    self.assertEqual(schema, native)
                else:
                    del schema['properties']['@context']
                    self.assertEqual(schema.pop('$id'), BASE + entry['schema'])
                    self.assertEqual(schema, {k: v for k, v in native.items() if k != '$id'})

    def test_legacy_collections_split_without_changing_members(self):
        for family in ('ofr', 'osr'):
            with self.subTest(family=family):
                legacy = read(ROOT / 'examples' / family / '0.2.0/current.json')
                legacy_schema = read(ROOT / 'schemas' / family / '0.2.0/schema.json')
                Draft202012Validator(legacy_schema).validate(legacy)
                members = legacy['ofr']['operations'] if family == 'ofr' else legacy['snippets']
                schema = read(PROFILE / MANIFEST['families'][family]['schema'])
                validator = Draft202012Validator(schema)
                self.assertGreater(len(members), 1)
                self.assertEqual(len({m['id'] for m in members}), len(members))
                self.assertEqual(members[0], example(family))
                for member in members:
                    validator.validate(member)
                for collection in (legacy, members, {'operations': members}, {'snippets': members}):
                    self.assertFalse(validator.is_valid(collection))
                key = 'operations' if family == 'ofr' else 'snippets'
                self.assertFalse(validator.is_valid({**members[0], key: members}))
                if family == 'ofr':
                    self.assertFalse(validator.is_valid({**members[0], 'ofr': legacy['ofr']}))

    def test_snippets_can_share_an_operation_and_keep_independent_identities(self):
        src = example('osr')
        operation = example('ofr')
        schema = Draft202012Validator(read(PROFILE / MANIFEST['families']['osr']['schema']))
        for suffix in ('first', 'second'):
            snippet = dict(src, id='example.code.snippet.' + suffix, operation=operation['id'])
            schema.validate(snippet)
            graph = expand('osr', snippet)
            self.assertEqual(graph['@id'], CATALOG + snippet['id'])
            self.assertEqual(graph[TERMS + 'implementsOperation'], [{'@id': expand('ofr', operation)['@id']}])
        self.assertFalse(schema.is_valid({**src, 'operation': 'invalid'}))

    def test_cross_document_edges_match_real_definition_identities(self):
        flow = expand('obc', example('obc'))
        policy = expand('opc', example('opc'))
        self.assertEqual(flow[TERMS + 'usesPolicy'], [{'@id': policy['@id']}])
        self.assertEqual(policy[TERMS + 'condition'][0][TERMS + 'expression'],
                         [{'@value': 'context.memoryWriteAllowed'}])
        steps = flow[TERMS + 'steps'][0]['@list']
        self.assertEqual([step[TERMS + 'stepId'][0]['@value'] for step in steps],
                         [step['id'] for step in example('obc')['steps']])
        self.assertEqual(steps[-1][TERMS + 'usesPolicy'],
                         [{'@id': CATALOG + 'okham.memory.policy.save.approved'}])
        invoked = steps[0][TERMS + 'action'][0][TERMS + 'invokesOperation'][0]['@id']
        classify = expand('ofr', example('ofr'))
        self.assertEqual(classify['@id'], invoked)
        request = expand('otc', example('otc'))
        self.assertEqual(classify[TERMS + 'input'][0][TERMS + 'valueType'], [{'@id': request['@id']}])
        payload, = [field for field in request[TERMS + 'field']
                    if field['http://www.w3.org/2000/01/rdf-schema#label'][0]['@value'] == 'payload']
        self.assertEqual(payload[TERMS + 'fieldTypeName'], [{'@value': 'object'}])
        self.assertEqual(payload[TERMS + 'required'], [{'@value': True}])

    def test_two_domain_definitions_reuse_the_same_context(self):
        parent = example('otc')
        child = dict(parent, id='example.repair.type.order', extends=parent['id'],
                     mixins=['example.asset.type.tracked'])
        validate = Draft202012Validator(read(PROFILE / 'schemas/otc.json'))
        for doc in (parent, child):
            validate.validate({'@context': BASE + 'contexts/otc.jsonld', **doc})
        node = expand('otc', child)
        self.assertEqual(node[TERMS + 'extendsType'], [{'@id': expand('otc', parent)['@id']}])
        self.assertEqual(node[TERMS + 'usesMixin'], [{'@id': CATALOG + child['mixins'][0]}])

    def test_external_context_and_embedded_context_agree(self):
        for family, entry in MANIFEST['families'].items():
            with self.subTest(family=family):
                uri = CATALOG + family
                def external(url, options):
                    if url == uri:
                        return {'documentUrl': uri, 'contextUrl': BASE + entry['context'],
                                'document': example(family)}
                    return loader(url, options)
                graph = jsonld.expand(uri, options={'documentLoader': external})
                self.assertEqual(graph, [expand(family, example(family))])
        self.assertEqual(jsonld.expand(example('obc'), options={'base': CATALOG}), [])
