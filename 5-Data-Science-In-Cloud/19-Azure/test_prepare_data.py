"""Focused tests; keep any written fixtures in a caller-supplied session folder."""

import json
import os
from pathlib import Path
import unittest

import pandas as pd

from prepare_data import FEATURES, TARGET, evaluate_predictions, make_request, prepare_data


class PrepareDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if "CURRICULUM_TEST_OUTPUT" not in os.environ:
            raise unittest.SkipTest("Set CURRICULUM_TEST_OUTPUT to a session artifact folder.")
        cls.work = Path(os.environ["CURRICULUM_TEST_OUTPUT"])
        cls.work.mkdir(parents=True, exist_ok=True)

    def setUp(self):
        self.data = pd.DataFrame(
            [{**dict.fromkeys(FEATURES, 1), TARGET: i % 2, "time": i + 1}
             for i in range(50)]
        )
        self.data["age"] = range(40, 90)
        self.csv = self.work / "fixture.csv"
        self.data.to_csv(self.csv, index=False)

    def test_split_excludes_future_information_and_keeps_test_rows_separate(self):
        train, test = prepare_data(self.csv, self.work / "prepared")
        repeated_train, repeated_test = prepare_data(self.csv, self.work / "repeated")
        self.assertNotIn("time", train.columns)
        self.assertEqual(list(train.columns), FEATURES + [TARGET])
        self.assertEqual((len(train), len(test)), (40, 10))
        self.assertFalse(set(train.age) & set(test.age))
        pd.testing.assert_frame_equal(train, repeated_train)
        pd.testing.assert_frame_equal(test, repeated_test)
        request = make_request(test)
        self.assertEqual(request["input_data"]["columns"], FEATURES)
        self.assertNotIn(TARGET, request["input_data"]["columns"])
        self.assertEqual(len(request["input_data"]["data"]), len(test))
        saved = json.loads((self.work / "prepared" / "sample-request.json").read_text())
        self.assertEqual(saved, request)

    def test_invalid_missing_or_nonbinary_measurements_are_rejected(self):
        for column, value in [("age", float("nan")), ("diabetes", 2), (TARGET, 3)]:
            with self.subTest(column=column):
                invalid = self.data.copy()
                invalid.loc[0, column] = value
                invalid.to_csv(self.csv, index=False)
                with self.assertRaises(ValueError):
                    prepare_data(self.csv, self.work / "invalid")

    def test_scoring_rejects_misaligned_or_nonclass_predictions(self):
        with self.assertRaises(ValueError):
            evaluate_predictions([0, 1], [1])
        with self.assertRaises(ValueError):
            evaluate_predictions([0, 1], [0.2, 0.8])
        with self.assertRaises(ValueError):
            evaluate_predictions([0, 2], [0, 1])
        self.assertEqual(
            evaluate_predictions([0, 1, 0, 1], [0, 1, 1, 0])["confusion_matrix"],
            [[1, 1], [1, 1]],
        )


if __name__ == "__main__":
    unittest.main()
