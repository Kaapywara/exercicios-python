import calendar
from datetime import datetime

hoje = datetime.today()

print(calendar.month(hoje.year, hoje.month))