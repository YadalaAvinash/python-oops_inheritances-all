# 1.single Inheritance
# 2.multiple Inheritance
# 3.multilevel Inheritance
# 4.Hierarchical Inheritance
# 5.hybrid  Inheritance

class student:   # parent class
    def __init__(self,name): # contractor
        self.name=name
    def details(self):
        print("Name :",self.name)
class fulldetails(student):                   # child class
    def __init__(self,section,phone,name):
        super().__init__(name)            # calling the parent class using super keyworld
        self.section=section
        self.phone=phone
    def extradetails(self):
        print(self.section)
        print(self.phone)
collage=fulldetails("YADALA AVINASH",8121160256,"A")
collage.details()
collage.extradetails()

# single inheritances
class parent:
    def __init__(self,first):
        self.first=first 
    def single(self):
        print(self.first)
class son(parent):
    def __init__(self,first,second,third):
        super().__init__(first)
        self.second=second
        self.third=third
    def single2(self):
        print("second :", self.second)
        print("Third :",self.third)
a=son("YADALA AVINASH","somala",20)
a.single()
a.single2()

# multiple inheritance
class marks:
    def __init__(self,Telugu):
        self.Telugu=Telugu
    def subject1(self):
        print("subject1 :",self.Telugu)

class tenthmarks:
    def __init__(self,English):
        self.English=English
    def subject2(self):
        print("Subject2 :",self.English)
class student1(marks,tenthmarks):
    def __init__(self,Telugu,English,Maths,social):
        Telugu.__init__(self,Telugu)
        English.__init__(self,English)
        self.Maths=Maths
        self.social=social
    def subject3(self):
        print("subject3 :",self.Maths)
        print("subject4 :",self.social)
life=student1("TELUGU","ENGLISH","MATHS","SOCIAL")
life.subject1()
life.subject2()
life.subject3()


# multilevel inheritaces

class a:         # parsent class
    def __init__(self,x):
        self.x=x
    def last(self):
        print(self.x)

class b (a):  # child 1
    def __init__(self,x,y):
        super().__init__(x)
        self.y=y
    def first(self):
        print(self.y)
class c (b):  #child class 2
    def __init__(self,y,z):
        super().__init__(self,z)
        self.z=z 
    def five(self):
        print(self.z)
one=b("PYTHON","JAVA")    # object creation
second=c("HTML","CSS")
one.first()  # funcation calling here
second.five()
one.last()


# 4.Hierarchical Inheritance
class fruits:
    def __init__(self, color1,color2):
        self.color1=color1
        self.color2=color2
    def printfruits(self):
        print(self.color1)
        print(self.color2)
class human(fruits):
    def __init__(self,color1,color2,human1,human2):
        super().__init__(color1,color2)
        self.human1=human1
        self.human2=human2
    def printhuman(self):
        print(self.human1)
        print(self.human2)

class animals(fruits):
    def __init__(self,color1,color2,cat,rat):
        super().__init__(color1,color2)
        self.cat=cat
        self.rat=rat
    def printanimals(self):
        print(self.cat)
        print(self.rat)
obj=animals("one","two","third","four")
obj.printanimals()
obj.printfruits()












    


