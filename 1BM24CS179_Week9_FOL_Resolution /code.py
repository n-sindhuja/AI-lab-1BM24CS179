clauses = [
    {"~food(Peanuts)", "likes(John,Peanuts)"},       # C1
    {"~eats(Anil,Peanuts)", "killed(Anil)",
     "food(Peanuts)"},                              # C2
    {"eats(Anil,Peanuts)"},                         # C3
    {"alive(Anil)"},                                # C4
    {"~alive(Anil)", "~killed(Anil)"},              # C5
    {"~likes(John,Peanuts)"}                        # Negated goal
]

def complement(literal):
    if literal.startswith("~"):
        return literal[1:]
    return "~" + literal

print("Resolution Proof:\n")

# Apply resolution
while True:
    new_clauses = []

    for i in range(len(clauses)):
        for j in range(i + 1, len(clauses)):

            for literal in clauses[i]:
                opposite = complement(literal)

                if opposite in clauses[j]:

                    resolvent = (
                        clauses[i] - {literal}
                    ) | (
                        clauses[j] - {opposite}
                    )

                    # Ignore contradictory clauses
                    if any(complement(x) in resolvent
                           for x in resolvent):
                        continue

                    if resolvent not in clauses and \
                       resolvent not in new_clauses:

                        print(clauses[i], "+", clauses[j])
                        print("Resolvent:", resolvent, "\n")

                        if not resolvent:
                            print("Empty Clause Obtained!")
                            print("John likes Peanuts is PROVED.")
                            quit()

                        new_clauses.append(resolvent)

    if not new_clauses:
        print("Query could not be proved.")
        break

    clauses.extend(new_clauses)
