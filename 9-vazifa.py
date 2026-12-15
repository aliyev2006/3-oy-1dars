avtomobil = {
    "brand": "BMW",
    "model": "X5",
    "year": 2020,
    "color": "White",
    "price": 50000
}

print(avtomobil["model"])

avtomobil["year"] = 2024
avtomobil["color"] = "Black"
avtomobil["price"] = 65000
del avtomobil["year"]

print(avtomobil)
