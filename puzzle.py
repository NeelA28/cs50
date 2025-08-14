from logic import *

A = Symbol("A")
B = Symbol("A")
C = Symbol("A")
D = Symbol("A")
E = Symbol("A")
F = Symbol("A")
G = Symbol("A")
H = Symbol("A")
I = Symbol("A")
J = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")
A = Symbol("A")

# Puzzle 0
# A says "I am both a knight and a knave."
knowledge0 = And(
    # TODO
    And(Or(AKnight,AKnave),Not(And(AKnave,AKnight))),
    Implication(AKnight, And(AKnight, AKnave)),
    Implication(AKnave, Not(And(AKnight, AKnave)))
)

# Puzzle 1
# A says "We are both knaves."
# B says nothing.
knowledge1 = And(
    # TODO
    And(Or(AKnight, AKnave), Not(And(AKnave, AKnight))),
    And(Or(BKnight, BKnave), Not(And(BKnave, BKnight))),

    Implication(AKnight, And(AKnave, BKnave)),
    Implication(AKnave, Not(And(AKnave, BKnave)))
)

# Puzzle 2
# A says "We are the same kind."
# B says "We are of different kinds."
knowledge2 = And(
    # TODO
And(Or(AKnight, AKnave), Not(And(AKnave, AKnight))),
    And(Or(BKnight, BKnave), Not(And(BKnave, BKnight))),
    And(Or(CKnight, CKnave), Not(And(CKnave, CKnight))),
    Implication(AKnight, Or(And(AKnight,BKnight),And(AKnave,BKnave))),
    Implication(AKnave, Not(Or(And(AKnight,BKnight),And(AKnave,BKnave)))),
    Implication(BKnight,  Or(And(AKnight, BKnave),And(BKnight,AKnave))),
    Implication(BKnave, Not(Or(And(AKnight, BKnave),And(BKnight,AKnave))))
)

# Puzzle 3
# A says either "I am a knight." or "I am a knave.", but you don't know which.
# B says "A said 'I am a knave'."
# B says "C is a knave."
# C says "A is a knight."
knowledge3 = And(
    # TODO
And(Or(AKnight, AKnave), Not(And(AKnave, AKnight))),
    And(Or(BKnight, BKnave), Not(And(BKnave, BKnight))),
    And(Or(CKnight, CKnave), Not(And(CKnave, CKnight))),

    Or(Implication(AKnight, AKnight),Implication(AKnight,AKnave)),
    Or(Implication(AKnave, Not(AKnight)),Implication(AKnave,Not(AKnave))),
    Implication(BKnight, Implication(AKnight, AKnave)),
    Implication(BKnight, Implication(AKnave, AKnight)),
    Implication(BKnave, Implication(AKnight, AKnight)),
    Implication(BKnave, Implication(AKnave, AKnave)),
    Implication(BKnight, CKnave),
    Implication(BKnave, CKnight),
    Implication(CKnight,AKnight),
    Implication(CKnave, AKnave),
)


def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3)
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if model_check(knowledge, symbol):
                    print(f"    {symbol}")

if __name__ == "__main__":
    main()
