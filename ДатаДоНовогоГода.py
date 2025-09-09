from datetime import datetime, date


today = date.today()
next_year = today.year + 1
new_year = date(next_year, 1, 1)
    
if today.month == 1 and today.day == 1:
    print("НГ Сегодня! Ура!") 
else:    
    days_left = (new_year - today).days
##    print("До НГ осталось",days_left,"дней")



