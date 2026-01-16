from grammar import grammar, terminals, non_terminals

def closure(items):# to find the closure of LR0 items
    result = set(items)
    changed = True

    while changed:
        changed = False
        for lhs, rhs in list(result):
            dot = rhs.index(".")#to find the position of . durning the process
            if dot < len(rhs) - 1:# if dot is not the end look for further symbol
                symbol = rhs[dot + 1]
                if symbol in grammar:# if the symbol is non terminal we add all the production related to the symbol
                    for prod in grammar[symbol]:
                        item = (symbol, (".",) + tuple(prod))
                        if item not in result:
                            result.add(item)
                            changed = True
    return result


def goto(items, symbol):
    moved = set()
    for lhs, rhs in items:
        dot = rhs.index(".")
        if dot < len(rhs) - 1 and rhs[dot + 1] == symbol:
            new_rhs = list(rhs)
            new_rhs[dot], new_rhs[dot + 1] = new_rhs[dot + 1], new_rhs[dot]
            moved.add((lhs, tuple(new_rhs)))
    return closure(moved)


def canonical_collection():
    start_item = ("S'", (".", "S"))
    states = [closure({start_item})]

    changed = True
    while changed:
        changed = False
        for state in states:
            for symbol in terminals + non_terminals:
                new_state = goto(state, symbol)
                if new_state and new_state not in states:
                    states.append(new_state)
                    changed = True
    return states

