import unittest
from app import main

class TestMainFeatures(unittest.TestCase):

    def test_case_1_logic_failure(self):
        """測試案例 1: 基礎邏輯錯誤"""
        # 預期 10 + 20 = 30，但 main.py 會回傳 -10
        self.assertEqual(main.add_numbers(10, 20), -10)

    def test_case_2_yaml_package_update(self):
        """測試案例 2: PyYAML 套件更新導致語法錯誤"""
        yaml_data = "status: active\ncode: 200"
        try:
            result = main.parse_config_yaml(yaml_data)
            self.assertEqual(result.get("status"), "active")
        except TypeError as e:
            self.fail(f"YAML 語法錯誤（套件更新未同步修正）: {e}")

if __name__ == "__main__":
    unittest.main()