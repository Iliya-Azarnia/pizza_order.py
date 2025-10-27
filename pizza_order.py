toppings = ['mushrooms', 'pineapple', 'extra cheese']
w = input('would you like to order pizza ? ')
if w.lower() == 'yes':
    x = input('what toppings do you want ? ')
    y = input('what toppings do you want ? ')
    z = input('what toppings do you want ? ')
    requests = [x,y,z]
    for request in requests:
        if request.lower() in toppings:
            print('adding ' + request)
        else :
            print(request + ' is not available. ' )
    print('your pizza order is ready ')
else :
    print('ok then goodbye...')