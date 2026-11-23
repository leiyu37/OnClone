
cat ./output/*_vrf50.txt | awk 'NR == 1' >header.txt

cat ./output/*_vrf50.txt | awk '!/^Normal/' >contents.txt

cat header.txt contents.txt >00_combine.txt

