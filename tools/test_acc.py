"""Vérifie que le contrôle rejette les altérations : python tools/test_acc.py"""
import copy
import unittest

import acc


class CheckTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = acc.load_all()

    def errors_after(self, change):
        data = copy.deepcopy(self.data)
        change(data["cards"][0][1])
        return " ".join(acc.check(data))

    def test_base_is_valid(self):
        self.assertEqual(acc.check(self.data), [])

    def test_unknown_study_is_rejected(self):
        errors = self.errors_after(lambda c: c["facts"][0]["evidence"].update(study_id="STU-XX-99"))
        self.assertIn("étude inconnue", errors)

    def test_altered_quote_is_rejected(self):
        study = self.data["cards"][0][1]["facts"][0]["evidence"]["study_id"]
        path = next(s["file"] for s in self.data["studies"] if s["id"] == study)
        if not (acc.ROOT / path).is_file():
            self.skipTest("étude non publiée")
        errors = self.errors_after(lambda c: c["facts"][0]["evidence"].update(quote="Une phrase absente de l'étude."))
        self.assertIn("extrait introuvable", errors)

    def test_invented_number_is_rejected(self):
        errors = self.errors_after(lambda c: c["facts"][0].update(statement="Le taux est de 98,76 %."))
        self.assertIn("nombres absents", errors)

    def test_unknown_source_is_rejected(self):
        errors = self.errors_after(lambda c: c["facts"][0].update(source_ids=["SRC-XX-999"]))
        self.assertIn("source inconnue", errors)

    def test_unexplained_correction_is_rejected(self):
        def change(card):
            card["facts"][0].pop("check_note", None)
            card["facts"][0].update(source_check="source_differs")
        self.assertIn("écart avec la source sans explication", self.errors_after(change))

    def test_high_confidence_needs_confirmation(self):
        self.assertIn("'high' exige", self.errors_after(lambda c: c.update(confidence="high")))


if __name__ == "__main__":
    unittest.main()
