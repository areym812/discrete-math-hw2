from pathlib import Path
from relations import reflexive, symmetric, step, transitive, counts

print("A. Шесть рукопожатий")
print(Path(__file__).with_name("graph.txt").read_text())

print("B. Замыкания")
r = {(0, 1), (1, 2), (2, 3)}
print("Исходное отношение", sorted(r))
print("Рефлексивное", sorted(reflexive(r, 4)))
print("Симметричное", sorted(symmetric(r)))
print("Первый шаг", sorted(step(r)))
print("Транзитивное", sorted(transitive(r)))

print("\nC. Перепись связей")
for n in [2, 3, 4]:
    print("n =", n)
    for name, value in counts(n).items():
        print(name, value)
