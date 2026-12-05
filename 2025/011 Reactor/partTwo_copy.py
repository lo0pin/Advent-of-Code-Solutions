from input import data

machines = data.splitlines()
machineDic = {}

for i in machines: 
    left = i[0:i.index(":")]
    right = i[i.index(":")+2:].strip().split(" ")
    machineDic[left] = right


start, ziel = "svr", "out"

"""ways = {}
deledam = set()

def add_to_key(stri):
    if stri in deledam:
        return
    deledam.add(stri)
    if stri == "out":
        return
    for i in machineDic[stri]:
        if ways.get(i, 0) == 0:
            ways[i] = 1
        else: 
            ways[i] += 1


stack = ["fft"]
while stack:
    current = stack.pop(0)
    if current == "out":
        break
    for j in machineDic[current]:
        add_to_key(j)
        stack.append(j)

print(sum(ways.values()))

for i in ["fft", "dac", "out"]:

    try:
        print(i ,ways[i], end="\t")
    except:
        None"""

def find_ancestors(stri):
    list_keys =[]
    for k,v in machineDic.items():
        if stri in v:
            list_keys.append(k)
    return list_keys

#print(find_ancestors("fft"))

count = 0
stack= ["fft"]
while stack:
    count += 1
    
    current = stack.pop(0)
    if current == "svr":
        break
    if "svr" in find_ancestors(current):
        break
    for i in find_ancestors(current):
        if i not in stack:
            stack.append(i)
    #stack.extend(find_ancestors(current))
    #stack=list(set(stack))
    print(stack)
    print(len(stack))
    
print(count)

#print(ways)