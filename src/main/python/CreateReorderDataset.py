import numpy as np

a = []
with open("DupliTorqueVoltage.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    for line in lines[1:]:
        a.append(float(line.strip()))

a = np.array(a)

# # 1. random
a_shuffled = np.random.permutation(a)
np.savetxt("DupliTorqueVoltage_random.txt", a_shuffled, fmt="%.6f")

# 2. sorted
a_sorted = np.sort(a)
np.savetxt("DupliTorqueVoltage_sort.txt", a_sorted, fmt="%.6f")

# 3. reordered

step = int(np.sqrt(len(a_sorted)))
i_reordered = [i for i in range(step)]
np.random.shuffle(i_reordered)
a_reordered = []
for i in range(step):
    count = 0
    real_i = i_reordered[i]
    for j in range(real_i, len(a_sorted), step):
        count += 1
        a_reordered.append(a_sorted[j])
        k = np.random.randint(0, count)
        a_reordered[-1], a_reordered[-1 - k] = a_reordered[-1 - k], a_reordered[-1]

a_reordered = np.array(a_reordered)
np.savetxt("DupliTorqueVoltage_reordered.txt", a_reordered, fmt="%.6f")
