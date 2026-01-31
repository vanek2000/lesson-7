def stepin():
    i = 0
    while True:
        yield 3 ** i
        i += 1


gen = stepin()

for _ in range(5):
    print(next(gen))
