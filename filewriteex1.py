sno=12
sname='Rakesh'
marks=123
with open('stud.data','w') as fp:
    fp.write(str(sno)+'\t')
    fp.write(sname+'\t')
    fp.write(str(marks)+'\n')
    print('Dta written to the file')
