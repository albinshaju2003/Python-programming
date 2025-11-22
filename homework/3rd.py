user_input = "abc"
try:
    num = int(user_input)
    print('Valid integer:', num)
except ValueError:
    print('Invalid integer input')