# x=int(input('Enter a value:'))
# # when ask to enter a value press ctrl+c
# print(x)
try:
    x=int(input('Enter a value:'))
    # when ask to enter a value press ctrl+c
    print(x)
except KeyboardInterrupt:
    print('\nYou have interrupt the program!')

print('Thank you for using the program')