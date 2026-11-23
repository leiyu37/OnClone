#!/bin/bash

xxx/gatk-4.6.2.0/gatk --java-options "-Xmx96G" VariantFiltration \
-R xxx/primary.fa \
-V xxx/02_raw.vcf.gz \
-O 03_markfilter.vcf.gz \
--filter-expression "QD < 13.0" \
--filter-name "QD_S" \
--filter-expression "FS > 60.0" \
--filter-name "FS_L" \
--filter-expression "SOR > 3.0" \
--filter-name "SOR_L" \
--filter-expression "MQ < 40.0" \
--filter-name "MQ_L" \
--filter-expression "MQRankSum > 2.5" \
--filter-name "MQRankSum_L" \
--filter-expression "MQRankSum < -2.5" \
--filter-name "MQRankSum_S" \
--filter-expression "ReadPosRankSum > 2.5" \
--filter-name "ReadPosRankSum_L" \
--filter-expression "ReadPosRankSum < -2.5" \
--filter-name "ReadPosRankSum_S" \
--filter-expression "DP > 2562.27" \
--filter-name "DP_L"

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

conda activate vcftools

vcftools --vcf ./06_snp.vcf --min-alleles 2 --max-alleles 2 --minGQ 30 --minDP 10 --recode-INFO-all --recode --out 07_HQSNP

vcftools --vcf ./07_HQSNP.recode.vcf \
--mac 1 \
--recode \
--recode-INFO-all \
--out 08_mac1

vcftools --vcf ./08_mac1.recode.vcf --max-missing 1.0 --recode-INFO-all --recode --out 09_noMissing

echo "Done!"
