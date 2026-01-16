# table.py
from grammar import grammar, terminals, non_terminals
from lr0_items import canonical_collection, goto
from follow import FOLLOW

def build_table():
    states = canonical_collection()
    ACTION = {}
    GOTO = {}

    for i, state in enumerate(states):
        for lhs, rhs in state:
            dot = rhs.index(".")

            # SHIFT
            if dot < len(rhs) - 1:
                symbol = rhs[dot + 1]
                if symbol in terminals:
                    next_state = goto(state, symbol)
                    j = states.index(next_state)
                    ACTION[(i, symbol)] = ("shift", j)

            # REDUCE
            if dot == len(rhs) - 1 and lhs != "S'":
                prod_len = len(rhs) - 1
                for a in FOLLOW[lhs]:
                    if (i, a) in ACTION:
                        print("⚠ SHIFT–REDUCE CONFLICT at state", i, "on symbol", a)
                    ACTION[(i, a)] = ("reduce", lhs, prod_len)

            # ACCEPT
            if lhs == "S'" and rhs == ("S", "."):
                ACTION[(i, "$")] = ("accept",)

        # GOTO table
        for nt in non_terminals:
            next_state = goto(state, nt)
            if next_state:
                j = states.index(next_state)
                GOTO[(i, nt)] = j

    return ACTION, GOTO, states
