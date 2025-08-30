def get_averange_age_of_students():
    averange=0
    sum=0
    for i in ages:
        sum+=i
    averange=int(sum)/len(ages)
    print(f"averange of students age={averange}")
def capitalize_name_list():
    capitalize_list=[word.capitalize() for word in names]
    k=0
    for i,j in zip(capitalize_list,ages):
        k=k+1
        print(f"{k}. name={i} \tage= {j}")

def exit():
    print("you choose exit.have a good day")

print("welcome to sutudent management list...")
print("------------------------------------------")

while True:
    print("\n 1.add a student")
    print("2.view student list")
    print("3.remove a student")
    print("4.upgrade students data")
    print("5.get averange students age")
    print("6.capitalize name list")
    print("7.exit")
    print("..........................................................")
    print("please select a number between 1 and 7")

    choice=int(input("enter your choice="))
    if choice==1:
        add_a_student()
    elif choice ==2:
        view_student_list()
    elif choice==3:
        remove_a_student()
    elif choice==4:
        upgrade_students_data()
    elif choice==5:
        get_averange_age_of_students()
    elif choice==6:
        capitalize_name_list()
    elif choice==7:
        exit()
        break
    else:
        print("invalid number.try again")