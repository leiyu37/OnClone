#!/bin/bash


conda activate vcftools

vcftools --vcf xxx/09_noMissing.recode.vcf \
--recode \
--recode-INFO-all \
--out 01_rmS \
--keep ./pabc_list.txt

vcftools --vcf ./01_rmS.recode.vcf \
--mac 1 \
--recode \
--recode-INFO-all \
--out 02_mac1

vcftools --vcf ./02_mac1.recode.vcf --max-missing 1.0 --recode-INFO-all --recode --out 03_noMissing

echo "Done!"
