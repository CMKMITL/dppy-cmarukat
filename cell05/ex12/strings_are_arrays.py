#!/usr/bin/env python3

import sys

result = ""

if len(sys.argv) != 2:
    print("none")
else:
    for i in sys.argv[1]:
        if i == "z":
            result = result+i

    if result == "":
        print("none")
    else:
        print(result)

        
    
        
