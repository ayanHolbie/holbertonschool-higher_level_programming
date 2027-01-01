#!/usr/bin/python3
string = "abcdefghijklmnopqrstuvwxyz"
for i in string:
    if i != "q" and i != "e":
        print("{}".format(i), end="")
