import unittest
import pandas as pd
import src.pipeline.commons.processing as p

class TransactionTest(unittest.TestCase):
    def test_check_tax_value_correct(self):

        df = pd.DataFrame({
            "amount_excl_tax": [100, 50, 30],
            "amount_inc_tax": [120, 60, 36]
        })
        
        result = p.check_tax_value(df)

        self.assertTrue(result.empty)

    def test_check_tax_value_incorrect(self):
        df = pd.DataFrame({
            "amount_excl_tax": [100, 50, 30],
            "amount_inc_tax": [120, 55, 36]  # 55 est incorrect
        })
        
        result = p.check_tax_value(df)
        self.assertEqual(len(result), 1)
        self.assertEqual(result.iloc[0]["amount_inc_tax"], 55)

if __name__ == '__main__':
    unittest.main()