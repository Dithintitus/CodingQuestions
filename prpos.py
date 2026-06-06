infix = input("Enter covert to Postfix:")
in2=infix
stack = []
postfix = ""

for ch in infix:
    if ch.isalnum():
        postfix += ch
    elif ch == '(':
        stack.append(ch)
    elif ch == ')':
        while stack[-1] != '(':
            postfix += stack.pop()
        stack.pop()
    else:
        while stack and stack[-1] != '(':
            top = stack[-1]

            if (ch in '+-' and top in '+-*/^') or \
               (ch in '*/' and top in '*/^') or \
               (ch == '^' and top == '^'):
                postfix += stack.pop()
            else:
                break

        stack.append(ch)
while stack:
    postfix += stack.pop()
print("Postfix =", postfix)


infix = in2
infix = infix[::-1]
temp = ""
for ch in infix:
    if ch == '(':
        temp += ')'
    elif ch == ')':
        temp += '('
    else:
        temp += ch

stack = []
postfix = ""

for ch in temp:

    if ch.isalnum():
        postfix += ch

    elif ch == '(':
        stack.append(ch)

    elif ch == ')':
        while stack[-1] != '(':
            postfix += stack.pop()
        stack.pop()

    else:
        while stack and stack[-1] != '(':
            top = stack[-1]

            if (ch in '+-' and top in '+-*/^') or \
               (ch in '*/' and top in '*/^'):
                postfix += stack.pop()
            else:
                break

        stack.append(ch)

while stack:
    postfix += stack.pop()

prefix = postfix[::-1]

print("Prefix =", prefix)
