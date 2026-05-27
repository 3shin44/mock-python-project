# from datetime import datetime

# def convert_timestamp_to_date(timestamp: int) -> str:
#     """
#     共用函式：將 Unix Timestamp 轉換為 YYYY/MM/DD 格式 (固定使用 UTC 時區)
#     """
#     dt = datetime.fromtimestamp(timestamp, tz=timezone.utc)
#     return dt.strftime("%Y/%m/%d")