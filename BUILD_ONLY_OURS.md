# Build ONLY Our Simulation (Ignore Other Scratch Projects)

The error is from another project in your scratch directory (`vanet-project`). 
We need to build ONLY our simulation.

## Solution 1: Build Just Our Simulation File Directly

```bash
cd ~/ns-allinone-3.41/ns-3.41

# Compile ONLY our simulation file directly
g++ -o vanet-sim \
  -std=c++20 \
  -I./build/include \
  -I/opt/homebrew/include \
  -L./build/lib \
  scratch/vanet-incident-detection/vanet-incident-detection.cc \
  -lns3.41-core-default \
  -lns3.41-network-default \
  -lns3.41-mobility-default \
  -lns3.41-wifi-default \
  -lns3.41-internet-default \
  -lns3.41-applications-default \
  -lns3.41-netanim-default \
  -lns3.41-wave-default

# Run it
./vanet-sim
```

## Solution 2: Remove the Problematic Project Temporarily

```bash
cd ~/ns-allinone-3.41/ns-3.41

# Move the broken project out of the way
mv scratch/vanet-project scratch-backup/vanet-project

# Now build everything (will skip the broken one)
rm -rf cmake-cache
cmake -S . -B cmake-cache -DNS3_EXAMPLES=ON -DNS3_TESTS=OFF
cmake --build cmake-cache -j8

# Run our simulation
./cmake-cache/scratch/ns3.41-vanet-incident-detection-default

# (Optional) Move the other project back later
# mv scratch-backup/vanet-project scratch/vanet-project
```

## Solution 3: Use CMake to Build Only Our Target

```bash
cd ~/ns-allinone-3.41/ns-3.41

# Build only our specific simulation
cmake --build cmake-cache --target ns3.41-vanet-incident-detection-default

# Run it
./cmake-cache/scratch/ns3.41-vanet-incident-detection-default
```

## EASIEST: One-Line Command

```bash
cd ~/ns-allinone-3.41/ns-3.41 && mkdir -p scratch-backup && mv scratch/vanet-project scratch-backup/ 2>/dev/null; cmake --build cmake-cache --target ns3.41-vanet-incident-detection-default && ./cmake-cache/scratch/ns3.41-vanet-incident-detection-default
```

This will:
1. Move the broken project out of the way
2. Build ONLY our simulation
3. Run it immediately

---

**Try Solution 2 (removing the other project) - it's the cleanest!**
