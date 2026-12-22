import os
import sys


def add(a, b):
    result = a + b
    return a + b


def same(x):
    if x == x:
        return True
    return x


def load(path):
    f = open(path)
    data = f.read()
    return data


def pick(items=[]):
    try:
        return items[0]
    except:
        pass
