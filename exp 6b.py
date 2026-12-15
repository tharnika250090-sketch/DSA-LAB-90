Operators = set(['+', '-', '*', '/', '(', ')', '^'])  # collection of operators
Priority = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}   # priorities of operators

def infixToPostfix(expression):
    stack = []      # initialization of empty stack
    output = ''

    for character in expression:
        if character not in Operators:   # operand: append to postfix expression
            output += character
        elif character == '(':           # opening bracket: push onto stack
            stack.append('(')
        elif character == ')':           # closing bracket: pop until '('
            while stack and stack[-1] != '(':
                output += stack.pop()
            stack.pop()                  # discard '('
        else:                            # operator
            while stack and stack[-1] != '(' and Priority[character] <= Priority[stack[-1]]:
                output += stack.pop()
            stack.append(character)

    while stack:                         # pop remaining operators
        output += stack.pop()
