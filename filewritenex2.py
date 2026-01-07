sno=1
sname='Ravi'
marks=12
with open('stud.data','a') as fp:
    fp.write(str(sno)+'\t')
    fp.write(sname+'\t')
    fp.write(str(marks)+'\n')
    print('Dta written to the file')
