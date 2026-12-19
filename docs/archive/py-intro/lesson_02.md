---
date: 2017-04-1 22:48
author: Ed Rantanen
category: py-intro
slug: lesson_2
status: published
---

# PY-Into 2

### comments
pound sign
3 back ticks
example of comments:
 **example: comments** (`comment.py`)

??? example "comment.py"
    ```python
    #! /usr/bin/env python

    '''

    Reason for being? 

    hello world ? doc util

    some gobbledygook

    Author:? 
    Date:?


    '''

    # single line

    blah = "ich ich ichy do?"  # after comement





    def usage():
        print(__doc__)


    def main():
        # print usage?
        usage()

        print(blah)


    if __name__ == "__main__":
        main()
    ```

### variables

bag_full_of_candy = 5

box = bag_full_of_candy * 5

       x = 2
       y = 4

### data structures

tuple : position =(x,y)

list  :
       routes = []
       routes.append(position)

*Note:* Latitude is "0" at equator, "90" north pole / "-90" at south pole

dictionary :
            fisheries_area = {}
            fisheries_area["cod"] = (x,y)

### conditionals

Decision making, the "If" statement, it is based on some type of boolean logic or algebra.
What is Boolean algebra?

`Boolean algebra is the branch of algebra in which the values of the variables are the
truth values true and false, usually denoted 1 and 0 respectively.`

from [Boolean algebra wiki](https://en.wikipedia.org/wiki/Boolean_algebra)
for [Python specific Boolean](https://en.wikibooks.org/wiki/Non-Programmer%27s_Tutorial_for_Python_2.6/Boolean_Expressions)

 Test code of boolean logic **boolean prints** (`boolean_test.py`)

??? example "boolean_test.py"
    ```python
    #! /usr/bin/env python


    # from https://en.wikibooks.org/wiki/Non-Programmer%27s_Tutorial_for_Python_2.6/Boolean_Expressions

    a = 6
    b = 7
    c = 42

    print(1, a == 6)
    print(2, a == 7)
    print(3, a == 6 and b == 7)
    print(4, a == 7 and b == 7)
    print(5, not a == 7 and b == 7)
    print(6, a == 7 or b == 7)
    print(7, a == 7 or b == 6)
    print(8, (not a == 7 and b == 6))

    print(9, not a == 7 or not b == 6)
    ```

As we look at dynamic code, variables are not static so the information we set has to be evaluated.

Such as a number value.

if an incoming argument is 5.

we might have statements looking for something less than 4 but if it is equal do something else.

      if argument < 4:
          print("less than 4")
      elif argument == 4:
          print("equals 4)
      else:
          print("greater than 4")

[Moving forward to Lesson 3](lesson_03.md)

[Moving back to Lesson 1](lesson_01.md)
