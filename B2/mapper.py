import sys#to read input terminal

for line in sys.stdin:#read input line by line
    parts = line.strip().split()#renoves extraspaces  #split line into words

    if len(parts) >= 3:#check if line has 3 words
        print(parts[2] + "\t1")#print 3 word tab number1