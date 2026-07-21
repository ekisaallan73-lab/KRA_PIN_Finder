import os

folder = "Case_Files"

for filename in os.listdir(folder):

    if filename.endswith(".txt"):

        path = os.path.join(folder, filename)

        with open(path, "r") as file:
            text = file.read()

        if "A123456789B" in text:
            print(f"KRA PIN found in: {filename}")