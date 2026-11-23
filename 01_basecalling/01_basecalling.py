#!/usr/bin/env python3
import os
import subprocess

cwd = os.getcwd()

n = 0

f_in = open("pod5_paths.txt")

for line in f_in.readlines():
    n += 1
    
    pod5_path = line.strip()

    bash_name = "{}_basecalling.sh".format(n)
    f_bash = open(bash_name, "w")
    f_bash.write("#!/bin/bash\n")
    
    f_bash.write("cd {}\n\n".format(cwd))
    f_bash.write("export OMP_NUM_THREADS=8\n\n")

    cmd = "rm -r fastq_{}".format(n)
    f_bash.write(cmd + "\n")

    cmd = "mkdir fastq_{}".format(n)
    f_bash.write(cmd + "\n")

    f_bash.write("cd fastq_{}\n\n".format(n))


    f_bash.write("xxx/dorado-1.0.0-linux-x64/bin/dorado basecaller --output-dir {}/fastq_{} --min-qscore 10 --no-trim --emit-fastq xxx/dna_r10.4.1_e8.2_400bps_supv5.2.0 {}\n".format(cwd, n, pod5_path))

    f_bash.write("jobinfo\n")

    f_bash.close()

    cmd = "sbatch {}_basecalling.sh".format(n)
    #subprocess.call(cmd, shell=True)

f_in.close()
