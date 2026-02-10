# Quick Reference & Troubleshooting

## 🚀 Quick Start Commands

### Single Command Run
```bash
python3 run_simulation.py
```

### Manual Run (if Python script fails)
```bash
# 1. Find your NS-3 directory
cd ~/ns-allinone-3.41/ns-3.41  # Adjust version as needed

# 2. Copy simulation
cp /path/to/vanet-incident-detection.cc scratch/

# 3. Build
./ns3 build

# 4. Run
./ns3 run scratch/vanet-incident-detection
```

### Just Compile (for testing)
```bash
cd ~/ns-allinone-3.41/ns-3.41
./ns3 configure --enable-examples
./ns3 build
```

## 🔧 Common Issues & Fixes

### Issue 1: "NS-3 not found"
**Symptoms**: Script can't find NS-3 installation
**Fix**:
```bash
# Find NS-3 manually
find ~ -name "ns3" -type f 2>/dev/null

# If found, export path
export NS3_PATH="/path/to/ns-3.41"

# Or edit run_simulation.py and add your path
```

### Issue 2: Compilation Errors
**Symptoms**: Build fails with C++ errors
**Fix**:
```bash
# Make sure all dependencies installed
brew install cmake boost gsl qt@5  # macOS
# OR
sudo apt install cmake libboost-all-dev libgsl-dev qt5-default  # Linux

# Clean build
./ns3 clean
./ns3 configure --enable-examples
./ns3 build
```

### Issue 3: "No module named 'ns3'"
**Symptoms**: Python import error
**Fix**: 
This is EXPECTED! We use compiled C++ simulation, not Python bindings. Just run:
```bash
./ns3 run scratch/vanet-incident-detection
```

### Issue 4: NetAnim won't open
**Symptoms**: Animation file created but can't view
**Fix**:
```bash
# Find NetAnim
find ~/ns-allinone-* -name "NetAnim" 2>/dev/null

# Run it
cd ~/ns-allinone-3.41/netanim-3.109
./NetAnim

# Then: File -> Open XML -> vanet-animation.xml
```

### Issue 5: Permission Denied
**Symptoms**: Can't execute scripts
**Fix**:
```bash
chmod +x run_simulation.py
chmod +x setup_mac.sh
```

### Issue 6: Python Version Error
**Symptoms**: "Python 3.x required"
**Fix**:
```bash
# Check version
python3 --version  # Should be 3.7+

# Always use python3, not python
python3 run_simulation.py
```

### Issue 7: Slow Compilation
**Symptoms**: Build takes 30+ minutes
**Fix**:
```bash
# Use parallel compilation
./ns3 build -j4  # Use 4 cores

# Or specify job count
./ns3 build -j$(nproc)  # Use all cores
```

### Issue 8: No Output Shown
**Symptoms**: Simulation runs but no console output
**Fix**:
Enable logging:
```bash
export NS_LOG="VanetIncidentDetection=level_all"
./ns3 run scratch/vanet-incident-detection
```

### Issue 9: Visualization Looks Wrong
**Symptoms**: Nodes not moving, or weird display
**Fix**:
```bash
# In NetAnim:
# 1. Click "Simulate" button
# 2. Adjust simulation speed slider
# 3. Check "Show packet meta-data"
# 4. Zoom in/out with mouse wheel
```

### Issue 10: "Waf: command not found"
**Symptoms**: Old NS-3 version uses waf instead of ns3
**Fix**:
```bash
# Use waf commands instead
./waf configure --enable-examples
./waf build
./waf --run scratch/vanet-incident-detection
```

## 📝 File Locations Cheat Sheet

```
Project Files:
  vanet-incident-detection.cc  → Main C++ simulation
  run_simulation.py            → Auto-launcher script
  setup_mac.sh                 → macOS setup helper
  README.md                    → Full documentation
  DEMO_GUIDE.md                → Professor presentation guide
  ARCHITECTURE.md              → Technical details

NS-3 Files:
  ~/ns-allinone-X.XX/ns-3.XX/  → NS-3 installation
  scratch/                     → Your simulations go here
  build/                       → Compiled binaries
  src/                         → NS-3 source modules
  examples/                    → Example programs
  netanim/                     → NetAnim visualizer

Output Files:
  vanet-animation.xml          → NetAnim visualization
  (appears in NS-3 root or ~/)
```

## 🎯 Verification Checklist

Before demo:
```bash
# 1. Check NS-3 exists
ls ~/ns-allinone-*/ns-3.*/ns3
# Should show: ns3 executable

# 2. Check simulation copied
ls ~/ns-allinone-*/ns-3.*/scratch/vanet-incident-detection/
# Should show: vanet-incident-detection.cc

# 3. Test compilation
cd ~/ns-allinone-*/ns-3.*
./ns3 build
# Should complete without errors

# 4. Test run (quick)
./ns3 run scratch/vanet-incident-detection
# Should show initialization and start simulating

# 5. Check animation created
ls vanet-animation.xml
# Should exist after run
```

## 💡 Performance Tips

### Faster Compilation
```bash
./ns3 configure --enable-examples --disable-tests
./ns3 build -j$(nproc)
```

### Faster Simulation
Reduce simulation time in code:
```cpp
double simTime = 60.0;  // 1 minute instead of 2
```

### More Detailed Logging
```bash
export NS_LOG="*=level_all|prefix_func"
./ns3 run scratch/vanet-incident-detection
```

### Less Detailed Logging
```bash
export NS_LOG="VanetIncidentDetection=level_info"
./ns3 run scratch/vanet-incident-detection
```

## 🐛 Debug Mode

Enable detailed debugging:
```bash
# Configure with debug
./ns3 configure --enable-examples --build-profile=debug

# Rebuild
./ns3 build

# Run with GDB
./ns3 shell
gdb build/scratch/ns3.41-vanet-incident-detection-debug
(gdb) run
```

## 📊 Modifying Parameters

Quick edits in `vanet-incident-detection.cc`:

```cpp
// Line ~40 - Change vehicle count
uint32_t totalVehicles = 50;  // More vehicles

// Line ~41 - Change malicious percentage  
uint32_t numMalicious = 15;   // 30% of 50

// Line ~42 - Longer simulation
double simTime = 180.0;        // 3 minutes

// Line ~43 - Longer road
double roadLength = 2000.0;    // 2 kilometers

// Line ~135 - Change detection threshold
if (trust.score < 40.0) {      // Less strict

// Line ~143 - Change false report threshold
if ((double)trust.falseReports / trust.reportsCount > 0.5) {  // 50% instead of 60%
```

## 🎬 Demo Emergency Shortcuts

If simulation fails during demo:

**Plan B: Show Pre-recorded Output**
```bash
# Before demo, save output to file
./ns3 run scratch/vanet-incident-detection > output.log 2>&1

# During demo if needed
cat output.log
```

**Plan C: Show Code Only**
```bash
# Open in editor and walk through logic
code vanet-incident-detection.cc
# Or
nano vanet-incident-detection.cc
```

**Plan D: Show NetAnim Pre-recorded**
```bash
# Create animation before demo
./ns3 run scratch/vanet-incident-detection
# Save vanet-animation.xml
cp vanet-animation.xml backup-animation.xml

# During demo, just open the saved file
NetAnim backup-animation.xml
```

## 📞 Getting Help

1. **NS-3 Documentation**: https://www.nsnam.org/documentation/
2. **NS-3 Tutorial**: https://www.nsnam.org/docs/tutorial/html/
3. **NS-3 Forum**: https://groups.google.com/g/ns-3-users
4. **Check NS-3 version**: `./ns3 --version`
5. **Check build status**: `./ns3 show profile`

## ✅ Success Indicators

You know it's working when:
- ✅ Compilation completes with 0 errors
- ✅ Console shows "Starting simulation..."
- ✅ Real incidents printed with 🚧 emoji
- ✅ Reports appear with 📢 emoji
- ✅ Detections shown with 🚨 emoji
- ✅ Final statistics displayed
- ✅ vanet-animation.xml file created
- ✅ NetAnim shows moving nodes

## 🚨 Last Resort

If everything fails:
```bash
# Download working NS-3 example
cd ~/ns-allinone-3.41/ns-3.41
./ns3 run first

# If this works, NS-3 is fine
# Then copy our simulation again and rebuild
```

---

**Keep this file handy during your demo! 📌**
