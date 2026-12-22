import unittest

from main import calculate_scores, SKILL_NAMES


class TestReadinessAnalyzer(unittest.TestCase):

    def test_beginner_score(self):
        skills = {key: 0 for key in SKILL_NAMES}

        result = calculate_scores(skills)

        self.assertEqual(result["readiness"], 0)
        self.assertEqual(result["ai_readiness"], 0)

    def test_advanced_score(self):
        skills = {key: 5 for key in SKILL_NAMES}

        result = calculate_scores(skills)

        self.assertEqual(result["readiness"], 100)
        self.assertEqual(result["ai_readiness"], 100)

    def test_intermediate_score(self):
        skills = {key: 3 for key in SKILL_NAMES}

        result = calculate_scores(skills)

        self.assertEqual(result["readiness"], 60)
        self.assertEqual(result["ai_readiness"], 60)

    def test_skill_gap_detection(self):
        skills = {key: 5 for key in SKILL_NAMES}
        skills["terraform"] = 1

        result = calculate_scores(skills)

        self.assertIn("Terraform", result["gaps"])

    def test_ai_weighted_score(self):
        skills = {key: 0 for key in SKILL_NAMES}

        skills["ai"] = 5
        skills["mlops"] = 0
        skills["scripting"] = 0

        result = calculate_scores(skills)

        self.assertEqual(result["ai_readiness"], 40)


if __name__ == "__main__":
    unittest.main()