---
date: 2017-04-1 22:34
author: Ed Rantanen
category: py-intro
slug: lesson_6
status: published
---

# PY-Into 6

### Functions

A function, What is it?

It is away to create re-usable code; something you might use more than once or away of
creating blocks of code that are more easily read.

 As an example:
        A Math function
        A print statement

From lesson 1 we saw `c = a**2 + b**2` its called Pythagorean Theorem but the original form was very limiting.
How can we make it more usable?

A function can define something with

- no input and no return
- input and no return
- input and a return

```c
def print_lunchtime():
     print(" Really its lunch time?\n")
```

```c
def math_pythag_therem(data):
     print("a good book to read might be " + data)
```

```c
def math_pythag_therem(a,b):
     #
     # find the hypotenuse of a right triangle
     #
    result = a**2 + b**2
    c = result**(1/2.0)
    return c
```

If you want to read up on the Theorem  go to the [Wiki](https://en.wikipedia.org/wiki/Pythagorean_theorem)

What ideas can you think of for a print statement? Maybe a template for a repeating form block?
Try to come up with a print function.

### Excel

Now a deep dive.

Look at this example of excel.
Now that we know about functions, what can be described about the program?
Also can this program be made better?

 **example:  excel with small functions?** (`excel_example.py`)

??? example "excel_example.py"
    ```python
    #! /usr/bin/env python


    import openpyxl
    import socket


    def create_workbook():
        wb = openpyxl.Workbook()
        return wb


    def create_worksheet(wb, sheet_name):
        work_page = wb.create_chartsheet(sheet_name)
        return work_page


    def data_to_worksheet(wb, data):
        print("blah")
        ws = wb.worksheets[0]
        ws['A1'] = data


    def save_workbook(wb, file_name):
        wb.save(filename=file_name)


    def main():
        # configs
        workbook_name = "dink.xlsx"
        work_sheet_name = "data_1"

        # fake data?
        gobbledygook = socket.gethostname()

        # working code
        wb = create_workbook()
        ws = create_worksheet(wb, work_sheet_name)

        data_to_worksheet(wb, gobbledygook)
        save_workbook(wb, workbook_name)


    if __name__ == "__main__":
        main()
    ```

[Moving forward to Lesson 7](lesson_07.md)

[Moving back to Lesson 5](lesson_05.md)
