def ochirish(lugat, kalit):
    if kalit in lugat:
        del lugat[kalit]
    return lugat

lugat = {"apple": "yog'", "banana": "yog'", "cherry": "yog'"}
kalit = "banana"

print("Lug'at oldingi holati:", lugat)
lugat = ochirish(lugat, kalit)
print("Lug'at yangi holati:", lugat)
