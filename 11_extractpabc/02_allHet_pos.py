#!/usr/bin/env python3

vcf_path = "./03_noMissing.recode.vcf"

f_out = open("allHet_pos.txt", "w")

f_in = open(vcf_path)
for line in f_in.readlines():
    if not line.startswith("#"):
        columns = line.split()
        n_het = 0
        columns = line.split()
        for i in range(9, len(columns)):
            geno = columns[i][0] + columns[i][2]
            if geno == "01" or geno == "10":
                n_het += 1
        if n_het == 8:
            f_out.write("{}\t{}\t{}\t{}\n".format(columns[0], columns[1], columns[3], columns[4]))

f_in.close()

f_out.close()
