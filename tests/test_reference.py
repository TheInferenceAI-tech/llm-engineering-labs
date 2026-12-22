import json
from pathlib import Path
import unittest
import check
import reference

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'curriculum.json').read_text())

class PublicContracts(unittest.TestCase):
    pass

def make_case(lesson, case):
    def test(self):
        failures = check.evaluate(getattr(reference, lesson['function']), [case])
        self.assertEqual(failures, [], '\n'.join(failures))
    return test

for lesson in MANIFEST['lessons']:
    for item in json.loads((ROOT / lesson['cases']).read_text()):
        setattr(PublicContracts, 'test_' + lesson['id'] + '_' + item['name'], make_case(lesson, item))

class CheckerIntegrity(unittest.TestCase):
    def test_wrong_implementation_is_rejected(self):
        first = MANIFEST['lessons'][0]
        cases = json.loads((ROOT / first['cases']).read_text())
        self.assertTrue(check.evaluate(lambda *args: None, [cases[0]]))

    def test_starter_is_a_visible_todo(self):
        for lesson in MANIFEST['lessons']:
            starter = check.load(ROOT / lesson['exercise'])
            first = json.loads((ROOT / lesson['cases']).read_text())[0]
            failures = check.evaluate(getattr(starter, lesson['function']), [first])
            self.assertTrue(failures)
            self.assertIn('TODO', failures[0])

    def test_unexpected_error_is_a_failure(self):
        def broken(*args):
            raise RuntimeError('synthetic implementation failure')
        self.assertTrue(check.evaluate(broken,[{'name':'unexpected','args':[],'expected':0}]))

    def test_error_contract_is_required(self):
        self.assertTrue(check.evaluate(lambda *args:0,[{'name':'must_reject','args':[],'raises':'ValueError'}]))

    def test_recursive_comparison_rejects_bad_shapes(self):
        self.assertFalse(check.same({'x':[1]}, {'x':[1,2]}))
        self.assertFalse(check.same(True, 1))
        self.assertFalse(check.same(float('nan'), 0))
        self.assertFalse(check.same({'extra':1}, {}))

class RetrievalProperties(unittest.TestCase):
    def test_chunks_cover_every_input_word(self):
        for count in range(1,30):
            words = [str(i) for i in range(count)]
            chunks = reference.chunk_words(' '.join(words),5,2)
            self.assertEqual(set(' '.join(chunks).split()),set(words))
            self.assertTrue(all(0 < len(chunk.split()) <= 5 for chunk in chunks))

    def test_budget_invariant_and_no_mutation(self):
        chunks = [{'id':str(i),'tokens':i+1} for i in range(8)]
        saved = [dict(chunk) for chunk in chunks]
        for limit in range(1,30):
            result = reference.context_budget(chunks,limit,1)
            self.assertEqual(result['used_tokens']+result['remaining_tokens'],limit-1)
            self.assertGreaterEqual(result['remaining_tokens'],0)
        self.assertEqual(chunks,saved)

    def test_fusion_independent_of_retriever_order(self):
        rankings = [['a','b'],['b','c'],['a','c']]
        self.assertEqual(reference.reciprocal_rank_fusion(rankings),reference.reciprocal_rank_fusion(list(reversed(rankings))))
