
def pretty_action(action):#converting raw action to readable text
    if action[0] == "shift":
        return f"SHIFT → state {action[1]}"
    elif action[0] == "reduce":
        return f"REDUCE → {action[1]} (pop {action[2]} symbols)"
    elif action[0] == "accept":
        return "ACCEPT"
    return "ERROR"


def parse_string(ACTION, GOTO, tokens):
    stack = [0]#loop where stack holds state number and symbols and $ marks the end
    tokens.append("$")

    print("\n=========== PARSING TRACE ===========\n")

    step = 1
    while True:
        state = stack[-1]#stack poining
        symbol = tokens[0]
        action = ACTION.get((state, symbol))#lookup parsing table

        print(f"Step {step}")
        print("------------------------------------")
        print("Stack      :", stack)
        print("Input      :", " ".join(tokens))
        print("Action     :", pretty_action(action) if action else "ERROR")
        print("------------------------------------")

        if action is None:  #due to shift reuce conflict
            print("\nParsing Error Occured (Shift–Reduce Conflict)")
            return

        if action[0] == "shift":
            stack.append(symbol)
            stack.append(action[1])
            tokens.pop(0)#pushing symbol and new states

        elif action[0] == "reduce":
            lhs, length = action[1], action[2]
            for _ in range(2 * length):
                stack.pop() #removing rhs symbol and states
            state = stack[-1]
            stack.append(lhs)
            stack.append(GOTO[(state, lhs)])

        elif action[0] == "accept":
            print("\n String is Accepted")
            return

        step += 1
