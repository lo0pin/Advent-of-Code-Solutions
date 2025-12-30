from input import data

list_of_lines = data.splitlines()
result = 0

for line in list_of_lines:
    zehner_max_value = 0
    einer_max_value  = 0
    maxi = max(line)
    idx = line.index(str(maxi))

    if idx < len(line):
        zehner_max_value = maxi 

    einer_max_value = max(line[idx+1:])



    result += (int(zehner_max_value)*10 + int(einer_max_value))

print (result)
