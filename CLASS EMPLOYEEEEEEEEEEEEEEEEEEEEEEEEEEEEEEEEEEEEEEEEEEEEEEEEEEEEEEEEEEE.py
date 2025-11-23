class Employee:
    def __init__(self):
        print("EMPOYEE CREATED..........")
    def __del__(self):
        print("DESTRUCTOR CALLED..............")
def Create_obj():
    print("MAKING OBJECT...........")
    obj=Employee()
    print("FUNCTION END........")
    return obj
print("CALLIN Create_obj() FUNCTION.......")
obj=Create_obj()
del obj