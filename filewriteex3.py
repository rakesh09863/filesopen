x=(10,'rak',False)
with open('std2.data','a') as fp:
    fp.writelines(str(x)+'\n')
    print('Data Written to the file')