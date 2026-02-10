# Manual Run Instructions (Python 3.14 Compatible)

If the automated scripts don't work, follow these manual steps:

## Step 1: Copy the Simulation File

```bash
# Go to your NS-3 directory
cd ~/ns-allinone-3.41/ns-3.41

# Create directory for our simulation
mkdir -p scratch/vanet-incident-detection

# Copy the C++ file (adjust path to where you downloaded it)
cp ~/Downloads/vanet-incident-detection2/vanet-incident-detection.cc scratch/vanet-incident-detection/
```

## Step 2: Configure NS-3 (First Time Only)

```bash
# Still in ~/ns-allinone-3.41/ns-3.41

# Option A: Try with CMake directly
cmake -S . -B cmake-cache -DNS3_EXAMPLES=ON -DNS3_TESTS=ON

# If Option A fails, try Option B
# Option B: Use python3.12 if you have it
python3.12 ns3 configure --enable-examples
```

## Step 3: Build the Simulation

```bash
# Option A: Build with CMake
cmake --build cmake-cache -j8

# If Option A fails, try Option B
# Option B: Use python3.12
python3.12 ns3 build
```

## Step 4: Run the Simulation

```bash
# Find the compiled binary
ls -la build/scratch/ | grep vanet
ls -la cmake-cache/scratch/ | grep vanet

# Run it directly (adjust path based on what you found above)
./build/scratch/ns3.41-vanet-incident-detection-default

# OR if binary is in cmake-cache
./cmake-cache/scratch/ns3.41-vanet-incident-detection-default
```

## Alternative: Install Python 3.12

If you want to avoid all these issues:

```bash
# Install Python 3.12 via Homebrew
brew install python@3.12

# Then use it for NS-3 commands
python3.12 ~/ns-allinone-3.41/ns-3.41/ns3 configure --enable-examples
python3.12 ~/ns-allinone-3.41/ns-3.41/ns3 build
python3.12 ~/ns-allinone-3.41/ns-3.41/ns3 run scratch/vanet-incident-detection/vanet-incident-detection
```

## Quick Command Summary

```bash
# All in one go (copy-paste this entire block):
cd ~/ns-allinone-3.41/ns-3.41
mkdir -p scratch/vanet-incident-detection
cp ~/Downloads/vanet-incident-detection2/vanet-incident-detection.cc scratch/vanet-incident-detection/
cmake -S . -B cmake-cache -DNS3_EXAMPLES=ON -DNS3_TESTS=ON
cmake --build cmake-cache -j8
./cmake-cache/scratch/ns3.41-vanet-incident-detection-default
```

## Expected Output

When it runs successfully, you'll see:

```
╔════════════════════════════════════════════════════════╗
║   VANET INCIDENT DETECTION & MALICIOUS NODE FINDER    ║
╚════════════════════════════════════════════════════════╝

Simulation Configuration:
  • Total Vehicles: 30
  • Malicious Nodes: 9 (30%)
  
Malicious nodes (Ground Truth): Node-3 Node-7 Node-12...

🚧 Real Incident at position (200, 50)
📢 Node-7 (FAKE) reports incident at (654, 78) - LYING!
🚨 ALERT: Node-7 IDENTIFIED AS MALICIOUS!
...
```

## Animation File

After running, you'll find `vanet-animation.xml` in the NS-3 directory:

```bash
# Find NetAnim
cd ~/ns-allinone-3.41/netanim-3.109

# Open NetAnim and load the XML file
./NetAnim
# Then: File -> Open XML -> ~/ns-allinone-3.41/ns-3.41/vanet-animation.xml
```

## Troubleshooting

**"CMakeCache.txt not found"**
→ Run the configure step first: `cmake -S . -B cmake-cache -DNS3_EXAMPLES=ON`

**"ns3.41-vanet-incident-detection-default not found"**
→ Check both `build/scratch/` and `cmake-cache/scratch/` directories

**"No such file or directory"**
→ Make sure you're in the correct NS-3 directory: `cd ~/ns-allinone-3.41/ns-3.41`

**Python errors**
→ Use CMake directly instead of the ns3 wrapper
