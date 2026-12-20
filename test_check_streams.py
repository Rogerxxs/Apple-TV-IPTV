import unittest
from check_streams import entries_from, evolve

class StreamPolicyTests(unittest.TestCase):
    def test_three_failures(self):
        r = {"url":"https://example.org/a", "passed":True}
        s = evolve([r], {})
        self.assertTrue(s[r["url"]]["admitted"])
        r["passed"] = False
        for count in (1, 2, 3):
            s = evolve([r], s)
            self.assertEqual(s[r["url"]]["failures"], count)
            self.assertEqual(s[r["url"]]["admitted"], count < 3)
        r["passed"] = True
        s = evolve([r], s)
        self.assertTrue(s[r["url"]]["admitted"])
        self.assertEqual(s[r["url"]]["failures"], 0)

    def test_new_failure_and_deleted_candidate(self):
        r = {"url":"https://example.org/a", "passed":False}
        s = evolve([r], {"https://example.org/deleted":{"admitted":True,"failures":0}})
        self.assertFalse(s[r["url"]]["admitted"])
        self.assertNotIn("https://example.org/deleted", s)

    def test_outage_guard(self):
        r = {"url":"https://example.org/a","passed":False}
        s = evolve([r], {r["url"]:{"admitted":True,"failures":2}}, freeze=True)
        self.assertTrue(s[r["url"]]["admitted"])
        self.assertEqual(s[r["url"]]["failures"], 2)

    def test_language_and_local_filter(self):
        text = '#EXTM3U\n#EXTINF:-1 group-title="03 地方频道" tvg-language="zh",Local\nhttps://example.org/local\n#EXTINF:-1 tvg-language="en",English\nhttps://example.org/en\n#EXTINF:-1 tvg-language="fr",French\nhttps://example.org/fr\n'
        self.assertEqual(len(entries_from(text)), 1)

if __name__ == "__main__":
    unittest.main()
