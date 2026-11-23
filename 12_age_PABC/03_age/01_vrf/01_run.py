#!/usr/bin/env python3
import subprocess

in_path = "../04_targetSNP.recode.vcf"

cmd = "rm -r ./output"
subprocess.call(cmd, shell = True)
cmd = "mkdir ./output"
subprocess.call(cmd, shell = True)

cmd = "chmod 700 ./vrf50SoGV.py"
subprocess.call(cmd, shell = True)


sample_list = []
f_in = open(in_path)
for line in f_in.readlines():
    if line.startswith("#CHROM"):
        columns = line.split()
        for i in range(9, len(columns)):
            sample_list.append(columns[i])
        break
f_in.close()

f_out = open("run.sh", "w")
f_out.write("#!/bin/bash\n\n")

for i in range(0, len(sample_list)):
    for j in range(0, len(sample_list)):
        if i != j:
            cmd = "./vrf50SoGV.py {0} ./output/{1}_{2}_vrf50.txt {1} {2} On\n".format(in_path, sample_list[i], sample_list[j])
            f_out.write(cmd + "\n")
f_out.close()
