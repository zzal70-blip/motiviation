import random

weather_types = ["Sunny", "Rainy", "Snowy"]
records = []

for day in range(1, 41):
    weather = random.choice(weather_types)

    match weather:
        case "Sunny":
            temperature = random.randint(18, 38)
        case "Rainy":
            temperature = random.randint(8, 24)
        case "Snowy":
            temperature = random.randint(-10, 5)

    match temperature:
        case value if value <= 5:
            clothes = "Wear a warm coat, hat and gloves."
        case value if value <= 15:
            clothes = "Wear a jacket."
        case value if value <= 25:
            clothes = "Wear comfortable clothes."
        case _:
            clothes = "Wear light clothes and drink water."

    record = {
        "day": day,
        "weather": weather,
        "temperature": temperature,
        "clothes": clothes
    }
    records.append(record)

for record in records:
    print(
        f"Day {record['day']}: {record['weather']}, "
        f"{record['temperature']} C"
    )
    print(record["clothes"])

print("\nNumber of recorded days:", len(records))
