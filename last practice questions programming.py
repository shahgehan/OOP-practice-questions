# Qno1
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Ali", 20)
s2 = Student("Sara", 21)
print(s1.name, s1.age)
print(s2.name, s2.age)

# Qno2
class Student:
    def __init__(self, name):
        self.name = name
    def introduce(self):
        print("My name is", self.name)

Student("Ali").introduce()

# Qno3
class Car:
    def __init__(self, model, year):
        self.model = model
        self.year = year
    def start(self):
        print("Car started")

Car("Toyota", 2022).start()

# Qno4
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show_info(self):
        print(self.name, self.age)

Person("Ahmed", 25).show_info()

# Qno5
class Circle:
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r * self.r
    def circumference(self):
        return 2 * 3.14 * self.r

c = Circle(5)
print(c.area(), c.circumference())

# Qno6
class Employee:
    def __init__(self, salary):
        self.salary = salary

e = Employee(50000)
e.salary = 60000
print(e.salary)

# Qno7
class Book:
    def __init__(self, title):
        self.title = title
    def rename(self, new_title):
        self.title = new_title

b = Book("Old")
b.rename("New")
print(b.title)

# Qno8
class Laptop:
    def __init__(self, price):
        self.price = price
    def discount(self, percent):
        self.price -= self.price * percent / 100

l = Laptop(100000)
l.discount(10)
print(l.price)

# Qno9
class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h

print(Rectangle(4, 5).area())

# Qno10
class Calculator:
    def add(self,a,b): return a+b
    def subtract(self,a,b): return a-b
    def multiply(self,a,b): return a*b
    def divide(self,a,b): return a/b

c = Calculator()
print(c.add(2,3))

# Qno11
class Counter:
    count = 0
    def __init__(self):
        Counter.count += 1

Counter()
Counter()
print(Counter.count)

# Qno12
class City:
    def __init__(self,name,pop):
        self.name=name
        self.population=pop

print(City("Lahore",10000000).name)

# Qno13
class Animal:
    def __init__(self,name):
        self.name=name
    def make_sound(self):
        print("Animal sound")

Animal("Dog").make_sound()

# Qno14
class Student:
    def __init__(self,marks):
        self.marks=marks
    def get_grade(self):
        return "Pass" if self.marks>=50 else "Fail"

print(Student(60).get_grade())

# Qno15
class Fan:
    def __init__(self,speed):
        self.speed=speed
    def change_speed(self,new):
        self.speed=new

f=Fan(1)
f.change_speed(3)
print(f.speed)

# Qno16
class BankUser:
    def __init__(self,balance):
        self.balance=balance
    def deposit(self,amt):
        self.balance+=amt
    def withdraw(self,amt):
        self.balance-=amt

u=BankUser(1000)
u.deposit(500)
print(u.balance)

# Qno17
class Movie:
    def __init__(self,rating):
        self.rating=rating
    def update_rating(self,r):
        self.rating=r

m=Movie(4)
m.update_rating(5)
print(m.rating)

# Qno18
class Phone:
    def __init__(self,battery):
        self.battery=battery
    def check_battery(self):
        print(self.battery,"%")

Phone(80).check_battery()

# Qno19
class Temperature:
    def __init__(self,c):
        self.c=c
    def to_f(self):
        return (self.c*9/5)+32

print(Temperature(25).to_f())

# Qno20
class ShopItem:
    def __init__(self,price,qty):
        self.price=price
        self.qty=qty
    def total_price(self):
        return self.price*self.qty

print(ShopItem(100,3).total_price())

# Qno21
class Animal:
    def speak(self): print("Animal")
class Dog(Animal):
    def bark(self): print("Bark")

Dog().bark()

# Qno22
class Vehicle:
    pass
class Car(Vehicle):
    def __init__(self,seats):
        self.seats=seats

print(Car(5).seats)

# Qno23
class A:
    def __init__(self):
        print("Parent")
class B(A):
    def __init__(self):
        super().__init__()
        print("Child")

B()

# Qno24
class Parent:
    def start(self):
        print("Start parent")
class Child(Parent):
    def start(self):
        print("Start child")

Child().start()

# Qno25
class Shape:
    pass
class Circle(Shape):
    def area(self): return 10
class Square(Shape):
    def area(self): return 20

print(Circle().area(), Square().area())

# Qno26
class LivingThing: pass
class Animal(LivingThing): pass
class Dog(Animal): pass

# Qno27
class Student: pass
class Athlete: pass
class ScholarAthlete(Student,Athlete): pass

# Qno28
class Furniture: pass
class Table(Furniture):
    def __init__(self,legs): self.legs=legs
class Chair(Furniture):
    def __init__(self,back): self.back=back

# Qno29
class Parent:
    def info(self): print("Parent")
class Child(Parent):
    def info(self): print("Child")

Child().info()

# Qno30
class BankAccount:
    def __init__(self,b): self.b=b
class SavingsAccount(BankAccount):
    def __init__(self,b,rate):
        super().__init__(b)
        self.rate=rate

# Qno31
class Transport: pass
class Bus(Transport): pass
class Train(Transport): pass
class Flight(Transport): pass

# Qno32
class Parent:
    def show(self): print("Parent")
class Child(Parent):
    def show(self):
        super().show()
        print("Child")

Child().show()

# Qno33
class Device: pass
class Laptop(Device): pass
class Mobile(Device): pass
class Tablet(Device): pass

# Qno34
class Animal: pass
class Dog(Animal): pass
class Cat(Animal): pass
class Cow(Animal): pass

# Qno35
class A: pass
class B: pass
class C(A,B): pass

# Qno36
class Cat:
    def sound(self): print("Meow")
class Dog:
    def sound(self): print("Bark")

for a in [Cat(),Dog()]:
    a.sound()

# Qno37
def do_work(obj):
    obj.work()

class Teacher:
    def work(self): print("Teach")
class Doctor:
    def work(self): print("Treat")

do_work(Teacher())
do_work(Doctor())

# Qno38
class Square:
    def calculate(self): print("Square")
class Circle:
    def calculate(self): print("Circle")
class Triangle:
    def calculate(self): print("Triangle")

# Qno39
class Human:
    def greet(self): print("Hello")
class Robot:
    def greet(self): print("Hi")

for x in [Human(),Robot()]:
    x.greet()

# Qno40
class Bird:
    def fly(self): print("Flying")
class Crow(Bird):
    def fly(self): print("Crow flies")
class Penguin(Bird):
    def fly(self): print("Cannot fly")

# Qno41
print(len([1,2]), len({"a":1}), len((1,)))

# Qno42
class Staff:
    def duty(self): print("Staff duty")
class Chef(Staff):
    def duty(self): print("Cook")
class Waiter(Staff):
    def duty(self): print("Serve")

# Qno43
def move_vehicle(v):
    v.move()

# Qno44
class Game:
    def play(self): print("Play game")
class Music:
    def play(self): print("Play music")

# Qno45
class Payment:
    def pay(self): print("Pay")
class CardPayment(Payment):
    def pay(self): print("Card Pay")
class OnlinePayment(Payment):
    def pay(self): print("Online Pay")

# Qno46
class BankAccount:
    def __init__(self):
        self.__balance=0
    def deposit(self,a): self.__balance+=a
    def show_balance(self): print(self.__balance)

# Qno47
class Laptop:
    def __init__(self,p):
        self._price=p
    def show(self):
        print(self._price)

# Qno48
class Student:
    def __init__(self):
        self.__marks=0
    def set_marks(self,m):
        if m>=0:
            self.__marks=m

# Qno49
class Employee:
    def __init__(self,s):
        self.__salary=s
    def bonus(self):
        return self.__salary*0.1

# Qno50
class Car:
    def __init__(self,e):
        self.__engine_number=e
    def get_engine(self):
        return self.__engine_number

# Qno51
class Book:
    def __init__(self):
        self.__available=True

# Qno52
class Patient:
    def calculate_priority(self): return 1
class EmergencyPatient(Patient):
    def calculate_priority(self): return 10

# Qno53
class Product:
    def price(self): return 100

# Qno54
class Device:
    def on(self): print("On")
    def off(self): print("Off")

# Qno55
class BankAccount:
    def __init__(self,b):
        self.__b=b

# Qno56
class Person:
    def get_role_info(self): print("Person")

# Qno57
class Vehicle:
    def calculate_rent(self,days): return days*100

# Qno58
class Character:
    def attack(self): print("Attack")

# Qno59
class Order:
    def get_total_price(self): return 500

# Qno60
class Researcher:
    def calculate_contribution(self): return 1
class SeniorResearcher(Researcher):
    def calculate_contribution(self): return 5
