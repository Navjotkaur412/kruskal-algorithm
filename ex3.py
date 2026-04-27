import matplotlib.pyplot as plt
V = 4
edges = [
    (0, 1, 10),
    (0, 2, 6),
    (0, 3, 5),
    (1, 3, 15),
    (2, 3, 4)
]

edges.sort(key=lambda x: x[2])
parent = list(range(V))

def find(x):
    while parent[x] != x:
        x = parent[x]
    return x

mst_cost = 0
count = 0
mst_edges = []

print("Minimum Spanning Tree")
print("Source\t Destination\t Weight \n")

# Kruskal Algorithm
for u, v, w in edges:
    root_u = find(u)
    root_v = find(v)
 
    if root_u != root_v:
        print(f"{u}\t {v}\t {w}")
        mst_cost += w
        parent[root_u] = root_v
        mst_edges.append((u, v, w))   
        count += 1

    if count == V - 1:
        break


print("\nTotal Minimum Cost =", mst_cost)

pos = {
    0: (0, 1),
    1: (1, 2),
    2: (1, 0),
    3: (2, 1)
}

plt.figure(figsize=(6, 6))

for u, v, w in mst_edges:
    plt.plot([pos[u][0], pos[v][0]],
             [pos[u][1], pos[v][1]],
             linewidth=2)
    plt.text((pos[u][0]+pos[v][0])/2,
             (pos[u][1]+pos[v][1])/2,
             str(w))

for v in pos:
    plt.scatter(pos[v][0], pos[v][1], s=100)
    plt.text(pos[v][0]+0.05, pos[v][1]+0.05,
             f"V{v}", fontsize=12)

plt.title("Minimum Spanning Tree using Kruskal's Algorithm")
plt.axis("off")
plt.show()