#!/usr/bin/env Rscript
library(ggplot2)
library(scales)

obj <- read.table("./00_baseCount.txt", header = TRUE)

pdf("VRFhistogram.pdf", width = 5, height = 5)
ggplot(obj, aes(RRF)) +
  geom_histogram(binwidth = 0.02) +
  geom_vline(xintercept = 0.5, linetype = "dashed") +
  theme_classic() +
  scale_x_continuous(breaks = c(0, 0.50, 1)) +
  xlab("Read Frequency for the Reference Allele") +
  ylab("Number of the SNP Loci") +
  scale_y_continuous(labels = comma)
dev.off()
