with open("build.log") as file:
    for line in file:
        if "error" in line.lower():
            print(line.strip())