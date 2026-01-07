sno=int(input('enter the sno number:'))
sname=input('enter the name of a student:')
marks=float(input('enter the marks:'))
with open('stud.data','a') as fp:
    fp.write(str(sno)+'\t')
    fp.write(sname+'\t')
    fp.write(str(marks)+'\n')
    print('Dta written to the file')
