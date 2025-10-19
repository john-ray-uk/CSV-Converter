import csv
"""

~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
                       LUSU to Substack CSV converter!
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

  This code is all (except the stolen bit at the end) written by me, John Ray!

   It's not the best CSV converter code, because it's my first ever attempt at
    writing any code that involves CSVs in any way at all. So go easy on me.

    To use, rename the Substack CSV as "substack.csv" and the LUSU CSV as, you
  guessed it, "lusu.csv". Put them in the same directory as this .py file, and
  then run it. Then, you can stretch out and relax for like half a second until 
  it creates an output file called, and I chose a really imaginative name here,
"output.csv". You can then copy and paste this into Substack to add new entries.

Incredibly, I used no AI in any of this code! Not so incredibly, it took me two 
hours to do, involves writing, reading, and then re-writing the output.csv file, 
and features data being converted from a dictionary, to a list, to a set, back 
into a list, twice (once for each file). If that's not proof that I created this
      code rather than AI, then I don't know what is. Anyway, enjoy! :)

                             - John Ray, 2025

"""

# Creates a dictionary holding the "old" emails of current subscribers
inputold = [{}]
with open('substack.csv', 'r') as file:
    csvreader = csv.reader(file)
    for row in csvreader:
        inputold.append(row) # Reads the file, appends the data to a dictionary
# Appends all the dictionary data into a list called "emailold"
emailold = [] 
sizeold = int(len(inputold)) - 1
# This list MUST be as long as the number of entries (we don't want repeats)
x = int(2) # 1st term is a title, so we start with the 2nd term.
while (x <= sizeold):
    emailold.append(inputold[x][0]) # Email data in 1st column in Substack file.
    x = x+1
# Same process repeated for the LUSU file of subscribers-to-be. 
inputnew = [{}]
with open('lusu.csv', 'r') as file:
    csvreader = csv.reader(file)
    for row in csvreader:
        inputnew.append(row)
emailnew = []
sizenew = int(len(inputnew)) - 1
y = int(2) # Same as earlier: the 1st term is a title, so we start with the 2nd term.
while (y <= sizenew):
    emailnew.append(inputnew[y][1]) # Email data in 2nd column in LUSU file.
    y = y+1
# Converts these email lists into sets, so that the old emails can be subtracted.
old = set(emailold)
new = set(emailnew)
setoutput = new - old
# Then reconverts that back into a list.
output = list(setoutput)
# Counts the number of entries.
number = 0
for entry in output:
    number +=1
# Print commands for debugging / general info
print("")
print("Emails input into file: ", output)
print("")
print("Number of new entries: ", number)
print("")
print("This number should equal to LUSU members - Substack Members, but in reality, it differs slightly")
print("due to people being both paid and free members, and us also subscribing via personal (non-LUSU) emails.")
with open('output.csv', 'w') as file:
    writer = csv.writer(file, delimiter="'")
    writer.writerow([output])

# I stole this final bit of code, as I couldn't figure out how to replace certain characters.
# Don't judge me okay, I did the rest on my own.

# Creates another list, fills this with data from the "output.csv" file
lines = []
with open('output.csv', 'r') as input:
    lines = input.readlines()

conversion = """""]['""" # Removes " ' and [] from the .csv file. The full string is in """ ... """ format.
newtext = '' # Replaces those characters with nothing.
outputLines = [] # Creates another list, which is filled in a for loop to do so.
for line in lines:
    temp = line[:]
    for c in conversion:
        temp = temp.replace(c, newtext)
    outputLines.append(temp)
# Finally rewrites the file with those characters removed.
with open('output.csv', 'w') as output:
    for line in outputLines:
        output.write(line)