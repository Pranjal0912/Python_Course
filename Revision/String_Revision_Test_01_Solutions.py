# PART-A : 

# Q1. String slicing
# Given:
# s = "Programming"

# Without running the code, predict the output of:
# print(s[0:6]) -> Progra
# print(s[-4:]) -> ming
# print(s[::2]) -> Pormig
# print(s[::-1]) -> gnimmargorp
# print(s[5:2:-1]) -> arg

# Briefly explain the last expression.-> The last statment prints from 5 (inclusive) to 2 index in reverse order 

# Q2. Searching within strings
# Given:
# s = "banana bandana"
# Predict the output:

# print(s.find("ana")) -> 4
# print(s.rfind("ana")) -> 4
# print(s.count("ana")) -> 3
# print(s.find("xyz"))-> -1



# Also explain what happens if you replace the last .find() with .index(). -> if we replace .find() with .index() then all 3 statements would be giving the same result but the last statement might have thrown an error 


# Q3. String immutability
# Consider:
# s = "Python"
# s[0] = "J"


# Explain why this fails. Then write two different ways of producing "Jython" without directly assigning to a string index.

# This fails because string as a data type are immuatable in python and python doesn't simply allow the programmer to change a string at a particular index

# One way is using the replace function : 
s = "Python"
s = s.replace("P", "J")
print(s)

# Other is by string combination of string concatenation and slicing :
s = "Python"
s1 = "J"+s[1:] # This adds a "J" at the start of the string and then proceeds to add that "J" to the rest of the the string starting from index 1 so the first letter "P" is natuarlly ommited

# PS:- In both the cases, a new string object is returned and the no changes can or are done to the orignal string 


# Q4. Case conversion methods
# For:
# s = "hELLO pYTHON"


# Predict the output of:

# print(s.capitalize()) -> Hello python
# print(s.title()) -> Hello Python
# print(s.swapcase()) -> Hello Python
# print(s.lower()) -> hello python


# Explain one difference between .capitalize() and .title().

# -> .capitalize() only makes the first letter of the string capital and rest lowercase
# -> .title() makes the first letter of each word in the string capital( character seperated by a " " space character is called a word) and rest lowercase 

# Q5. Joining and splitting
# Given:
# s = "Messi-Ronaldo-Neymar"

# Write code that:
# 1. Splits the string into a list of three names. 
# 2. Joins those names using " | " as the separator.
# 3. Prints the final string.

s = "Messi-Ronaldo-Neymar"
s1 = s.split("-")
print(s1)
s2 = "|".join(s1)
print(s2)

# Q6. Tricky slicing
# Predict all outputs without executing:

s = "ABCDEFGHIJ"

print(s[8:2:-2]) # -> IGE
print(s[-2:-8:-2]) # -> IGE
print(s[2:8:-1]) # -> ERROR 
print(s[-20:20:3]) # -> ADGJ
print(s[::-3]) # -> JGDA

# Explain why the third expression behaves the way it does.

# ->  Because the direction of indexing is different from the start to end direction 

# Q7. strip() versus replace()
# Given:

s = "xyxPythonxyxy"
print(s.strip("xy")) # -> Python
print(s.lstrip("xy")) # -> Pythonxyxy
print(s.rstrip("xy")) # -> xyxPython
print(s.replace("xy", "")) # -> Python 

# What important distinction between .strip() and .replace() does this demonstrate?

# -> .strip() only removes the characters from the start and end of the string but not from the middle of the string whereas .replace() replaces all occurences of the substring in the string with another substring or an empty string if we want to remove it completely.

# 
# Q8. Inquiry methods
# For each expression, predict True or False and briefly explain why:

print("Python3".isalpha()) # -> False because the string contains a number 3 which is not an alphabet
print("Python3".isalnum()) # -> True because the string contains only alphanumeric characters
print("   \t\n".isspace()) # -> True because the string contains only whitespace characters
print("abc123!".islower()) # -> True because all alphabetic characters are lowercase
print("ABC123!".isupper()) # -> True because all alphabetic characters are uppercase
print("Hello World".istitle()) # -> True because the string is in title case
print("123abc".isidentifier()) # -> False because the string is not a valid identifier
print("Hello\nWorld".isprintable()) # -> False because the string contains a newline character which is not printable


# Q9. Alignment and padding
# Given:

s = "CAT"
print(s.ljust(8, "*")) #-> CAT*****
print(s.rjust(8, "-")) #-> -----CAT
print(s.center(8, ".")) #-> ..CAT... 
print(s.zfill(7)) #-> 00000CAT

#->? i have one question for you buddy :- in this "print(s.center(8, ".")) " this can be the correct answer "..CAT..." or "...CAT.." what will be the more correct one and why

# Explain what happens when the specified width is smaller than the original string length.
#-> Not really sure with this one buddy, let me run and check :
print(s.ljust(2, "8"))

# yeah it prints the orignal word, i know this might come of as cheating but i really couldn't help but running the code and checking the output asap


# Q10. split(), rsplit(), and partition()
# Given:

s = "apple,banana,cherry,mango"

# Predict:

print(s.split(",", 2)) #-> ["apple", "banana", "cherry,mango"]
print(s.rsplit(",", 2)) #-> ["apple,banana", "cherry", "mango"]
print(s.partition(",")) #-> ["apple", ",", "banana,cherry,mango"]
print(s.rpartition(",")) #-> ["apple,banana,cherry", ",", "mango"]


# Explain why partition() and split() return different data types.

# -> split() gives an array with elements that are made based on all the occurence of the substring ( if not givne the maxsplit explicitly)
# -> partition() divides the string and gives an array with 3 elements always [ "whatever is before the seperator", "the seperator itself", "whatever is after the seperator" ]

# Q11. Correct the broken code
# The following code is intended to count how many times "python" appears in a sentence, ignoring case.

s = "Python is fun. I love PYTHON and python."

s.lower()
count = s.count("python")

print(count)

# It gives an incorrect result.
# Identify the mistake, explain why it happens, and correct the code without using a loop.

# The correct version for this is something like this :- 

s = "Python is fun. I love PYTHON and python."
Count = s.count("python")

print(Count)


# why the above version didn't work, because before counting the occurence of the word "python" our code lowercased every word in string s, so 'Python', 'PYTHON' and 'python' all became 'python' hence the false count for the word 

# -> also you did say to not do it without loops and so it did , but even you know that functions like count(), len() etc internally use loop to do the job so there is that 


# Q12. Substring searching with boundaries
# Given:

s = "abracadabra"

# Predict:
print(s.find("bra", 2)) # -> 8
print(s.find("bra", 2, 9)) # -> -1
print(s.rfind("a", 0, 8)) # ->0
print(s.count("a", 3, 9)) # -> 3

# Explain whether the end parameter is inclusive or exclusive.

# -> guessing judging by how things are, i belive the end parameter is always exlusive in all the functions using start and stop , its just a GUESS i am not sure 

# Q13. Unicode character classification
# Predict the result of each expression:

print("123".isdecimal())# -> True
print("²".isdecimal()) # -> False
print("²".isdigit())# -> True
print("½".isdigit())# -> False
print("½".isnumeric())# -> True
print("Ⅻ".isnumeric())# -> True
print("१२३".isdecimal())# -> True

# Then explain the relationship between .isdecimal(), .isdigit(), and .isnumeric().

# don't know please can you esplain this to me buddy, i have no idea about this one.


# Q14. String formatting without f-strings
# Given:

names = ["Alice", "Bob", "Charlie"]

# Produce:

# ********Alice*********
# *********Bob**********
# ********Charlie*******

# Each line must have a total width of 22 characters.
# Use string methods from your notes, not manual calculations of how many * characters to append.

for i in range(len(names)):
    print(names[i].center(22, "*"))

# Q15. Removing prefixes and suffixes
# Given:

filename = "report_final_final.pdf"

# Write code using appropriate string methods to:
# 1. Remove the prefix "report_".
# 2. Remove the suffix ".pdf".
# 3. Remove only the final occurrence of "_final".

filename = ((filename.removeprefix("report_")).removesuffix(".pdf")).removesuffix("_final")
print(filename)

# Explain why .strip() is not a suitable substitute for .removeprefix() or .removesuffix().

# -> I don't know bud , maybe because strip removes from either side of the string wheras removeprefix and removesuffix target a spceific end of the string , Not sure can you explain me if i am not correct 


# Q16. String identity versus equality
# Study this code:

s1 = "hello"
s2 = s1
s3 = s1.replace("h", "j")

print(s1)#-> hello
print(s2)#-> hello
print(s3)#->jello

s1 = s1.upper()

print(s1) #-> HELLO
print(s2) #-> hello

# Predict all outputs, then explain:
# 1. Which variables initially refer to the same object? --> I belive s1 and s2 both refer to the same object whose values is "hello"
# 2. Does .replace() mutate the original string? --> No, none of the string class functions have the power to change or modify the orignal string object, string in general is a immutable object in python, hence '.replace()' function is no exception to this rule 
# 3. Why doesn't changing s1 affect s2? --> because initially when we do s1 = s2, here both s1 and s2 are pointing to the same object with value "hello" but when we do s1 = s1.upper() then at that moment a new object is created with value "HELLO" and then s1 starts pointing to that while s2 is still pointing to the orignal object with value "hello", s2 might have been modified too if s1 and s2 were lists (MAYBE) cuz of mutability of list data type
# Finally, explain whether s1 is s2 is a reliable way to compare string contents and why. --> No despite, s1 and s2 having the same value (and initially pointing to the same object) but on making some operations to s1 (or s2) they eventually point to a different object and while the 2 different object may (due to some operations ) have a similar value but that won't be the same object in memory and hence "s1 is s2" will eventually return false despite having the same value 


# Q17. Empty strings and special method behaviour
# Without running the code, predict the output of:

s = ""

print(s.isalpha()) #-> False
print(s.isdigit()) #-> False
print(s.isspace()) #-> False
print(s.isprintable()) #-> True
print(s.isascii()) #-> True
print(s.startswith("")) #-> True
print(s.endswith("")) #-> True
print("abc".count("")) #-> Not sure whats the output of this one, its really a tricky one 😅🤣
# Pay particular attention to the last three expressions. 
# Explain any results that surprise you.

# "print(s.isprintable()) #-> True" and "print(s.isascii()) #-> True" are surprising to me because I thought that an empty string would not be printable or ascii but it seems like it is considered as a printable and ascii character.


# Q18. Non-overlapping substring occurrences
# Given:

s = "aaaaa"

# Predict:

print(s.count("aa")) # -> 2
print(s.find("aa")) # -> 0
print(s.rfind("aa")) # -> 4
print(s.replace("aa", "X")) # -> XXa
print(s.replace("aa", "X", 1)) # -> Xaaa

# Now answer:
# How many overlapping occurrences of "aa" exist in "aaaaa"? -> 4 overlapping occurences of "aa"
# Write your own code to count the overlapping occurrences using a loop and slicing. Do not use regular expressions.
s = "aaaaa"
char = input("Give the sub string: ")
count = 0
while len(s) >= len(char) :
    index = s.find(char)
    next_char = s[index+1:].find(char)
    if  next_char == 0 :
        count+=1
    if next_char == -1 and len(s) == len(char) and index == 0: 
        count+=1
        break
    s=s[index+1:]
print(count)

# Let me also share with you a learning which i got in this test from this question, in line 322, initially instead of logical 'and' i used bitwise '&' operator and then my if statement always came out to be false, this happened because the precedence of & is higher than comparision operator when epxressions are not seperated by paranethesis 
# So this was a good learning, APART from a fair complex logic ( according to my standars ofcourse tell me if my code passes all the edge cases or not or if there is a better way to approach this problem using Data Structures and Algorithms, i would love to learn from you buddy)


# Q19. Advanced split() edge cases
# Predict the exact output:

s1 = "  apple   banana  cherry  "
s2 = ",apple,,banana,"

print(s1.split()) # -> ['apple','banana','cherry']
print(s1.split(" ")) # -> ['apple','banana','cherry']
print(s1.split(None, 1)) # -> ['apple   banana  cherry  ']
print(s2.split(",")) # -> ['', 'apple', '', 'banana', '']
print(s2.split(",", 2)) # -> ['', 'apple', ',banana,']
print("".split(",")) # -> ['']
print("".split()) # -> ['']

# can you please explain the reasoning for all these except the first 2 

# Then explain the difference between calling .split() with no separator and supplying an explicit separator.

#-> split() with no separator splits the string at any whitespace character and removes any leading or trailing whitespace, while split() with an explicit separator splits the string at the specified separator and retains any leading or trailing separators.

# Q20. Correct a validation program
# The following code is intended to determine whether a string is a valid non-negative integer written using ASCII digits 0–9.

def valid_number(s):
    return s.isnumeric()

# But it incorrectly accepts certain values.

# Your tasks:
# 1. Provide two examples that this function incorrectly accepts. # -> Two examples that this function incorrectly accepts are "²" and "½" because they are numeric characters but not ASCII digits 0-9.
# 2. Explain why .isnumeric() is too broad. # -> There are many numeric characters in Unicode that are not ASCII digits 0-9, such as superscripts, fractions, and Roman numerals. The .isnumeric() method returns True for all of these characters, which is too broad for the intended purpose of validating non-negative integers written using ASCII digits 0-9.
# 3. Correct the function using string methods from your notes.
def valid_number(s):
    return s.isdigit() and s.isascii() and s != ""

# 4. Ensure empty strings, negative numbers, decimal points, and non-ASCII numeric characters are rejected. # The corrected function now checks that the string is composed only of ASCII digits (0-9) and is not empty, 
# The function should return a Boolean.


# Q21. String comparison and Unicode
# Predict the output:

print("apple" < "application") # -> True, since "apple" comes before "application" lexicographically
print("Cat" < "cat") # -> True, since uppercase letters have lower Unicode code points than lowercase letters
print("apple" < "Apple") # -> False, since lowercase letters have higher Unicode code points than uppercase letters
print("10" < "2") # -> True, since "10" comes before "2" lexicographically
print("abc" < "abcd") # -> True, since "abc" comes before "abcd" lexicographically
print("abc" == "ABC".lower()) # -> True, since "abc" is equal to "ABC" converted to lowercase

# Explain the rule Python follows when comparing strings lexicographically.
# Then answer: Is this comparison based on the dictionary order used by humans, or on Unicode code-point values?

# Q22. Debugging a text-processing pipeline
# A student wants to convert this input:

s = "   PYTHON---IS---AWESOME   "

# into:
# Python Is Awesome

# They write:

s.strip()
s.replace("---", " ")
s.title()

print(s)


# But it doesn't work.

# Your tasks:
# 1. Explain the precise reason for the incorrect output. -> This happened because all string function work on string but they do not modify the orignal string, that only happens if we update the value of the string after performing some action on it 
# 2. Correct the code.

s = s.strip()
s = s.replace("---", " ")
s = s.title()

print(s) #--> Now it works fine 

# 3. Rewrite it as one chained expression.

print(s.strip().replace("---", " ").title())

# 4. Explain the sequence in which the chained methods execute.
#-> The methods execute from left to right, with the output of each method being passed as the input to the next method in the chain. First, s.strip() removes leading and trailing whitespace, then s.replace("---", " ") replaces all occurrences of "---" with a space, and finally s.title() capitalizes the first letter of each word in the resulting string.

# 5. State whether the original string object gets modified.
# -> No, the original string object does not get modified. In Python, strings are immutable, so any operation that appears to modify a string actually creates a new string object.

# Q23. Build a custom string search
# Create a function:

# def custom_find(text, sub, start=0):
    # ...

# Requirements:
# - Return the index of the first occurrence of sub at or after start.
# - Return -1 if it is not found.
# - Do not use .find(), .index(), .rfind(), or .count().
# - You may use loops, indexing, slicing, and len().

def custom_find(text, sub, start = 0):
    if sub not in text:
        return -1
    diff = 0
    count = 0
    stop = False
    for i in range(len(sub)):
        if stop:
            break
        if count == len(sub):
            print(diff)
            break
        for j in range(len(text)):
            if text[j] == sub[i]:
                if i == 0:
                    diff = j-i
                    count +=1
                    break
                elif diff == j-i:
                    count+=1
                    break
                else:
                    diff=0
                    count = 0
                    stop= True
                    break


# -> First i wrote this crappy code, but I optimized it further 

def custom_find(text, sub, start = 0):
    count = 0
    # This loop is for iterating through the text starting from the given start index and checking for the substring sub.
    for i in range(len(text)-len(sub)+1):
        if count == len(sub):
            print(i)
            break
        # This loop is for iterating over each character in the substring sub and comparing it with the corresponding character in the text.
        for j in range(len(sub)):
            if sub[j]==text[i+j]:
                count+=1 # If the characters match, increment the count and look if the next character in sub also matches the corresponding character in text.
                continue
            else:
                count = 0 # if the characters do not match, reset the count to 0 and break out of the inner loop to check the next starting position in text.
                break
                

# Test it with:

custom_find("banana", "ana")
custom_find("banana", "ana", 2)
custom_find("python", "java")

# For this exercise, assume sub is nonempty and start is a non-negative integer.
# Explain how your algorithm avoids checking beyond the possible starting positions.

# -> The algorithm avoids checking beyond the possible starting positions by limiting the outer loop to iterate only up to `len(text) - len(sub) + 1`. This ensures that we only check positions where the substring could possibly fit within the text. [This is inline completion by the copilot and i did not write this particular answer, but i think it is correct and makes sense to me so i am keeping it here ]

# Q24. Text transformation with multiple constraints
# Given:

s = "  hELLO,   wORLD!  pYTHON   is FUN.  "

# Produce exactly:  Hello, World! Python Is Fun.

s = s.strip() # Remove leading and trailing whitespace
s = s.title() # Capitalize the first letter of each word and make the rest lowercase
s = s.split() # Split the string into a list of words
s = " ".join(s) # Join the list of words back into a single string with a single space between each word
print(s)

# But the above approach usess most of the methods from the notes which is not allowed in this question, so please show me a way to do this without using the methods from the notes, and also without using regular expressions.

s = "  hELLO,   wORLD!  pYTHON   is FUN.  "
for i in range(len(s)):
    if s[i] != " ":
        s = s[i:] # Remove leading whitespace
        break
for i in range(len(s)-1, -1, -1):
    if s[i] != " ":
        s = s[:i+1] # Remove trailing whitespace
        break

# Not able to do the rest please help, have i complicated it ?

# Constraints:
# - Remove unnecessary whitespace at the beginning and end.
# - Replace every internal run of whitespace with a single space.
# - Correct the capitalization.
# - Preserve punctuation.
# - Do not use regular expressions.
# - Do not manually hardcode the final result.
# Try to use methods from your notes as much as possible.

# Explain why your order of operations matters.

# Q25. Find the hidden assumptions
# A beginner has written the following statements in their Python notes:

# A. If a string contains no non-printable characters,
#    isprintable() must return True.

# B. islower() returns False if a string contains
#    spaces, digits, or punctuation.

# C. Slicing with a negative step always requires
#    explicitly providing start and stop indices.

# D. str.strip("abc") removes the exact substring
#    "abc" from both ends.

# E. A string method that returns the original text
#    necessarily returns the same object in memory.


# For each statement, determine whether it is always true.

# If false, provide a counterexample and explain the correct rule.

# This question is especially important because it tests whether you understand the caveats rather than simply remembering the wording of notes.


# YOU DO THIS ONE PLEASE, I AM TIRED AND NEED A BREAK, I WILL COME BACK TO THIS LATER, I PROMISE


# =====Part-D=======

# Challenge 1 — The String Compressor

# Given a string containing letters, compress consecutive repeated characters using their character followed by the number of times they appear.

# Example 1
# Input:  "aaabbccccdaa"Output: "a3b2c4d1a2"

# Example 2
# Input:  "abcdef"Output: "a1b1c1d1e1f1"

# Example 3
# Input:  ""Output: ""

# Requirements
# - Write compress_string(s) that returns the compressed string.
# - Preserve the original character order and case.
# - Treat uppercase and lowercase characters as different.
# - Do not use itertools.groupby(), regular expressions, or external libraries.
# - Do not use .count() on the whole string to determine consecutive runs.
# - Explain your approach and its time/space complexity.
# Bonus: Write a companion decompress_string(s) function. For this bonus, assume the original characters are letters and each count is a positive integer, possibly containing multiple digits.

s = "aaabbccccdaa"

def compress_string(s):

    new = ""
    prev = ""
    count = 0
    for char in s: # This loop iterates through each character in the input string `s`.
        if char == prev or prev == "": # This condition checks if the current character is the same as the previous character or if it's the first character (when `prev` is empty)
            count+=1 # If true, it increments the count of consecutive characters
            if prev == "": # If it's the first character, it sets `prev` to the current character for the next iteration comparison
                prev = char

        else:
            new += prev + str(count) # An else means that the current character is different from the previous one, so we append the previous character and its count to the new string
            prev = char # Update `prev` to the current character and reset the count to 1 for the next character
            count = 1
    new += prev + str(count)  # This has to be added after the loop to account for the last character and its count, which would not be added in the loop since there is no next character to trigger the else condition.
    return new

new_string = compress_string(s)
print(new_string)

# Now while doing the problem i felt that had I used a counter controlled loop instead of a for each loop, i could have avoided the prev variable and the code would have been a bit more cleaner, but i am not sure if that would have been a better approach or not, what do you think buddy ? Let me try that approach as well 

s = "aaabbccccdaa"

def compress_string(s):
    new = "" 
    count = 0
    for i in range(len(s)):
        if i==0:
            count=1
        elif s[i]==s[i-1]:
            count+=1
        else:
            new += s[i-1]+str(count)
            count = 1
    new += s[-1]+str(count)
    return new  

new_string = compress_string(s)
print(new_string)


# Like it felt this one was the better approach, but i am not sure if it is actually better or not, what do you think buddy ?




# Didin't feel like doing the bonus one cuz i did not understand the question properly also i am not doing the next question because its not clear with the instructions as to what i have to do 