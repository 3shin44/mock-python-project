# import unittest
# from app import utils, main

# class TestUtilsFeatures(unittest.TestCase):

#     def test_timestamp_conversion_function(self):
#         """自主驗證：測試 utils 裡的 timestamp 轉換功能本身是否正常"""
#         # 1774838400 是 2026/03/17 的 Unix Timestamp
#         test_timestamp = 1774838400 
#         result = utils.convert_timestamp_to_date(test_timestamp)
#         self.assertEqual(result, "2026/03/17")

#     def test_case_3_function_rename_error(self):
#         """測試案例 3: 共用函式更名，導致引用功能錯誤"""
#         test_timestamp = 1774838400
#         try:
#             # 呼叫業務邏輯，裡面使用了錯誤的舊函式名
#             result = main.get_user_registration_date(test_timestamp)
#             self.assertEqual(result, "2026/03/17")
#         except AttributeError as e:
#             self.fail(f"共用函式引用錯誤（因更名未同步修正）: {e}")

# if __name__ == "__main__":
#     unittest.main()