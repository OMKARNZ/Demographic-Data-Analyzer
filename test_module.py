import unittest
from demographic_data_analyzer import calculate_demographic_data

class UnitTests(unittest.TestCase):
    def test_output_keys(self):
        data = calculate_demographic_data(print_data=False)
        keys = ['race_count', 'average_age_men', 'percentage_bachelors',
                'higher_education_rich', 'lower_education_rich',
                'min_work_hours', 'rich_percentage',
                'highest_earning_country', 'highest_earning_country_percentage',
                'top_IN_occupation']
        for key in keys:
            self.assertIn(key, data)

if __name__ == "__main__":
    unittest.main()
