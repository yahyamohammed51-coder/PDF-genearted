"""Programming for Data Science: class activity.
Run with Python or in Colab after installing reportlab.
Set SAMPLE_MODE=False to enter your own inputs.
"""
from datetime import date
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase.pdfmetrics import stringWidth

# ---------------- STEP 1 ----------------
STUDENT_NAME = "Mohammed Yahya"
FILE_NAME = "Mohammed_Yahya_PythonBasics.pdf"
SAMPLE_MODE = True
# ----------------------------------------
W, H = A4
M = 50
_c = canvas.Canvas(FILE_NAME, pagesize=A4)
_c.setTitle("Python Basics - " + STUDENT_NAME)
_y = H - 80
_page = 1

def _decor():
    _c.setFont("Helvetica", 9); _c.setFillGray(0.35)
    _c.drawString(M, H - 35, f"Programming for Data Science  |  {STUDENT_NAME}")
    _c.drawRightString(W - M, H - 35, date.today().strftime("%d-%m-%Y"))
    _c.line(M, H - 42, W - M, H - 42)
    _c.drawCentredString(W / 2, 28, f"Page {_page}")
    _c.setFillGray(0)

def new_page():
    global _y, _page
    _c.showPage(); _page += 1; _decor(); _y = H - 70

def _need(h):
    if _y - h < 50:
        new_page()

def _wrap(text, font, size, width):
    out = []
    for para in str(text).split("\n"):
        line = ""
        for word in para.split(" "):
            t = (line + " " + word).strip()
            if stringWidth(t, font, size) <= width:
                line = t
            else:
                out.append(line); line = word
        out.append(line)
    return out

def write_heading(text):
    global _y
    _need(50); _y -= 12
    _c.setFont("Helvetica-Bold", 14); _c.setFillColorRGB(0.1, 0.2, 0.5)
    _c.drawString(M, _y, text); _c.setFillGray(0); _y -= 8
    _c.line(M, _y, W - M, _y); _y -= 16

def write_line(text, bold=False):
    global _y
    font = "Helvetica-Bold" if bold else "Helvetica"
    for ln in _wrap(text, font, 10.5, W - 2 * M):
        _need(14); _c.setFont(font, 10.5); _c.drawString(M, _y, ln); _y -= 14

def write_result(label, value):
    global _y
    _need(15)
    _c.setFont("Helvetica", 10.5); _c.drawString(M, _y, f"{label} ")
    x = M + stringWidth(f"{label} ", "Helvetica", 10.5)
    _c.setFont("Helvetica-Bold", 10.5); _c.setFillColorRGB(0.05, 0.5, 0.15)
    _c.drawString(x, _y, str(value)); _c.setFillGray(0); _y -= 15

def write_code(code_text):
    global _y
    # Keep indentation intact (the original template wrapped away spaces).
    lines = code_text.strip("\n").expandtabs(4).splitlines()
    i = 0
    while i < len(lines):
        _need(30)
        fit = max(1, int((_y - 56) // 11))
        chunk = lines[i:i + fit]
        h = len(chunk) * 11 + 8
        _c.setFillGray(0.92); _c.rect(M, _y - h + 8, W - 2 * M, h, stroke=0, fill=1); _c.setFillGray(0)
        _c.setFont("Courier", 8.5)
        for ln in chunk:
            size = min(8.5, 8.5 * (W - 2*M - 12) / max(1, stringWidth(ln, "Courier", 8.5)))
            _c.setFont("Courier", size)
            _c.drawString(M + 6, _y - 2, ln); _y -= 11
        _y -= 6; i += fit

def space(n=20):
    global _y
    _y -= n

def save_pdf():
    _c.save()
    print("Saved", FILE_NAME)

_decor()

# Each code block is both printed in the PDF and executed.
# Sample input uses the same input() calls as interactive mode.
import builtins

def run_task(code, samples=()):
    write_code(code)
    queue = iter(samples)
    def read_input(prompt=""):
        value = next(queue) if SAMPLE_MODE else builtins.input(prompt)
        if "password" in prompt.lower() and not SAMPLE_MODE:
            write_line("Input: " + prompt + "[hidden]")
        else:
            write_line("Input: " + prompt + value)
        return value
    ns = {"input": read_input, "write_result": write_result,
          "write_line": write_line}
    exec(code, ns)

def note(text):
    write_line("Explanation: " + text)
    space(8)

def sub(title, required=110):
    _need(required)
    write_line(title, bold=True)

write_heading("Task 0 : Introduction")
write_code('''print("Python Basics: Class Activity")''')
write_result("Activity:", "Python Basics: Class Activity")
write_line("Python is a high-level programming language with simple and readable syntax.")
write_line("It is used in Data Science to collect, clean and analyse data.")
write_line("Libraries such as NumPy and pandas help process large datasets.")
write_line("Python also helps create charts and build machine learning models.")
write_line("This report contains " + ("sample" if SAMPLE_MODE else "interactive") + " inputs and actual program results.")

space(12)
write_heading("Task 1 : Arithmetic Operators")
sub("1a. Seven arithmetic operations", 335)
run_task('''a = int(input("First number: "))
b = int(input("Second number: "))
write_result(f"{a} + {b} =", a + b)
write_result(f"{a} - {b} =", a - b)
write_result(f"{a} * {b} =", a * b)
if b != 0:
    write_result(f"{a} / {b} =", a / b)
    write_result(f"{a} // {b} =", a // b)
    write_result(f"{a} % {b} =", a % b)
else:
    write_line("Cannot divide by zero")
write_result(f"{a} ** {b} =", a ** b)''', ["15", "4"])
note("These operators add, subtract, multiply, divide, floor-divide, find the remainder and calculate powers.")
write_line("Difference: / returns ordinary division, while // rounds the quotient down to the nearest integer (floor division).")
space(8)
sub("1b. Shopping bill", 240)
run_task('''price = float(input("Item price: "))
quantity = int(input("Quantity: "))
total = price * quantity
vat = total * 21 / 100
final = total + vat
write_result("Total:", round(total, 2))
write_result("VAT (21%):", round(vat, 2))
write_result("Final amount:", round(final, 2))''', ["19.99", "3"])
note("VAT is 21% of the total. Adding VAT to the total gives the final bill.")
sub("1c. Time converter", 170)
run_task('''seconds = int(input("Seconds: "))
h = seconds // 3600
m = (seconds % 3600) // 60
s = seconds % 60
write_result(f"{seconds} seconds =", f"{h} h {m} min {s} s")''', ["7384"])
note("Floor division gives full hours and minutes; the remainder gives the seconds left over.")

new_page()
write_heading("Task 2 : Logical Operators with IF / ELSE")
sub("2a. Library card", 180)
run_task('''age = int(input("Age: "))
has_id = input("Do you have student ID? (yes/no): ").lower()
if age >= 18 and has_id == "yes":
    result = "Card approved"
else:
    result = "Card not approved"
write_result("Decision:", result)''', ["20", "yes"])
note("Both conditions must be true because the and operator is used.")
sub("2b. Weekend plan", 180)
run_task('''weather = input("Weather (sunny/rainy): ").lower()
free_time = input("Free time (yes/no): ").lower()
if weather == "sunny" or free_time == "yes":
    result = "Go out"
else:
    result = "Stay home"
write_result("Plan:", result)''', ["rainy", "yes"])
note("The or operator needs at least one true condition, so free time is enough.")
sub("2c. Password length using not", 160)
run_task('''password = input("Password: ")
if not (len(password) >= 8):
    result = "Password too short"
else:
    result = "Password accepted"
write_result("Decision:", result)''', ["abc123"])
note("The not operator reverses the condition; a password shorter than eight characters is rejected.")
sub("2d. Truth table (no loop)", 200)
run_task('''write_line("A, B : A and B, A or B")
write_result("True, True:", f"{True and True}, {True or True}")
write_result("True, False:", f"{True and False}, {True or False}")
write_result("False, True:", f"{False and True}, {False or True}")
write_result("False, False:", f"{False and False}, {False or False}")''')
note("And is true only when both inputs are true; or is false only when both inputs are false.")

new_page()
write_heading("Task 3 : Identity and Membership Operators")
sub("3a. Identity operators", 265)
run_task('''a = [1, 2, 3]
b = a
c = [1, 2, 3]
write_result("a == c:", a == c)
write_result("a is c:", a is c)
write_result("a is b:", a is b)
write_result("a is not c:", a is not c)
write_result("id(a):", id(a))
write_result("id(b):", id(b))
write_result("id(c):", id(c))''')
note("a == c is True because their values match. a is c is False because they are separate objects. a and b refer to the same object. IDs vary each run.")
sub("3b. Membership in a string", 150)
run_task('''word = input("Enter a word: ")
write_result("Letter a in word:", "a" in word)
write_result("Letter a not in word:", "a" not in word)
sentence = "I love data science"
write_result("data in sentence:", "data" in sentence)''', ["banana"])
note("The in operator checks whether a character or substring exists; not in checks its absence.")
sub("3c. Membership in a list", 170)
run_task('''fruits = ["apple", "banana", "mango", "orange"]
fruit = input("Fruit name: ").lower()
if fruit in fruits:
    result = "Available"
else:
    result = "Not available"
write_result("Fruit status:", result)''', ["Apple"])
note("lower() makes Apple become apple, so the list lookup succeeds.")
sub("3d. Checking None", 76)
run_task('''x = None
write_result("x is None:", x is None)''')
note("The is operator checks whether x refers to the special None object.")

new_page()
write_heading("Task 4 : IF, ELIF, ELSE")
sub("4a. Grade calculator", 230)
run_task('''marks = float(input("Marks (0-100): "))
if marks < 0 or marks > 100:
    grade = "Invalid marks"
elif marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "F"
write_result("Grade:", grade)''', ["85"])
note("The conditions are checked in order, and the first matching grade is selected.")
sub("4b. Temperature and Fahrenheit", 235)
run_task('''c = float(input("Temperature in Celsius: "))
if c < 0:
    category = "Freezing"
elif c <= 15:
    category = "Cold"
elif c <= 25:
    category = "Pleasant"
else:
    category = "Hot"
f = c * 9 / 5 + 32
write_result("Temperature category:", category)
write_result("Celsius:", c)
write_result("Fahrenheit:", f)''', ["22"])
note("The if-elif-else chain classifies the temperature, and the formula converts Celsius into Fahrenheit.")
sub("4c. Cinema ticket", 265)
run_task('''age = int(input("Age: "))
student = input("Student (yes/no): ").lower()
if age < 0:
    write_result("Ticket:", "Invalid age")
else:
    if age < 5:
        price = 0
    elif age <= 17:
        price = 5
    elif age <= 25 and student == "yes":
        price = 10 * 0.80
    elif age <= 64:
        price = 10
    else:
        price = 6
    write_result("Ticket price (EUR):", round(price, 2))''', ["21", "yes"])
note("A student aged 18 to 25 gets 20% off the normal 10 EUR adult ticket.")

new_page()
write_heading("Task 5 : FOR and WHILE Loops with Strings")
sub("5a. Vowel and consonant counter", 220)
run_task('''sentence = input("Enter a sentence: ")
vowels = 0
consonants = 0
for letter in sentence.lower():
    if letter.isalpha():
        if letter in "aeiou":
            vowels += 1
        else:
            consonants += 1
write_result("Vowels:", vowels)
write_result("Consonants:", consonants)''', ["Python is fun 123"])
note("The loop checks letters only, ignoring spaces, numbers and punctuation.")
sub("5b. Letter by letter", 180)
run_task('''word = input("Enter a word: ")
for position, letter in enumerate(word):
    write_result(f"Position {position} :", letter)''', ["Python"])
note("enumerate() gives both the position and the letter, starting at zero.")
sub("5c. Reverse a string and check palindrome", 220)
run_task('''word = input("Enter a word: ")
reverse = ""
i = len(word) - 1
while i >= 0:
    reverse += word[i]
    i -= 1
write_result("Reversed word:", reverse)
write_result("Palindrome:", word == reverse)''', ["level"])
note("The while loop reads the word backwards. A palindrome matches its reverse.")
sub("5d. Password tries", 260)
run_task('''correct = "python123"
tries = 0
success = False
while tries < 3 and not success:
    password = input("Enter password: ")
    tries += 1
    if password == correct:
        success = True
        write_result(f"Try {tries} :", "correct")
    else:
        write_result(f"Try {tries} :", "wrong")
if success:
    write_result("Final status:", "Access granted")
else:
    write_result("Final status:", "Account locked")''', ["hello", "123456", "python123"])
note("The loop stops when the correct password is entered or three attempts have been used.")
sub("5e. Extra - multiplication table", 240)
run_task('''number = int(input("Enter a number: "))
for i in range(1, 11):
    write_result(f"{number} x {i} =", number * i)''', ["7"])
note("The for loop repeats ten times to calculate the multiplication table.")
write_line("For vs while: Use for when iterating over a sequence or a known range. Use while when repetition depends on a condition.")

new_page()
write_heading("Task 6 : Functions")
write_line("6e. Extra - reusable helper (defined first for use in 6a-6d)", bold=True)
# Each subsection uses this same helper definition.
helper = '''def write_task_result(title, value):
    """Write a title and result to the PDF, then return the value."""
    write_line(title, bold=True)
    write_result("Result:", value)
    return value'''
write_code(helper)
write_line("The helper is called repeatedly in the following exercises.")
space(8)

def run_function_task(code):
    write_code(code)
    exec(helper + "\n\n" + code, {"write_line": write_line, "write_result": write_result})

sub("6a. Calculator function", 330)
run_function_task('''def calculator(a, b, operator):
    """Return the result of the selected arithmetic operation."""
    if operator in ("/", "//", "%") and b == 0:
        return "Cannot divide by zero"
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
    elif operator == "//":
        return a // b
    elif operator == "%":
        return a % b
    elif operator == "**":
        return a ** b
    return "Invalid operator"

write_task_result("calculator(12, 3, '+')", calculator(12, 3, "+"))
write_task_result("calculator(15, 4, '//')", calculator(15, 4, "//"))
write_task_result("calculator(8, 0, '/')", calculator(8, 0, "/"))''')
note("The function returns the requested result and prevents division by zero.")
sub("6b. Library card function", 200)
run_function_task('''def check_card(age, has_id):
    """Return the library card approval status."""
    if age >= 18 and has_id.lower() == "yes":
        return "Card approved"
    return "Card not approved"

write_task_result("check_card(20, 'yes')", check_card(20, "yes"))
write_task_result("check_card(16, 'no')", check_card(16, "no"))''')
note("The same function can approve or reject different applicants without rewriting the logic.")
sub("6c. Grade function", 290)
run_function_task('''def get_grade(marks):
    """Return a grade letter or an invalid-marks message."""
    if marks < 0 or marks > 100:
        return "Invalid marks"
    elif marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    return "F"

write_task_result("get_grade(94)", get_grade(94))
write_task_result("get_grade(72)", get_grade(72))
write_task_result("get_grade(110)", get_grade(110))''')
note("The function returns the grade for valid marks and rejects marks outside 0 to 100.")
sub("6d. Vowel counter function", 230)
run_function_task('''def count_vowels(text):
    """Return the number of vowels in a string."""
    count = 0
    for letter in text.lower():
        if letter in "aeiou":
            count += 1
    return count

write_task_result("count_vowels('Education')", count_vowels("Education"))
write_task_result("count_vowels('Python')", count_vowels("Python"))''')
note("The function counts vowels regardless of uppercase or lowercase letters.")
sub("6d. Palindrome function", 245)
run_function_task('''def is_palindrome(word):
    """Return True if a word is the same forwards and backwards."""
    reverse = ""
    i = len(word) - 1
    while i >= 0:
        reverse += word[i]
        i -= 1
    return word == reverse

write_task_result("is_palindrome('radar')", is_palindrome("radar"))
write_task_result("is_palindrome('python')", is_palindrome("python"))''')
note("The function returns a Boolean value by comparing the original word with its reverse.")
write_line("6e explanation: The reusable helper writes each title and result and returns the supplied value. It is called more than twice above.")

new_page()
write_heading("Final Task : Summary")
write_line("The arithmetic operators task was the easiest because the calculations were simple.")
write_line("The while loop task was the hardest because I had to control the loop condition.")
write_line("I learned how logical operators combine conditions in Python.")
write_line("I also learned how to use loops to process characters in a string.")
write_line("Functions helped me reuse code and return different results for different inputs.")
write_line("These skills are useful for solving basic Data Science problems.")
save_pdf()
