import unittest
from evaluate import evaluate

class EvaluationTests(unittest.TestCase):
    def test_correct(self):
        self.assertTrue(evaluate({'response':'{"x":1}', 'expected':{'x':1}}))
    def test_invalid(self):
        self.assertFalse(evaluate({'response':'invalid', 'expected':{'x':1}}))
    def test_wrong(self):
        self.assertFalse(evaluate({'response':'{"x":2}', 'expected':{'x':1}}))
