#!/usr/bin/env python3
import numpy as np
# Note
# using the minimal euclidean distance to chose the frames which are having lowest distance tolerance from both RC1 and RC2 values for a 2D umbrella sampling

rc1 = np.loadtxt("/mnt/amd-node1/CymA/neutral/15x15_US/RC1_.dat")[:,1]  
rc2 = np.loadtxt("/mnt/amd-node1/CymA/neutral/15x15_US/RC2_Z.dat")[:,1]
incs = np.loadtxt("/mnt/amd-node1/CymA/neutral/15x15_US/increment.dat") 
out_file    = "umbrella_frames_1.dat"
usecols = 1

# load RC1 and RC2 files
raw1 = np.loadtxt(RC1_file)
raw2 = np.loadtxt(RC2_file)
rc1 = raw1[:, usecols] if raw1.ndim == 2 else raw1
rc2 = raw2[:, usecols] if raw2.ndim == 2 else raw2

if rc1.shape != rc2.shape:
    raise RuntimeError("RC1 and RC2 must have the same number of frames")

incs = np.loadtxt(increment_file)
if incs.ndim != 2 or incs.shape[1] != 2:
    raise RuntimeError("increment.dat must have exactly two columns")

# for each (g1,g2), pick the frame with minimal Euclidean distance
win_frames = []
for g1, g2 in incs:
    d = np.sqrt((rc1 - g1)**2 + (rc2 - g2)**2)
    i_min = int(np.argmin(d))
    win_frames.append((g1, g2, i_min))

# save the output file
with open(out_file, "w") as f:
    f.write("#RC1\t#RC2\tframe_index\n")
    for g1, g2, frm in win_frames:
        f.write(f"{g1:+.2f}\t{g2:+.2f}\t{frm}\n")

print(f"Saved {len(win_frames)} window frames to '{out_file}'")
