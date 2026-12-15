kitob = {
    "title": "Alkimyogar",
    "author": "Paulo Coelho",
    "price": 50000,
    "pages": 200
}

print(kitob["title"])
print(kitob["author"])

kitob["price"] = 60000
kitob["pages"] = 250
del kitob["author"]

print(kitob)
