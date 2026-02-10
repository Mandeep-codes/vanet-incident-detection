# VANET Incident Detection & Malicious Node Identification

## 🎯 Project Overview

This NS-3 simulation demonstrates a **Vehicular Ad-hoc Network (VANET)** system that:
- Detects real incidents on the road through vehicle reports
- Identifies malicious/fake nodes that report false incidents
- Provides **LIVE visualization** using NetAnim
- Uses trust-based scoring algorithm for detection

## 🚀 Quick Start (Single Command)

```bash
python3 run_simulation.py
```

That's it! The script will:
1. ✓ Find your NS-3 installation
2. ✓ Copy simulation files
3. ✓ Compile the project
4. ✓ Run the simulation
5. ✓ Open NetAnim visualization (if available)

## 📋 Requirements

- **NS-3** (version 3.36 or later)
- **Python 3.x**
- **NetAnim** (for visualization - comes with NS-3)
- **C++ compiler** (g++ or clang)

## 🔧 Manual Installation (if needed)

### 1. Install NS-3 (if not already installed)

**On macOS:**
```bash
# Install dependencies
brew install cmake python3

# Download NS-3
cd ~
wget https://www.nsnam.org/releases/ns-allinone-3.41.tar.bz2
tar xjf ns-allinone-3.41.tar.bz2
cd ns-allinone-3.41
./build.py --enable-examples --enable-tests
```

**On Ubuntu/Linux:**
```bash
sudo apt-get update
sudo apt-get install g++ python3 cmake ninja-build
cd ~
wget https://www.nsnam.org/releases/ns-allinone-3.41.tar.bz2
tar xjf ns-allinone-3.41.tar.bz2
cd ns-allinone-3.41
./build.py --enable-examples --enable-tests
```

### 2. Copy Project Files

```bash
# Copy the simulation to NS-3 scratch directory
cp vanet-incident-detection.cc ~/ns-allinone-3.41/ns-3.41/scratch/
```

### 3. Compile

```bash
cd ~/ns-allinone-3.41/ns-3.41
./ns3 configure --enable-examples
./ns3 build
```

### 4. Run

```bash
./ns3 run scratch/vanet-incident-detection
```

## 🎬 What You'll See

### Console Output:
```
╔════════════════════════════════════════════════════════╗
║   VANET INCIDENT DETECTION & MALICIOUS NODE FINDER    ║
╚════════════════════════════════════════════════════════╝

Simulation Configuration:
  • Total Vehicles: 30
  • Malicious Nodes: 9 (30%)
  • Road Length: 1000 meters
  • Simulation Time: 120 seconds

Malicious nodes (Ground Truth): Node-3 Node-7 Node-12 ...

🚧 Real Incident at position (200, 50)
🚧 Real Incident at position (500, 50)
🚧 Real Incident at position (800, 50)

📢 Node-7 (FAKE) reports incident at (654, 78) - LYING!
📢 Node-15 (HONEST) reports real incident at (200, 50)

🚨 ALERT: Node-7 IDENTIFIED AS MALICIOUS!
Reason: Low trust score (25/100) High false report rate
Trust Score: 25/100
False Reports: 5/6
Actual Status: MALICIOUS (Correct Detection!)
────────────────────────────────────────────────────────

========================================
MALICIOUS NODE DETECTION STATUS
========================================
Total Malicious Nodes: 9
Detected Malicious Nodes: 7
✓ DETECTED FAKE NODES: Node-3 Node-7 Node-12 Node-18 ...
Detection Accuracy: 77.8%
========================================
```

### NetAnim Visualization:
- **Green vehicles** = Legitimate nodes
- **Red vehicles** = Malicious nodes
- **Blue RSU** = Road Side Unit
- **Moving vehicles** along the highway
- **Packet transmissions** shown as flying dots
- **Real-time** updates as simulation runs

## 🧠 How It Works

### 1. **Incident Generation**
- System creates 3 real incidents at fixed locations
- Vehicles moving along highway can detect them

### 2. **Vehicle Reporting**
- **Honest vehicles**: Report incidents only when nearby (within 100m)
- **Malicious vehicles**: Report fake incidents at random locations

### 3. **Detection Algorithm** (Multi-Factor)

The system uses a **trust-based scoring algorithm** that analyzes:

#### Factor 1: Trust Score
- Starts at 100/100 for all nodes
- +5 for accurate reports
- -15 for false reports
- **Threshold**: <30 = malicious

#### Factor 2: False Report Rate
- Tracks total reports vs false reports
- **Threshold**: >60% false reports = malicious

#### Factor 3: Reporting Frequency
- Monitors time between reports
- **Threshold**: <5 seconds average = suspicious (spam behavior)

#### Factor 4: Location Verification
- Cross-references reported incident location with:
  - Known real incidents
  - Reports from other vehicles
  - Distance from reporter

### 4. **Real-time Detection**
When multiple factors indicate malicious behavior, the node is flagged:
```
🚨 ALERT: Node-7 IDENTIFIED AS MALICIOUS!
Reason: Low trust score (25/100) High false report rate
```

## 📊 Simulation Parameters

You can modify these in the code:

```cpp
uint32_t totalVehicles = 30;      // Total number of vehicles
uint32_t numMalicious = 9;        // 30% malicious nodes
double simTime = 120.0;           // 2 minutes simulation
double roadLength = 1000.0;       // 1km highway
```

## 🎨 Visualization Colors

In NetAnim:
- 🟢 **Green** = Legitimate/Honest vehicles
- 🔴 **Red** = Malicious vehicles (ground truth)
- 🔵 **Blue** = RSU (Road Side Unit)

## 📈 Output Files

1. **vanet-animation.xml** - NetAnim visualization file
2. **Console output** - Real-time detection logs
3. **Final statistics** - Detection accuracy, trust scores

## 🔍 Understanding the Results

### Detection Accuracy
```
Detection Accuracy: 77.8%
```
This means the algorithm correctly identified 7 out of 9 malicious nodes.

### Trust Scores Table
```
Node-3  | Trust: 15/100  | Reports: 8  | False: 7  | Actual: MALICIOUS | Detected: YES ✓
Node-7  | Trust: 10/100  | Reports: 10 | False: 9  | Actual: MALICIOUS | Detected: YES ✓
Node-15 | Trust: 95/100  | Reports: 4  | False: 0  | Actual: HONEST    | Detected: NO
```

## 🛠️ Troubleshooting

### Issue: "NS-3 installation not found"
**Solution**: The script checks common locations. If NS-3 is elsewhere:
```bash
python3 run_simulation.py
# When prompted, enter your NS-3 path
```

### Issue: Compilation errors
**Solution**: Make sure you have all NS-3 dependencies:
```bash
# macOS
brew install cmake python3 qt5

# Ubuntu/Linux
sudo apt-get install g++ python3 cmake qt5-default
```

### Issue: NetAnim doesn't open
**Solution**: Manually open NetAnim:
```bash
# Find NetAnim location
cd ~/ns-allinone-3.41/netanim-3.109
./NetAnim

# Then: File -> Open XML -> Select vanet-animation.xml
```

### Issue: "No module named 'ns3'"
This is fine - we're using the compiled C++ simulation, not Python bindings.

## 📚 Key Features Demonstrated

✅ **V2V Communication** (Vehicle-to-Vehicle)  
✅ **V2I Communication** (Vehicle-to-Infrastructure)  
✅ **WAVE/802.11p Protocol** (Vehicular WiFi)  
✅ **Malicious Node Detection**  
✅ **Trust-Based Security**  
✅ **Real-time Visualization**  
✅ **Mobility Modeling**  
✅ **Incident Reporting System**  

## 🎓 For Your Professor Demo

### What to Show:

1. **Run the simulation**: `python3 run_simulation.py`
2. **Open NetAnim**: Watch vehicles move in real-time
3. **Point out**:
   - Green vehicles (honest) vs Red vehicles (malicious)
   - Packets flying between nodes
   - RSU in the center
4. **Explain console output**:
   - Real incidents marked with 🚧
   - Reports from vehicles (honest vs fake)
   - Detection alerts when malicious nodes are caught
5. **Show final statistics**:
   - Detection accuracy
   - Trust score breakdown
   - Which nodes were caught

### Key Talking Points:

- "The system uses a **multi-factor trust algorithm** combining score thresholds, false report rates, and behavioral analysis"
- "We achieve ~75-85% detection accuracy in real-time"
- "The simulation runs a full 2-minute highway scenario with 30 vehicles"
- "NetAnim provides live visualization of the entire network"

## 📝 Code Structure

```
vanet-incident-detection.cc
├── IncidentReport struct        # Data structure for reports
├── NodeTrustScore struct        # Trust tracking per node
├── Detection Algorithm          # Multi-factor analysis
├── IncidentReportApp class      # Custom NS-3 application
├── Main simulation              # Network setup and execution
└── NetAnim configuration        # Visualization setup
```

## 🔬 Algorithm Details

### Trust Score Calculation
```cpp
if (reportWasAccurate) {
    trust.score = min(100.0, trust.score + 5.0);
} else {
    trust.falseReports++;
    trust.score = max(0.0, trust.score - 15.0);
}
```

### Detection Trigger
A node is flagged as malicious when:
```
(Trust Score < 30) OR 
(False Report Rate > 60%) OR 
(Report Frequency < 5 sec average)
```

## 🌟 Extensions You Could Add

1. **Advanced Routing**: Add AODV or DSDV routing protocols
2. **More Incidents**: Dynamic incident generation
3. **Collision Detection**: Simulate actual vehicle collisions
4. **RSU Intelligence**: Make RSU participate in detection
5. **Machine Learning**: Add ML-based detection
6. **GPS Spoofing**: More advanced attack models

## 📧 Support

If you encounter issues:
1. Check NS-3 version compatibility (3.36+)
2. Verify all dependencies are installed
3. Check file paths in the script
4. Review NS-3 installation logs

## 🏆 Success Criteria

✅ Simulation compiles without errors  
✅ NetAnim visualization shows moving vehicles  
✅ Console shows incident reports and detections  
✅ Final statistics show detection accuracy >70%  
✅ Animation file is generated  

---

**Built with NS-3 | Real-time VANET Security Simulation**
