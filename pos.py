inp = input("Enter the expression: ")
inp = inp.split(",")
st = []
for i in inp:
    if i.isdigit():
        st.append(int(i))
    else:
        y = st.pop()
        x = st.pop()
        if i == "+":
            st.append(x + y)
        elif i == "*":
            st.append(x * y)
        elif i == "-":
            st.append(x - y)
        elif i == "/":
            st.append(x // y)
print("Result:", st[-1])
