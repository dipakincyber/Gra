# Gra Language 🟢

> **A simple, fun, and powerful programming language built for everyone.**  
> Created by **Dipak** — because coding should feel natural, not scary.

---

## What is Gra?

Gra is a programming language designed to be as close to plain English as possible.  
No semicolons everywhere. No brackets hell. No confusing symbols.  
Just clean, readable code that anyone can write and understand.

```
str, name
name = dipak
print, hello name!
```
Output:
```
hello dipak!
```

That's it. That's Gra.

---

## Run It

No installation needed. Just open `gra_ide.html` in any browser and start coding.  
Or use the Python interpreter:

```bash
python3 gra.py yourfile.gra
```

---

## The Two Rules

| Symbol | What it does | Example |
|--------|-------------|---------|
| `,` | Opens a keyword | `print, hello` |
| `;` | Separates statements on the same line | `a = 1; b = 2; print, a` |

That's the whole syntax. Everything else is just English.

---

## 1. Variables

Declare your variable type first, then assign it.

```
int, age
age = 21

str, name
name = dipak

float, price
price = 9.99

# declare multiple at once
int, (a, b, c)
a = 10; b = 20; c = 30
```

**Types:**
- `int` — whole numbers (1, 2, 100)
- `str` — text (hello, dipak)
- `float` — decimal numbers (3.14, 9.99)

---

## 2. Print & Ask

```
print, hello world!

# print a variable
int, score
score = 99
print, your score is score

# raw literal — prints exactly as written, nothing evaluated
print, |- score = 99

# ask user for input
str, name
ask, what is your name? > name
print, hello name!
```

---

## 3. If / Else

```
int, score
score = 75

if, score >= 90
    print, grade A — excellent!
else if, score >= 75
    print, grade B — good job!
else if, score >= 60
    print, grade C — not bad
else,
    print, keep studying!
end,
```

**Operators:**

| Symbol | Meaning |
|--------|---------|
| `>` | greater than |
| `<` | less than |
| `>=` | greater or equal |
| `<=` | less or equal |
| `=` | equal |
| `!=` | not equal |

---

## 4. Loops

### Repeat — run N times
```
repeat, 5
    print, hello!
end,
```

### While — keep going until condition is false
```
int, i
i = 1

while, i <= 100
    print, i
    i = i + 1
end,
```

### Each — loop through a list
```
nums = [10, 20, 30]

each, n in nums
    print, n
end,
```

### Stop & Skip
```
# stop, = break out of loop
# skip, = skip to next iteration

int, i
i = 0
repeat, 10
    i = i + 1
    if, i = 5
        skip,
    end,
    print, i
end,
```

---

## 5. Functions

```
# define
make, greet (name)
    print, hello name! welcome to Gra
end,

# call
call, greet (dipak)
```

### Return a value
```
make, add (a, b)
    give back, a + b
end,

int, result
result = call, add (10, 25)
print, result is result
```

---

## 6. Lists

```
nums = [1, 2, 3, 4, 5]

# add item
add to, nums > 6

# remove item
remove from, nums > 3

# get length
int, size
length, nums > size
print, list has size items

# access by index
int, first
first = nums[0]
print, first

# loop through
each, n in nums
    print, n
end,
```

---

## 7. Math

```
int, (r1, r2, r3)

r1 = round, 3.7       # 4
r2 = sqrt, 144        # 12
r3 = power, 2 8       # 256

print, r1
print, r2
print, r3
```

**Arithmetic operators:** `+` `-` `*` `/` `%`

---

## 8. Error Handling

```
try,
    int, x
    x = 10
    print, x is x — all good!
catch,
    print, something went wrong
end,
```

---

## 9. Files

```
# write to file
write, hello dipak! > notes.txt

# read from file
str, content
read, notes.txt > content
print, content
```

---

## 10. Comments

```
# this is a comment — gra ignores it
print, but this runs
```

---

## Full Example — All Together

```
# gra demo program — by dipak

make, greet (name)
    print, welcome name!
end,

str, name
ask, what is your name? > name
call, greet (name)

int, score
ask, enter your score > score

if, score >= 90
    print, excellent!
else if, score >= 75
    print, good job!
else,
    print, keep going!
end,

# count down from 5
int, i
i = 5
while, i > 0
    print, i
    i = i - 1
end,

print, done!
```

---

## Translate From Python or C

Got existing code? Gra can translate it.  
Open the IDE → **Translate tab** → paste Python or C → get Gra instantly.

---

## Save Your Code

From the IDE you can save as:
- `.gra` — your Gra source code
- `.py` — compiled Python code ready to run

---

## Quick Cheatsheet

```
int, x          # declare integer
str, name       # declare string
float, price    # declare float
x = 10          # assign
print, hello    # output
ask, q? > var   # input
if, x > 5       # condition
else if, x = 5  # chained condition
else,           # fallback
end,            # close block
repeat, 5       # loop N times
while, x > 0    # while loop
each, i in list # for each loop
stop,           # break
skip,           # continue
make, fn (args) # define function
call, fn (args) # call function
give back, val  # return value
add to, list > val      # append
remove from, list > val # remove
length, list > size     # get length
round, 3.7      # math functions
sqrt, 16
power, 2 8
try,            # error handling
catch,
write, text > file.txt  # file write
read, file.txt > var    # file read
# comment       # comment
|- raw text     # raw literal
```

---

## Why Gra?

- ✅ No confusing syntax
- ✅ Reads like English
- ✅ Runs in the browser — no install
- ✅ Compiles to Python
- ✅ Translates Python & C into Gra
- ✅ Great for beginners
- ✅ Fun to write

---

*Gra — made with love by Dipak.*  
*Because everyone deserves to code.*
