def multiply(first, second, *args):
    print(args)
    print(type(args))

    res = first * second
    for arg in args:
        # res = res * arg
        res *= arg

    return res


print(multiply(3, 4))
print(multiply(3, 4, 7, 7, 8))
print(multiply(3, 4, 7, 7, 8, 19, 3))
print(multiply(3, 4, *range(1, 100)))

print(range(1, 100))
print(*range(1, 100))

# kwargs

def setup_profile(name, *args, **details):
    print(f"User: {name}")
    print(args, type(args), id(args))
    print(f"Extra info: {details}") # Это будет словарь
    print(type(details))

setup_profile("Alexander", 7, 8, 8 ,city="Kyiv", job="Developer", level="Junior+")