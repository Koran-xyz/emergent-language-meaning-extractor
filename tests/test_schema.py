import unittest
from log_core_extractor.schemas import LogCoreExtraction

class SchemaTests(unittest.TestCase):
    def test_unknown(self):
        result = LogCoreExtraction(core_meaning=None, temporary_labels=["guess"], confidence="high")
        self.assertEqual(result.temporary_labels, [])
        self.assertEqual(result.confidence, "low")

    def test_supported(self):
        result = LogCoreExtraction(core_meaning="目的を保持する", temporary_labels=["目的保持"], confidence="mid")
        self.assertEqual(result.temporary_labels, ["目的保持"])

if __name__ == "__main__":
    unittest.main()
