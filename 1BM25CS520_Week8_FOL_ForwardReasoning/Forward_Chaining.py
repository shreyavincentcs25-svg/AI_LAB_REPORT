
facts = [
    ("American", "Robert"),
    ("Enemy", "A", "America"),
    ("Owns", "A", "T1"),
    ("Missile", "T1")
]

query = ("Criminal", "Robert")

print("INITIAL FACTS:")
for f in facts:
    print(f)

step = 1

while True:
    new_facts = []

    print("\nITERATION", step)
    for a in facts:
        for w in facts:
            for s in facts:
                for h in facts:

                    if (a[0] == "American" and
                        w[0] == "Weapon" and
                        s[0] == "Sells" and
                        h[0] == "Hostile"):

                        if a[1] == s[1] and w[1] == s[2] and s[3] == h[1]:

                            result = ("Criminal", a[1])

                            if result not in facts and result not in new_facts:
                                print("\nRule 1 Applied:")
                                print("Facts used:", a, w, s, h)
                                print("Inferred:", result)
                                new_facts.append(result)
    for m in facts:
        for o in facts:

            if m[0] == "Missile" and o[0] == "Owns":
                if m[1] == o[2]:

                    result = ("Sells", "Robert", m[1], o[1])

                    if result not in facts and result not in new_facts:
                        print("\nRule 2 Applied:")
                        print("Facts used:", m, o)
                        print("Inferred:", result)
                        new_facts.append(result)
    for m in facts:

        if m[0] == "Missile":
            result = ("Weapon", m[1])

            if result not in facts and result not in new_facts:
                print("\nRule 3 Applied:")
                print("Fact used:", m)
                print("Inferred:", result)
                new_facts.append(result)

    for e in facts:

        if e[0] == "Enemy":
            result = ("Hostile", e[1])

            if result not in facts and result not in new_facts:
                print("\nRule 4 Applied:")
                print("Fact used:", e)
                print("Inferred:", result)
                new_facts.append(result)

    if not new_facts:
        break

    facts.extend(new_facts)

    if query in facts:
        print("\nQUERY PROVED:", query)
        break

    step += 1

if query in facts:
    print("\nRESULT: Robert is a Criminal.")
else:
    print("\nRESULT: Query cannot be proved.")
print("Shreya Vincent 1BM25CS520")