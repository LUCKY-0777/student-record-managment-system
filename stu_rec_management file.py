import csv
def write():
    f=open('student records.csv','w',newline='')
    wo=csv.writer(f)
    wo.writerow(['student id','student name','student class','section','roll no.','marks'])
    while True:
        student_id=int(input('enter student id'))
        student_name=input('enter student name')
        Class=int(input('enter student class'))
        section=input('enter student section')
        rollno=int(input('enter student roll no.'))
        marks=int(input('enter student marks'))
        list=[student_id,student_name,Class,section.upper(),rollno,marks]
        wo.writerow(list)
        ch=input('more y/n')
        if ch in 'Nn':
            break
def append():
    f=open('student records.csv','a',newline='')
    wo=csv.writer(f)
    while True:
        student_id=int(input('enter student id'))
        student_name=input('enter student name')
        Class=int(input('enter student class'))
        section=input('enter student section')
        rollno=int(input('enter student roll no.'))
        marks=int(input('enter student marks'))
        list=[student_id,student_name,Class,section.upper(),rollno,marks]
        wo.writerow(list)
        ch=input('more y/n')
        if ch in 'Nn':
            break
def read():
    f=open('student records.csv','r')
    ro=csv.reader(f)
    next(ro)
    for i in ro:
        print(i)
def search():
    student_id=int(input('enter the student id you want to search about'))
    f=open('student records.csv','r')
    ro=csv.reader(f)
    next(ro)
    for i in ro:
        print(i)
        if int(i[0])==student_id:
            print(i)
def update():
    student_id=int(input('enter the student id you want to update about'))
    print(' ')
    print('press the key accordingly as u want to change the record about')
    print('press 1 if you want to update his/her name')
    print('press 2 if you want to change his/her class')
    print('press 3 if you want to change his/her section')
    print('press 4 if you want to change his/her roll no.')
    print('press 5 if you want to change his/her marks')
    print(' ')
    keypressed=int(input('enter the type of operation you want to perform'))
    f=open('student records.csv','r+',newline='')
    ro=csv.reader(f)
    next(ro)
    nl=[]
    for i in ro:
        if int(i[0])==student_id:
            if keypressed==1:
                stu_name=input('enter the updated name of the student')
                i[1]=stu_name
                nl.append(i)
            if keypressed==2:
                stu_class=input('enter the updated class of the student')
                i[2]=stu_class
                nl.append(i)
            if keypressed==3:
                stu_section=input('enter the updated section of the student')
                i[3]=stu_section
                nl.append(i)
            if keypressed==4:
                stu_rollno=input('enter the updated roll no. of the student')
                i[4]=stu_rollno
                nl.append(i)
            if keypressed==5:
                stu_name=input('enter the updated marks of the student')
                i[5]=stu_name
                nl.append(i)
        else:
            nl.append(i)
    f.seek(0)
    wo=csv.writer(f)
    wo.writerow(['student id','student name','student class','section','roll no.','marks'])
    wo.writerows(nl)
print('welcome to student system record management system')
print(' ')
count=0
while True:
    print('press 1 to write records in the file from scratch')
    print('press 2 to append records in the file')
    print('press 3 to display records of the file')
    print('press 4 to search record in the file and display it')
    print('press 5 to update record in the file and update it')
    print(' ')
    keypressed=int(input('enter the type of operation u want to perform on file'))
    if keypressed == 1:
        count=count+1
        if count==2:
            break
        write()
    if keypressed == 2:
        append()
    if keypressed == 3:
        read()
    if keypressed == 4:
        search()
    if keypressed == 5:
        print('do you want to see records before applying any changes y/n?')

        choice=input()
        if choice in 'nN':
            update()
        else:
            read()
            update()
    choice=input('do you want to perform more actions')
    if choice in 'Nn':
        break
