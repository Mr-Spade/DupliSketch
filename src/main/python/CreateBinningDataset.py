import numpy as np

a = []
with open("DupliTorqueVoltage.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
for line in lines[1:]:
    a.append(float(line.strip()))

a = np.array(a)
bin_count = 2**14
for i in range(10):
    bin_length = 512 / bin_count
    a_binned = np.floor(a / bin_length)
    with open(f"DupliTorqueVoltage_binned_{bin_count}.txt", "w", encoding="utf-8") as f:
        f.write("Voltage_bin\n")
        for val in a_binned:
            f.write(f"{int(val)}\n")
    bin_count *= 2