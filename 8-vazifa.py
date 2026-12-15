book = {
    "title": "Alkimyogar",
    "author": "Paulo Coelho",
    "price": 50000,
    "pages": 200
}

print(book["title"])
print(book["author"])

book["price"] = 60000
book["pages"] = 250
del book["author"]

print(book)
