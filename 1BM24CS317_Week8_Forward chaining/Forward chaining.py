
facts = []

n = int(input("Enter number of facts: "))

for i in range(n):
    fact = input("Enter fact (Predicate,Value): ")
    facts.append(tuple(x.strip() for x in fact.split(",")))

def forward_chaining(facts):

    changed = True

    while changed:
        changed = False

        for f in facts[:]:

            # Enemy(x,America) -> Hostile(x)
            if f[0] == "Enemy" and f[2] == "America":
                new = ("Hostile", f[1])
                if new not in facts:
                    facts.append(new)
                    changed = True

            # Missile(x) -> Weapon(x)
            if f[0] == "Missile":
                new = ("Weapon", f[1])
                if new not in facts:
                    facts.append(new)
                    changed = True

        # Missile(x) AND Owns(A,x) -> Sells(Robert,x,A)
        for m in facts[:]:
            if m[0] == "Missile":
                x = m[1]
                for o in facts[:]:
                    if o[0] == "Owns" and o[2] == x:
                        new = ("Sells", "Robert", x, o[1])
                        if new not in facts:
                            facts.append(new)
                            changed = True

        # American(p) AND Weapon(q) AND Sells(p,q,r)
        # AND Hostile(r) -> Criminal(p)
        for a in facts[:]:
            if a[0] == "American":
                p = a[1]

                for w in facts[:]:
                    if w[0] == "Weapon":
                        q = w[1]

                        for s in facts[:]:
                            if s[0] == "Sells" and s[1] == p and s[2] == q:
                                r = s[3]

                                if ("Hostile", r) in facts:
                                    new = ("Criminal", p)

                                    if new not in facts:
                                        facts.append(new)
                                        changed = True

    return facts


result = forward_chaining(facts)

goal = tuple(x.strip() for x in
             input("Enter goal (Predicate,Value): ").split(","))

if goal in result:
    print("Goal Proved:", goal)
else:
    print("Goal Not Proved")


