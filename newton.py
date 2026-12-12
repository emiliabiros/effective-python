#!/usr/bin/env python3
import argparse

parser = argparse.ArgumentParser(add_help=False)
parser.add_argument("function")
parser.add_argument("-x", type=float, default=1.0)
parser.add_argument("-h", dest="step", type=float, default=0.00001)
parser.add_argument("-n", type=int, default=100)
parser.add_argument("-e", type=float, default=0.000001)
parser.add_argument("--help", action="help")

args = parser.parse_args()

def f(x):
    return eval(args.function)

x = args.x

for i in range(args.n):
    d = (f(x + args.step) - f(x - args.step)) / (2 * args.step)

    if abs(d) < 1e-14:
        print("Pochodna wynosi zero.")
        break

    new_x = x - f(x) / d

    if abs(f(new_x)) < args.e or abs(new_x - x) < args.e:
        x = new_x
        print("Miejsce zerowe:", x)
        break

    x = new_x
else:
    print("Nie osiągnięto wymaganej dokładności. Wynik:", x)
