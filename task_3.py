world_champions = {
    2002: "Бразилия",
    2006: "Италия",
    2010: "Испания",
    2014: "Германия",
    2018: "Франция",
}

world_champions[2022] = "Аргентина"  # 1 пункт задания

for key, value in world_champions.items():  # 2 пункт задания
    print(key, "-", value)

country = "Италия"
champion = False
for i in world_champions.values():  # 3 пункт задания
    if country == i:
        champion = True
if champion == True:
    print("Италия cтановилась чемпионом мира по футболу в 21 веке!")
else:
    print("Италия не выигрывала чемпионат мира по футболу в 21 веке.")
