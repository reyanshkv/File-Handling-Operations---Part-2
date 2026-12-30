outputFile = open('UpdatedFile.txt', 'w')

inputFile = open('ReapeatedFile.txt', 'r')

lines_seen_so_far = set()
print("Eleminating dublicate lines...")

for line in inputFile:
    if line not in lines_seen_so_far:
        outputFile.write(line)
        lines_seen_so_far.add(line)

inputFile.close()
outputFile.close()