sample_notes = [
    "IMPORTANT: Complete Python homework\n",
    "TODO: Revise file handling components\n",
    "NOTE: read(n) previews characters\n",
    "IMPORTANT: Sumbit assignment today\n",
    "SKIP: This line is not needed\n",
    "NOTE: readlines() stores lines in a list\n",
    "TODO: Practice loops with files\n"
]

file = open("class-notes.txt", "w")
file.writelines(sample_notes)
file.close()

print("Sample file 'class-notes.txt' created successfully")

print("PART 1: Preview notes with read(n)")

file = open("class-notes.txt", "r")
preview = file.read(40)
file.close()

print("First 40 Characters:")
print(preview)

print("PART 2: Read all lines with readlines()")

file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()

print("Total lines in file:", len(lines))

for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())

print("PART 3: Loop through file line by line")

file = open("class-notes.txt", "r")
for line in file:
    print("Reading: ", line.strip())
file.close()

print("PART 4: Filter lines with conditions")

file = open("class-notes.txt", "r")
for line in file:
    if line.startswith("SKIP"):
        print("Skipped: ", line.strip())
    else:
        print("Kept: ", line.strip())
file.close()

print("PART 5: Copy selected lines to a new file")

file = open("class-notes.txt", "r")
lines = file.readlines()
file.close()

output_file = open("organized-notes.txt", "w")
for line in lines:
    if line.startswith("IMPORTANT") or line.startswith("TODO"):
        output_file.write(line)
output_file.close()

print("Selected lines copied to 'organized-notes.txt'.")

print("Organized notes:")

file = open("organized-notes.txt", "r")
for line in file:
    print(line.strip())
file.close()