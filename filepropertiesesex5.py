try:
    with open('kvr2.data','x') as fp:
        print('-'*50)
        print('name of the file=',fp.name)
        print('file mode=',fp.mode)
        print('is this file is readable=',fp.readable())
        print('Is this file is Writeable',fp.writable())
        print('Is this file is closed ?=',fp.closed)
        print('-'*50)
    print('Out off with open() as Is this file is closed=',fp.closed)
except FileExistsError:
    print('Specified file name already exist')