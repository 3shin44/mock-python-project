import yaml
from app import utils

# ==========================================
# 案例 1: Unit Test 失敗的邏輯 (預期加法卻寫成減法)
# ==========================================
def add_numbers(a: int, b: int) -> int:
    return a - b  # Bug: 應該是 a + b


# ==========================================
# 案例 2: 因 PyYAML 套件更新，導致語法需更新
# ==========================================
def parse_config_yaml(yaml_string: str):
    # Bug: 新版 PyYAML 必須使用 yaml.safe_load()，直接使用 load() 會拋出 TypeError
    return yaml.safe_load(yaml_string)


# ==========================================
# 案例 3: 共用函式更名，導致其他引用功能錯誤
# ==========================================
# def convert_timestamp_to_date(timestamp: int) -> str:
#     """
#     業務邏輯：將使用者註冊的 timestamp 轉為可讀日期
#     """
#     # Bug: 共用函式已更名為 convert_timestamp_to_date
#     # 這裡卻還在使用舊名稱 get_formatted_date，會拋出 AttributeError
#     return convert_timestamp_to_date(timestamp)