start = int(input("Starting number: "))
end = int(input("Ending number: "))
word = input("Word/string: ")
filename = input("Output filename: ")

with open(filename, "w", encoding="utf-8") as f:
    for number in range(start, end + 1):
        f.write(f"{word}{number}\n")

print(f"Done! Saved to {filename}")
