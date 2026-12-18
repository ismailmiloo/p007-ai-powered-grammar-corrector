import importlib.util,unittest
if importlib.util.find_spec('grammar'):
    import grammar
else: grammar=None

class GrammarTests(unittest.TestCase):
    def test_agreement_edits_preserve_names_numbers_and_meaning(self):
        self.assertIsNotNone(grammar,'P007 implementation missing')
        cases=[('She are 32 years old.','She is 32 years old.'),('They is in Lahore.','They are in Lahore.'),('I is not late.','I am not late.'),('He have 2 tickets.','He has 2 tickets.'),('We has 4 books.','We have 4 books.')]
        for source,expected in cases:
            with self.subTest(source=source):
                result=grammar.correct(source)
                self.assertEqual(expected,result['text'])
                for edit in result['edits']:
                    self.assertEqual(source[edit['start']:edit['end']],edit['before'])
        self.assertEqual('Mira is 31. They are ready.',grammar.correct('Mira is 31. They are ready.')['text'])

    def test_unseen_negation_offsets_and_unsupported_constructions(self):
        source='You has 19 maps. She are not in Multan. They has 3 blue bags.'
        result=grammar.correct(source)
        self.assertEqual('You have 19 maps. She is not in Multan. They have 3 blue bags.',result['text'])
        self.assertEqual(result['text'],grammar.correct(result['text'])['text'])
        for text in ['Mira and Ali are ready.', 'He might have 2 maps.', 'Yesterday she was 40.', 'The label says "They is".', 'I have 7 cups.']:
            self.assertEqual({'text':text,'edits':[]}, {k:grammar.correct(text)[k] for k in ['text','edits']})
        with self.assertRaises(ValueError):grammar.correct(None)

if __name__=='__main__': unittest.main()
