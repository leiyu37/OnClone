#!/bin/bash

zcat xxx/01_pabc.fq.gz | NanoFilt -l 7000 | gzip >./pabc_ONTl7k.fastq.gz

xxx/hifiasm-0.25.0/hifiasm -o pabc.asm --ont -t 30 ./pabc_ONTl7k.fastq.gz 2>log.txt
