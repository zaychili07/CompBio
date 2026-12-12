# dont do this this is the original code
'''
given a string of FASTA DNA strings find the one with the higest GC content

  with open (".") as f:
      f.read().split(">") #separates each DNA string by its ">" symbol
  l = {} #provides the list
  gcc = {"G", "C"} #isolates the G and C

  for range in base (gcc, l):
      total = (gcc / l) * 100  #computes the percentage
      if total == l: #if its the whole list
          print (total) # total will be displayed
      else:
          print("check your code again") # or just try again
'''


# given a string of FASTA DNA strings find the one with the higest GC content

with open ("rosalind_gc.txt") as f:
   records = f.read().split(">")[1:] #separates each DNA string by its ">" symbol

best_name = "" #names the best record so far
best_gc = -1  # so the GC % doesnt start below 0

for record in records:     #for item in collection (remember the for loop so its easier)
    lines  = record.strip().split("\n")     # cuts the records into lines
    name = lines[0]     #line starts at name eg. rosaline_4855885
    seq = "".join(lines [1:])
    gc = (seq.count("G") + seq.count("C")) / len(seq) * 100     # GC percentage

    if gc > best_gc:
        best_gc = gc
        best_name = name

print(best_name)
print(best_gc)