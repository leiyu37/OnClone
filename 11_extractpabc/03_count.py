#!/usr/bin/env python3
import pysam
import sys
from Bio import SeqIO

path = "./allHet_pos.txt"
out_path = "./00_baseCount.txt"


f_in = open(path)
f_out = open(out_path, "w")

f_out.write("Chr\tPos\tREF\tALT\tN_A\tN_C\tN_G\tN_T\tN\tRRF\tVRF\n")
for line in f_in.readlines():
    ref = line.split()[2].upper()
    alt = line.split()[3].upper()

    chr = line.split()[0]
    i = int(line.split()[1]) - 1

    s = "{}\t{}\t{}\t{}".format(chr, i+1, ref, alt)

    samfile = pysam.AlignmentFile("xxx/pabc_sort.bam", "rb")

    n_a = int(samfile.count_coverage(start = i, stop = i + 1, contig = chr, quality_threshold=0)[0][0])
    n_c = int(samfile.count_coverage(start = i, stop = i + 1, contig = chr, quality_threshold=0)[1][0])
    n_g = int(samfile.count_coverage(start = i, stop = i + 1, contig = chr, quality_threshold=0)[2][0])
    n_t = int(samfile.count_coverage(start = i, stop = i + 1, contig = chr, quality_threshold=0)[3][0])

    n_n = n_a + n_c + n_g + n_t
    n_base_count_dict = {"A": n_a, "C": n_c, "G": n_g, "T": n_t}

    if n_n > 0:
        n_vrf = n_base_count_dict[alt]/n_n
        n_rrf = n_base_count_dict[ref]/n_n
    else:
        n_rrf = 0.0
        n_vrf = 0.0

    s += "\t{}\t{}\t{}\t{}\t{}\t{}\t{}\n".format(n_a, n_c, n_g, n_t, n_n, n_rrf, n_vrf)

    f_out.write(s)

f_in.close()
f_out.close()
