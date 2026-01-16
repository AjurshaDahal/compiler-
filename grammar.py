grammar = {
    "S'": [["S"]],
    "S": [["L", "=", "R"], ["R"]],
    "L": [["*", "R"], ["id"]],
    "R": [["L"]]
}

terminals = ["id", "*", "=", "$"]
non_terminals = ["S'", "S", "L", "R"]
