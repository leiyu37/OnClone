#!/usr/bin/env python3

sample_list = []
f_in = open("counts.txt")
for line in f_in.readlines():
    if "Run_ID" not in line:
        tumor = line.strip().split()[1].split("|")[1]
        if tumor not in sample_list:
            sample_list.append(tumor)
f_in.close()

f_out = open("max.txt", "w")
for sample in sample_list:
    counts_list = []
    f_in = open("counts.txt")
    for line in f_in.readlines():
        if "Run_ID" not in line:
            tumor = line.strip().split()[1].split("|")[1]
            if tumor == sample:
                counts_list.append(int(line.strip().split()[0]))
    f_in.close()
    print(sample)
    print(counts_list)
    f_out.write("{}\t{}\n".format(sample, max(counts_list)))
f_out.close()
