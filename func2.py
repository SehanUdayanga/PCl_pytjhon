# Exercise 20
# Write a function definition named is_negative_even that takes in a number and returns True or False if the value is both less than zero and even.
def is_negative_even(num):
  if num<0 and num%2==0:
    return True
  else:
    return False

  
assert is_negative_even(-4) == True, "Double check your syntax and logic" 
# assert is_negative_even(positive_odd_number) == False, "Double check your syntax and logic"
# assert is_negative_even(positive_even_number) == False, "Double check your syntax and logic"
# assert is_negative_even(negative_odd_number) == False, "Double check your syntax and logic"
# assert is_negative_even(negative_even_number) == True, "Double check your syntax and logic"
print("Exercise 20 is correct.")

# Exercise 24
# Write a function definition named reverse_sign that takes in a number and returns the provided number but with the sign reversed.

def reverse_sign(num):
  return num*(-1)

assert reverse_sign(4) == -4
assert reverse_sign(-5) == 5
# assert reverse_sign(positive_odd_number) == positive_odd_number * -1
# assert reverse_sign(positive_even_number) == positive_even_number * -1
# assert reverse_sign(negative_odd_number) == negative_odd_number * -1
# assert reverse_sign(negative_even_number) == negative_even_number * -1
print("Exercise 24 is correct.")

# Exercise 28
# Write a function definition named is_multiple_of_both_three_and_five that takes in a number and returns True or False if the number is evenly divisible by both 3 and 5.

def is_multiple_of_both_three_and_five(num):
  if num%3==0 and num%5==0:
    return True
  else:
    return False
    

assert is_multiple_of_both_three_and_five(15) == True
assert is_multiple_of_both_three_and_five(45) == True
assert is_multiple_of_both_three_and_five(3) == False
assert is_multiple_of_both_three_and_five(9) == False
assert is_multiple_of_both_three_and_five(4) == False
print("Exercise 28 is correct.")

# Exercise 32
# Write a function definition named square_root that takes in a number and returns the square root of the provided number

import math
def square_root(num):
  return math.sqrt(num)

assert square_root(4) == 2.0
assert square_root(64) == 8.0
assert square_root(81) == 9.0
print("Exercise 32 is correct.")

def subtract(a,b):
  return a-b

# Exercise 33
# Write a function definition named subtract that takes in two numbers and returns the first minus the second argument.
def subtract(a,b):
  return a-b
  
assert subtract(8, 6) == 2
assert subtract(27, 4) == 23
assert subtract(12, 2) == 10
print("Exercise 33 is correct.")

# Exercise 37
# Write a function definition named remainder that takes in two numbers and returns the remainder of first argument divided by the second argument.
def remainder(a,b):
  return a%b
  
assert remainder(3, 3) == 0
assert remainder(5, 2) == 1
assert remainder(7, 5) == 2
print("Exercise 37 is correct.")

import math
def  circumference(r):
  return 2*math.pi*r
# Exercise 42
# Write a function definition named circumference that takes in a number representing a circle's radius and returns the circumference.

assert circumference(3) == 18.84955592153876
assert circumference(5) == 31.41592653589793
assert circumference(7) == 43.982297150257104
print("Exercise 42 is correct.")

def is_vowel(a):
  return a.upper in ["a","e","i","o","u"]


# Exercise 43
# Write a function definition named is_vowel that takes in value and returns True if the value is a, e, i, o, u in upper or lower case.

def is_vowel(a):
  return a.lower() in ["a","e","i","o","u"]

assert is_vowel("a") == True
assert is_vowel("e") == True
assert is_vowel("i") == True
assert is_vowel("o") == True
assert is_vowel("u") == True
assert is_vowel("A") == True
assert is_vowel("E") == True
assert is_vowel("I") == True
assert is_vowel("O") == True
assert is_vowel("U") == True
assert is_vowel("banana") == False
assert is_vowel("Q") == False
assert is_vowel("y") == False
assert is_vowel("aei") == False
assert is_vowel("iou") == False
print("Exercise 43 is correct.")

def has_vowels(value):
  for letter in value:
    return letter.lower() in ["a","e","i","o","u"] 

# Exercise 44
# Write a function definition named has_vowels that takes in value and returns True if the string contains any vowels.

def has_vowels(value):
  for letter in value:
    if letter.lower() in ["a","e","i","o","u"]:
      return True
  return False

assert has_vowels("banana") == True
assert has_vowels("ubuntu") == True
assert has_vowels("QQQQ") == False
assert has_vowels("wyrd") == False
print("Exercise 44 is correct.")


# Exercise 45
# Write a function definition named count_vowels that takes in value and returns the count of the nubmer of vowels in a sequence.

def count_vowels(value):
  count =0
  for letter in value:
    if letter.lower() in ["a","e","i","o","u"]:
      count+=1
  return count
     

assert count_vowels("banana") == 3
assert count_vowels("ubuntu") == 3
assert count_vowels("mango") == 2
assert count_vowels("QQQQ") == 0
assert count_vowels("wyrd") == 0
print("Exercise 45 is correct.")


# Exercise 46
# Write a function definition named remove_vowels that takes in string and returns the string without any vowels

def remove_vowels(value):
  res =""
  for l in value:
    if l.lower() not in ["a","e","i","o","u"]:
        res=res+l
  return res
  
assert remove_vowels("banana") == "bnn"
assert remove_vowels("ubuntu") == "bnt"
assert remove_vowels("mango") == "mng"
assert remove_vowels("QQQQ") == "QQQQ"
print("Exercise 46 is correct.")

def starts_with_vowel(value.lower()):
  if value[0] in ["a","e","i","o","u"]:
    return True
  else:
    return False

# Exercise 47
# Write a function definition named starts_with_vowel that takes in string and True if the string starts with a vowel

def starts_with_vowel(value):
  value=value.lower()
  if value[0] in ["a","e","i","o","u"]:
    return True
  else:
    return False

assert starts_with_vowel("ubuntu") == True
assert starts_with_vowel("banana") == False
assert starts_with_vowel("mango") == False
print("Exercise 47 is correct.")


# Exercise 47
# Write a function definition named starts_with_vowel that takes in string and True if the string starts with a vowel

def starts_with_vowel(value):
  count=0
  value=value.lower()
  for l in value:
    count+1

  if value[count] in ["a","e","i","o","u"]:
    return True
  else:
    return False

assert starts_with_vowel("ubuntu") == True
assert starts_with_vowel("banana") == False
assert starts_with_vowel("mango") == False
print("Exercise 47 is correct.")

# Exercise 48
# Write a function definition named ends_with_vowel that takes in string and True if the string ends with a vowel
def starts_with_vowel(value):
    if not value:  # handle empty string
        return False
    return value[0].lower() in "aeiou"

assert ends_with_vowel("ubuntu") == True
assert ends_with_vowel("banana") == True
assert ends_with_vowel("mango") == True
assert ends_with_vowel("spinach") == False
print("Exercise 48 is correct.")
