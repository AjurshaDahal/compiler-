
from parsing_table import build_table
from parser import parse_string

#building parser
ACTION, GOTO, states = build_table()

print("\nTotal LR(0) States:", len(states))
#start parsing 
input_string = ["id", "=", "id", "*", "id"]
parse_string(ACTION, GOTO, input_string)
