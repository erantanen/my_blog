---
date: 2017-04-1 22:35
author: Ed Rantanen
category: py-intro
slug: lesson_5
status: published
---

# PY-Into 5

### getopt

getopt is a library for utilizing command line options. By adding arguments we can extend simple static variables.

As we have worked with Pythagorean expression, all the variables have been static in nature now with we can make a
utility that that will take any combination of numbers.

**simple get opt example** (`getopt_test.py`)

??? example "getopt_test.py"
    ```python
    #! /usr/bin/env python



    '''
    \ntemplate of script
    This is the __doc__ and is pulled in as usage mod as needed
    Usage: python template.py  -i <input>    -o <output>"
    Arguments:
    -i      data in to be processed
    -o      result of processing
              Default output = "output.txt"


    Flags:
    -h      help

    Version: 001

    '''

    import sys
    import getopt


    def usage(inData):
        print("\n ", inData)
        print(__doc__)


    def pars_cmd(argv):
        # sets a simple internel default to check file options
        output = "output.txt"
        input = " "

        try:
            opts, args = getopt.getopt(sys.argv[1:], "i:o:vh")
        except getopt.GetoptError as err:
            # print help information and exit:
            print(err)  # will print something like "option -a not recognized"
            usage(1)
            sys.exit(2)

        # checks to see if opts(list) is empty
        if not opts:
            print("There were no options given use -h to see help\n")

        # parses opts and arguments
        for o, a in opts:

            if o in ("-h"):
                usage(2)

            elif o in ("-o"):
                output = a
                print("out:", a)

            elif o in ("-i"):
                input = a
                print("in:", a)

            else:
                assert False, "unhandled option"
        # ...
        # change options check as needed.
        # if (output is None) or (input is None):
        if input is None:
            usage(3)

        return (output, input)


    def pythag_calc(a, b):
        # calculates a^2 + b^2
        # returns a result of x^(1/2)

        res = a + b
        c = res
        return c


    def main():
        options = pars_cmd(sys.argv)

        # do something with options.
        print(options)


    if __name__ == "__main__":
        main()
    ```

Using the example code make a program that you can run from the command line, and test it.

### fizzbuzz?

We are going to use the fizzbuzz as an entry point for the first Euler problem.

   If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6 and 9.
   The sum of these multiples is 23.
   Find the sum of all the multiples of 3 or 5 below 1000.

[Project Euler site](https://projecteuler.net/problem=1)

Going back to the modulo examples, we now add these to an if statement.

```c
elm = 10

 if elm%3 == 0:
     print("elm has no remainder")
```

Right this is pretty straight forward, maybe? Now lets replace elm's static number with
for loop and cycle through some numbers

```c
for elm in range(100):
     if elm%3 == 0:
          print("elm has no remainder")
```

This loop will print all mod 3 results, but the question is geared toward multple 3 and 5.

```c
for elm in range(100):
     if elm%3 == 0 and elm%5 == 0;
          print("elm has no remainder")
```

With a compound conditional we can begin to see how you might solve the whole fizzbuzz issue.

As an example of the same algorithm being used across different
languages look at [my fizzbuzz page](http://pseudopoint.net/the-buzz-of-fizz-code.html)

Also if you want to fork my code or add to it on [GitHub](https://github.com/erantanen/fizzbuzz) go forth
and do great things

[Moving forward to Lesson 6](lesson_06.md)

[Moving back to Lesson 4](lesson_04.md)
