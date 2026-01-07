try:
    with open('kvr2.data') as fb:
        print('Type of fb={}'.format(type(fb)))
        print('File opened in read mode successfully')
except FileNotFoundError:
    print('File does not exist')