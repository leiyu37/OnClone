#!/usr/bin/env python3
import subprocess
import os
temp = os.getcwd()

cmd = "rm -r ./00_haps"
subprocess.call(cmd, shell = True)

cmd = "mkdir ./00_haps"
subprocess.call(cmd, shell = True)

in_path = "fq_list.txt"
refFolder_path = "xxx/24_indexGenome"
ref_path = "xxx/primary.fa"
ref_code = "On"

dataid_paths_dict = {}

f_in = open(in_path)
for line in f_in.readlines():
    dataid = line.split("/")[-1].split("_bbduk")[0]
    if dataid in dataid_paths_dict.keys():
        dataid_paths_dict[dataid].append(line.strip())
    else:
        dataid_paths_dict[dataid] = []
        dataid_paths_dict[dataid].append(line.strip())
f_in.close()

f_in = open(in_path)

for sample in dataid_paths_dict.keys():

    f_bash = open("{}.sh".format(sample), "w")
    f_bash.write("#!/bin/bash\n\n")
    
    f_bash.write("cd {}\n".format(refFolder_path))

    cmd = "xxx/bwa-0.7.19/bwa mem -R \"@RG\\tID:{0}\\tSM:{0}\\tPL:illumina\\tLB:lib\\tPU:unit\" -t 10 -M {2} {3} {4} >{1}/00_haps/{0}.sam\n".format(sample, temp, ref_code, dataid_paths_dict[sample][0], dataid_paths_dict[sample][1])

    f_bash.write(cmd)

    f_bash.write("cd {}/00_haps\n".format(temp))

    f_bash.write("conda activate samtools\n")

    cmd = "samtools view -Sb ./{0}.sam >./{0}.bam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "rm ./{0}.sam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "samtools sort ./{0}.bam >./{0}_sort.bam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "samtools index ./{}_sort.bam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "samtools flagstat ./{0}_sort.bam >{0}_Sstat.txt".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "rm ./{0}.bam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "xxx/gatk4620/gatk-4.6.2.0/gatk --java-options \"-Xmx90G\" MarkDuplicates -I ./{0}_sort.bam -O ./{0}_markdup.bam -M ./{0}_metrics.txt -MAX_FILE_HANDLES 1000 --REMOVE_DUPLICATES true".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "rm ./{0}_sort.bam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "rm ./{0}_sort.bam.bai".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "samtools view -q 20 -f 0x2 -b ./{0}_markdup.bam >./{0}_Qfiltered.bam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "rm ./{0}_markdup.bam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "samtools index ./{}_Qfiltered.bam".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "samtools flagstat ./{0}_Qfiltered.bam >{0}_Qstat.txt".format(sample)
    f_bash.write(cmd + "\n")

    cmd = "xxx/gatk-4.6.2.0/gatk --java-options \"-Xmx80G\" HaplotypeCaller -R {1} -I ./{0}_Qfiltered.bam -O ./{0}.g.vcf.gz -ERC GVCF".format(sample, ref_path)
    f_bash.write(cmd + "\n")
    
    f_bash.close()

f_in.close()
