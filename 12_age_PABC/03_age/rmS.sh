#!/bin/bash


vcftools --vcf xxx/08_mac1.recode.vcf --max-missing 1.0 --recode-INFO-all --recode --out 03_noMissing

chmod 700 notAllHet_pos.py
./notAllHet_pos.py

vcftools --vcf ./03_noMissing.recode.vcf  \
--positions  notAllHet_pos.txt \
--recode \
--recode-INFO-all \
--out 04_targetSNP
