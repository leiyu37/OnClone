#!/bin/bash
conda activate minimap2

minimap2 -R "@RG\tID:pabc\tSM:pabc\tPL:ONP\tLB:pabc\tPU:unit" -t 16 -ax map-ont xxx/primary.fa xxx/pabc_ONTl7k.fastq.gz >./pabc.sam

conda activate samtools

samtools view -Sb ./pabc.sam >./pabc.bam
rm ./pabc.sam
samtools sort ./pabc.bam >./pabc_sort.bam
samtools index ./pabc_sort.bam
samtools flagstat ./pabc_sort.bam >pabc_Sstat.txt
rm ./pabc.bam
