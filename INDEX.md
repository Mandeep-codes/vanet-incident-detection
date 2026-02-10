# 📁 Project File Index

## 🚀 **Start Here First!**
- **START_HERE.md** ← Read this first for complete overview

## ⚡ **Quick Actions**
- **run_simulation.py** ← Run this to start simulation (main command)
- **verify_setup.py** ← Check if everything is ready before demo
- **setup_mac.sh** ← Install NS-3 and dependencies (if needed)

## 📖 **Documentation** (Read in this order)

### For Getting Started:
1. **START_HERE.md** - Project overview and quick start
2. **README.md** - Complete user guide and features
3. **REQUIREMENTS.txt** - Dependencies and installation

### For Your Demo:
4. **DEMO_GUIDE.md** - Step-by-step professor presentation script
5. **QUICK_REFERENCE.md** - Troubleshooting and emergency fixes

### For Understanding:
6. **ARCHITECTURE.md** - Technical details and algorithm deep-dive

## 💻 **Code Files**

### Main Simulation:
- **vanet-incident-detection.cc** (18KB)
  - Lines 1-70: Data structures and helper functions
  - Lines 71-130: Trust scoring and detection algorithm
  - Lines 131-250: Incident reporting application class
  - Lines 251-500: Main simulation setup and execution
  - Lines 501-550: NetAnim visualization configuration

### Helper Scripts:
- **run_simulation.py** (9KB)
  - Auto-finds NS-3 installation
  - Compiles and runs simulation
  - Opens NetAnim automatically
  
- **setup_mac.sh** (4KB)
  - Installs Homebrew dependencies
  - Downloads NS-3 if needed
  - Configures everything

- **verify_setup.py** (3KB)
  - Checks all prerequisites
  - Verifies NS-3 installation
  - Tests project files

## 📊 **What Each File Does**

```
FILE                           PURPOSE                          WHO NEEDS IT
─────────────────────────────────────────────────────────────────────────────
START_HERE.md                  Project overview                 Everyone (read first!)
README.md                      Complete documentation           Everyone
DEMO_GUIDE.md                  Professor demo script            You (for presentation)
QUICK_REFERENCE.md             Troubleshooting                  You (when issues arise)
ARCHITECTURE.md                Technical deep-dive              Professor/Reviewers
REQUIREMENTS.txt               Installation guide               System setup
INDEX.md                       This file!                       Navigation

vanet-incident-detection.cc    Main simulation code             NS-3 (runs this)
run_simulation.py              Easy launcher                    You (run this!)
setup_mac.sh                   macOS installer                  First-time setup
verify_setup.py                Pre-demo checker                 Before presentation

vanet-animation.xml            Visualization output             NetAnim (created after run)
```

## 🎯 **File Usage by Scenario**

### Scenario 1: First Time Setup
1. Read `START_HERE.md`
2. Run `./setup_mac.sh` (if NS-3 not installed)
3. Run `python3 verify_setup.py`
4. Read `README.md`
5. Try: `python3 run_simulation.py`

### Scenario 2: Quick Demo Run
1. Run `python3 verify_setup.py`
2. Run `python3 run_simulation.py`
3. Open NetAnim with `vanet-animation.xml`

### Scenario 3: Something Broke
1. Check `QUICK_REFERENCE.md`
2. Run `python3 verify_setup.py`
3. Follow fix hints
4. Try again

### Scenario 4: Professor Demo Preparation
1. Read `DEMO_GUIDE.md` (memorize key points)
2. Run simulation once: `python3 run_simulation.py`
3. Review `ARCHITECTURE.md` (for technical questions)
4. Keep `QUICK_REFERENCE.md` nearby (emergency fixes)

### Scenario 5: Understanding the Code
1. Open `vanet-incident-detection.cc`
2. Read `ARCHITECTURE.md` alongside code
3. Follow the workflow diagrams
4. Check function-by-function explanations

### Scenario 6: Customizing the Simulation
1. Read `README.md` section "Modifying Parameters"
2. Edit `vanet-incident-detection.cc`
3. Run `python3 run_simulation.py`
4. Check results in console and NetAnim

## 📏 **File Sizes**

```
DOCUMENTATION:
  START_HERE.md          11 KB  ████████░░
  README.md             10 KB  ████████░░
  DEMO_GUIDE.md          7 KB  ██████░░░░
  ARCHITECTURE.md       12 KB  █████████░
  QUICK_REFERENCE.md     7 KB  ██████░░░░
  REQUIREMENTS.txt       3 KB  ███░░░░░░░

CODE:
  vanet-incident-detection.cc  18 KB  ██████████████
  run_simulation.py             9 KB  ████████░░░░░░
  setup_mac.sh                  4 KB  ████░░░░░░░░░░
  verify_setup.py               3 KB  ███░░░░░░░░░░░

Total: ~84 KB of pure value!
```

## 🎓 **For Different Audiences**

### You (Student):
**Must Read:**
- START_HERE.md
- DEMO_GUIDE.md
- QUICK_REFERENCE.md

**Should Read:**
- README.md
- ARCHITECTURE.md

**Can Skim:**
- REQUIREMENTS.txt (if setup works)

### Your Professor:
**Will Want to See:**
- vanet-incident-detection.cc (the code)
- Console output (live results)
- NetAnim (visualization)
- ARCHITECTURE.md (if asking technical details)

**You Should Explain:**
- Detection algorithm (from DEMO_GUIDE.md)
- Trust scoring system
- Why this matters in real VANETs

### Future You (After Demo):
**For Understanding:**
- ARCHITECTURE.md (technical reference)
- vanet-incident-detection.cc (code you wrote)

**For Extending:**
- README.md (modification guide)
- NS-3 documentation links

## 🔍 **Finding Specific Information**

**How to run?**
→ START_HERE.md or README.md

**Setup not working?**
→ QUICK_REFERENCE.md

**What to say in demo?**
→ DEMO_GUIDE.md

**How does algorithm work?**
→ ARCHITECTURE.md

**Installation requirements?**
→ REQUIREMENTS.txt

**Code explanation?**
→ ARCHITECTURE.md + comments in vanet-incident-detection.cc

**Emergency fixes?**
→ QUICK_REFERENCE.md

**Parameters to change?**
→ README.md "Simulation Parameters" section

## 💡 **Pro Tips**

1. **Before Demo**: Run `python3 verify_setup.py` to check everything
2. **During Demo**: Keep `DEMO_GUIDE.md` open on your laptop
3. **After Demo**: Professor asks questions? Reference `ARCHITECTURE.md`
4. **If Stuck**: `QUICK_REFERENCE.md` has all common fixes
5. **First Time**: Read files in the order listed in this index

## ✅ **Quick Navigation Cheat Sheet**

```bash
# See all files
ls -lh

# Read a specific file
cat START_HERE.md         # Or open in your favorite editor
cat DEMO_GUIDE.md
cat QUICK_REFERENCE.md

# Run simulation
python3 run_simulation.py

# Check if ready
python3 verify_setup.py

# Setup from scratch (macOS)
./setup_mac.sh

# View visualization (after running)
# Find NetAnim and open vanet-animation.xml
```

## 🎯 **Bottom Line**

- **To understand project**: START_HERE.md
- **To run simulation**: python3 run_simulation.py
- **To demo to professor**: DEMO_GUIDE.md
- **To fix problems**: QUICK_REFERENCE.md
- **To learn deeply**: ARCHITECTURE.md

**Everything else is supporting documentation!**

---

**Current Location**: You are here! 📍
**Next Step**: Read START_HERE.md
**Goal**: Successful demo! 🎉
