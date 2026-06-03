# write a program to find the maximum 4 numbers(Function)(Unsolved)

# create a class cart with private list of items use methods to add remove and view all items
class Cart:
    def __init__(self,items):
        self.__items = items

    def add(self,item):
        self.__items.append(item)
        
    def remove(self,item):
        if item in self.items:
            self.items.remove(item)
        else:
            print("item Not found")

    def display(self):
        print("list is", self.__items)

a = Cart(["a","b","c"])
a.add("e")
a.remove("b")
a.display()

# create a class circle and take private radius donot allow modification in radius after initialization

# write a aprogram where class vehicle has a method start() class car inherits from vehicle and calls start()

# Create a base class Person with attribute name and age. Make a derived class Student with additional attribute grade. Print all details using a single method.

# create a father constructor which print "father" mother constructor which prints "motheer" child inherits both print and check which constructor is getting printed 

# create account class with balance loan class with loan amount customer inherits from both and print value

# maths  class has marks of maths english has english student inherits both and prints total marks (discussed in polymorphism class)

# Create a class Employee with calculate_salary and ovveride in manager and developer

# Create an abstract class Vehicle with an abstract method start() create 2 classes car and bike implement start() method to print different results. call a start_vehicle to call the start() method create obj for both class 

# remove duplicates in a sorted array (Pointers)

# Using two pointer approach reverse alphabets in a given string  (pointers)

# Question - Find all unique triplets that sum to zero in a give list of numbers  (pointers)

# https://leetcode.com/problems/make-the-string-great/description/

# take a string and reverse the string(stack)

# Check whether string is palindrome or not(stack)

# https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/description/   (stack)

# https://leetcode.com/problems/remove-outermost-parentheses/description/    (stack)

# https://leetcode.com/problems/decode-string/description/

# ## stack Practice question

# Valid Parentheses
# Min Stack
# Next Greater Element
# Daily Temperatures
# Reverse String using Stack
# Remove Adjacent Duplicates ##

# ### Linked list
# create 7 nodes and link them next to each other 

# Print second node of the linked list 

# print first three nodes of ll

# create 5 nodes connect 1 to 3, 3 to 5, 5 to 2, 2 to 4 and print them 

# Calulate no of nodes of all 
