def double(arg):
    print('Antes ', arg)
    arg = arg * 2
    print('Depois ', arg)

def change(arg):
    print('Antes ', arg)
    arg.append('mais dados')
    print('Depois: ', arg)
