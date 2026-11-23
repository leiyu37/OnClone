library(ggplot2)

obj <- read.table("./max.txt", header = FALSE)

pdf("max.pdf", width = 5, height = 5)
ggplot(obj, aes(V2)) +
  geom_density() +
  theme_classic() +
  xlab("Count") +
  ylab("Number of samples")
dev.off()
