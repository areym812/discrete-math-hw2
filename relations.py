from math import comb


def reflexive(r, n):
    return r | {(i, i) for i in range(n)}


def symmetric(r):
    return r | {(y, x) for x, y in r}


def step(r):
    return r | {(x, z) for x, y in r for a, z in r if y == a}


def transitive(r):
    while True:
        new = step(r)
        if new == r:
            return r
        r = new


def bell(n):
    numbers = [1]
    for i in range(n):
        numbers.append(sum(comb(i, k) * numbers[k] for k in range(i + 1)))
    return numbers[n]


def counts(n):
    pairs = n * (n - 1) // 2
    return {
        "Все": 2 ** (n * n),
        "Рефлексивные": 2 ** (n * n - n),
        "Симметричные": 2 ** (pairs + n),
        "Антисимметричные": 2 ** n * 3 ** pairs,
        "Связные": 2 ** n * 3 ** pairs,
        "Симметричные и антисимметричные": 2 ** n,
        "Эквивалентности": bell(n),
        "Симметричные и транзитивные": bell(n + 1)
    }
