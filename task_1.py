time_str = "1h 45m,360s,25m,30m 120s,2h 60s"
# Разбиваем строку по запятой для получения значения
time = time_str.split(",")


def hm_to_minutes(time_):
    # Разбиваем строку по пробелу
    parts = time_.split()
    total_minutes = 0

    for part in parts:
        if "h" in part:
            hours = int(part.replace("h", ""))
            total_minutes += hours * 60
        elif "m" in part:
            minutes = int(part.replace("m", ""))
            total_minutes += minutes
        elif "s" in part:
            secound = int(part.replace("s", ""))
            total_minutes += secound // 60

    return total_minutes


count = 0
for i in range(len(time)):
    count += hm_to_minutes(time[i])
print(count)
