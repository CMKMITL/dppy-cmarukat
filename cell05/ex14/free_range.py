#!/usr/bin/env python3

import sys

if len(sys.argv) == 3:

    try:
        start = int(sys.argv[1])
        end = int(sys.argv[2]) + 1
        print(list(range(start, end)))
    except ValueError:
        print("Invalid input")

else:
    print("none")