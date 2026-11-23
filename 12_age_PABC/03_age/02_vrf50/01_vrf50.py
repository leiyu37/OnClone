#!/usr/bin/env python3

in_path = "../01_vrf/00_combine.txt"

f_in = open(in_path)
f_out = open("vrf50.txt", "w")

for line in f_in.readlines():
    if line.startswith("Normal"):
        f_out.write(line)
    else:
        columns = line.split()
        vrf = float(columns[6])
        if vrf >= 0.5:
            f_out.write(line)

f_in.close()
f_out.close()
