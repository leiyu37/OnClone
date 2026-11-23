#!/bin/bash


xxx/gatk-4.6.2.0/gatk --java-options "-Xmx110G" CombineGVCFs -R xxx/primary.fa \
--variant xxx/00_haps/ON01.g.vcf.gz \
--variant xxx/00_haps/ON08.g.vcf.gz \
--variant xxx/00_haps/ON02.g.vcf.gz \
--variant xxx/00_haps/ON09.g.vcf.gz \
--variant xxx/00_haps/ON03.g.vcf.gz \
--variant xxx/00_haps/ON10.g.vcf.gz \
--variant xxx/00_haps/ON04.g.vcf.gz \
--variant xxx/00_haps/ON11.g.vcf.gz \
--variant xxx/00_haps/ON05.g.vcf.gz \
--variant xxx/00_haps/ON12.g.vcf.gz \
--variant xxx/00_haps/ON06.g.vcf.gz \
--variant xxx/00_haps/ON13.g.vcf.gz \
--variant xxx/00_haps/ON07.g.vcf.gz \
--variant xxx/00_haps/ON14.g.vcf.gz \
-O 01_merge.g.vcf.gz 2>err.txt

xxx/gatk-4.6.2.0/gatk --java-options "-Xmx80G" GenotypeGVCFs -R xxx/primary.fa -V ./01_merge.g.vcf.gz -O ./02_raw.vcf.gz

xxx/gatk-4.6.2.0/gatk --java-options "-Xmx96G" VariantsToTable \
-R xxx/primary.fa \
-V ./02_raw.vcf.gz \
-O ./01_Rtable.txt \
-F CHROM -F POS -F FILTER -F QD -F MQ -F FS -F SOR -F MQRankSum -F ReadPosRankSum -F DP

chmod 700 RtablePlots.r
./RtablePlots.r
