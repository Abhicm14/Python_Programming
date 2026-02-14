A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}

# Join A and B
print("Union:", A.union(B))

# Find A intersection B
print("Intersection:", A.intersection(B))

# Is A subset of B
print("A subset of B:", A.issubset(B))

# Are A and B disjoint sets
print("Disjoint:", A.isdisjoint(B))

# Symmetric difference (before update!)
print("Symmetric Difference:", A.symmetric_difference(B))

# Join A with B and B with A
A.update(B)
B.update(A)
print("A after update:", A)
print("B after update:", B)

# Delete the sets completely
del A 
del B