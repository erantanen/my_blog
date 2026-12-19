---
date: 2017-04-1 22:32
author: Ed Rantanen
category: py-intro
slug: lesson_8
status: published
---

# PY-Into 8

### Toys?

Sometimes you just have to play ...

So make a toy or two or three

Here a couple of toys that I created, there are all sorts of variations on these but the idea is to learn and have fun.

enjoy!

   I was asked today about sin and cos .
   So a quick break down of these two ... [wiki page](https://en.wikipedia.org/wiki/Sine)

=====

**the wave** (`vert_sin_moving_string.py`)

??? example "vert_sin_moving_string.py"
    ```python
    #! /usr/bin/env python


    '''
    Silly program/toy to print a string using a vertical sin wave
    as a flowing justify.

    a list is built with 36 elements, 0-360 degree's

    list is then built into for loop, and used as
    vertically as a horizontal justification.


    '''

    import math
    import time

    data = 'the brown fox jumped over the lazy dog'


    def sin_list_build():
        angle_list = []
        for angle in range(0, 360, 10):
            y = math.sin(math.radians(angle))
            angle_list.append(int(y * 10))
            # print(int(y * 10))
        return angle_list


    def sinwave_print(wave, data, iteration):
        a_length = len(data)
        incr = 0
        while incr < iteration:
            for i in wave:
                width = int(i) + a_length + 12
                print("{:>{width}}".format(data, width=width))
                time.sleep(.1)
            incr += 1





    wave = sin_list_build()
    sinwave_print(wave, data, 5)
    ```

**variations on silly spinner** (`ascii_txt_spinner.py`)

??? example "ascii_txt_spinner.py"
    ```python
    #! /usr/bin/env python


    """
    a silly spinning text mechanism
    or printing of periods?
    """


    # from sys import stdout
    # from time import sleep

    # for i in range(1,20):
    #     stdout.write("\r%d" % i)
    #     stdout.flush()
    #     sleep(1)
    # stdout.write("\n")


    list_spin1 = ['-', '/', '|', '\\', '-', '/', '|', '\\', '-', '/', '|', '\\']


    # for i in list_spin:

    # for i in range(33, 47+1):
    #     i = chr(i)
    #     stdout.write("\r%s" % i)
    #     stdout.flush()
    #     sleep(.5)
    #
    # stdout.write("\n")

    # -------------------------


    # while True:
    #     for elm in range(40):
    #         print(".", end=" ")
    #
    #     print("\n")

    # --------------------------------
    from sys import stdout
    from time import sleep

    for i in range(1,20):
        stdout.write("\r%d" % i)
        stdout.flush()
        sleep(1)
    stdout.write("\n")
    ```

=====

[Moving forward to Lesson 9](lesson_09.md)

[Moving back to Lesson 6](lesson_06.md)
