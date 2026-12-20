---
date: 2017-04-1 22:47
author: Ed Rantanen
category: py-intro
slug: lesson_3
status: published
---

# PY-Into 3

### strings

Python has some really interesting tools to work with strings.

*Strings* are groups of letters and/or numbers:

```python
blah = "Beam Me Up, Scotty"
blah[0]
blah[:3]
blah[:-2]
blah[::-1]
```

The -1 syntax is quite interesting, try it in the python shell.
What is the result?
Doing a quick test what other variations can you see?

When you have more than one string or word you want to put together then you cat (concatenation) them  like this.

```python
b = "hello"
c = "world"
result = b + c

result = "hello" + "world"
```

- You can not cat different types like str and int
- Perform a cast on one or other

```python
b = 1
c = " dog"
result = str(b) + c

result = str(1) + " dog\n"
print(result)
```

- "\n" when working with strings sometimes you might want a new line
- "\t" or maybe a tab.

The "\\" is called an escape character. What other escape sequences are there?

---

Now that we have a string how do we write that string to a file? Or how do we read from a file? Well ...

```python
FH = open("blah.txt", "w")
FH.write("Space… the final frontier.")
FH.close
```

A different way to open a file, this one does not require a close.

```c
with open("blah.txt", "w") as FH:
    FH.write("Space… the final frontier.")
    FH.write(1)
```

I put an error in the code do you see it?
Hint "write" only utilizes string type unless its called out.
How would we fix this?

 **example: a quick fix?** (`file_open.py`)

??? example "file_open.py"
    ```python
    #! /usr/bin/env python


    """
    example showing how to open a file and what to do with non strings


    """




    with open("blah.txt", "w") as FH:
        FH.write("Space… the final frontier.")

        for elm in range(10):
            #elm has been cast to a string
            FH.write(str(elm) + "\n")
    ```

Now reading and appending are similar to writing, but we change out the "w" with an "r" or "a" now if we want to
read something it will have to be captured by a variable.

```c
FH = open("blah.txt", "r")
file_input = FH.read()
FH.close
```

Once we have the variable file_input with some data what should we do with it now?

Test this out with the python shell!

[Moving forward to Lesson 4](lesson_04.md)

[Moving back to Lesson 2](lesson_02.md)
