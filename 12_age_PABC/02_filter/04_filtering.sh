#!/bin/bash

xxx/gatk-4.6.2.0/gatk --java-options "-Xmx96G" VariantFiltration \
-R xxx/primary.fa \
-V xxx/02_raw.vcf.gz \
-O 03_markfilter.vcf.gz \
--filter-expression "QD < 13.0" \
--filter-name "QD_S"

xxx/gatk-4.6.2.0/gatk --java-options "-Xmx96G" SelectVariants \
-R xxx/primary.fa \
-V 03_markfilter.vcf.gz \
-O 04_rmfilter.vcf.gz \
--exclude-filtered true

xxx/gatk-4.6.2.0/gatk --java-options "-Xmx96G" SelectVariants \
-R xxx/primary.fa \
-V 04_rmfilter.vcf.gz \
-O 06_snp.vcf \
--select-type-to-include SNP

vcftools --vcf ./06_snp.vcf --min-alleles 2 --max-alleles 2 --minGQ 30 --recode-INFO-all --recode --out 07_HQSNP

vcftools --vcf ./07_HQSNP.recode.vcf \
--mac 1 \
--recode \
--recode-INFO-all \
--out 08_mac1

echo "Done!"
