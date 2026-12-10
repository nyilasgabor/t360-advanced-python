from datetime import datetime, timedelta

actual_time = datetime.now()
print(actual_time + timedelta(days=1, hours=2, minutes=30))
