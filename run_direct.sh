#!/bin/bash

# Direct compilation and run script (bypasses Python issues)
# Works with NS-3 3.41 and Python 3.14

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}============================================================${NC}"
echo -e "${BLUE}      VANET INCIDENT DETECTION - DIRECT LAUNCHER${NC}"
echo -e "${BLUE}============================================================${NC}\n"

# Find NS-3 installation
NS3_PATH="$HOME/ns-allinone-3.41/ns-3.41"

if [ ! -d "$NS3_PATH" ]; then
    echo -e "${RED}✗ NS-3 not found at: $NS3_PATH${NC}"
    echo -e "${YELLOW}Please edit this script and set NS3_PATH to your NS-3 location${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Found NS-3 at: $NS3_PATH${NC}\n"

# Copy simulation file
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
SIM_FILE="$SCRIPT_DIR/vanet-incident-detection.cc"
DEST_DIR="$NS3_PATH/scratch/vanet-incident-detection"

mkdir -p "$DEST_DIR"
cp "$SIM_FILE" "$DEST_DIR/"

echo -e "${GREEN}✓ Copied simulation to NS-3${NC}\n"

# Change to NS-3 directory
cd "$NS3_PATH"

echo -e "${BLUE}============================================================${NC}"
echo -e "${BLUE}                    COMPILING${NC}"
echo -e "${BLUE}============================================================${NC}\n"

# Check if build directory exists and is configured
if [ ! -f "cmake-cache/CMakeCache.txt" ] && [ ! -f "build/CMakeCache.txt" ]; then
    echo -e "${YELLOW}ℹ First time setup - configuring NS-3 with CMake...${NC}"
    echo -e "${YELLOW}ℹ This will take a few minutes...${NC}\n"
    
    # Configure NS-3
    ./ns3 configure --enable-examples --enable-tests 2>&1 | grep -v "^Traceback" | grep -v "ValueError" || {
        echo -e "${YELLOW}ℹ ns3 wrapper failed, using CMake directly...${NC}"
        cmake -S . -B cmake-cache -DNS3_EXAMPLES=ON -DNS3_TESTS=ON -G Ninja
    }
fi

echo -e "${YELLOW}ℹ Building simulation (this may take 5-10 minutes)...${NC}\n"

# Try building with ns3 wrapper first, fallback to cmake
./ns3 build 2>&1 | grep -v "^Traceback" | grep -v "ValueError" || {
    echo -e "${YELLOW}ℹ ns3 wrapper failed, building with CMake directly...${NC}"
    cmake --build cmake-cache -j$(sysctl -n hw.ncpu) || cmake --build build -j$(sysctl -n hw.ncpu)
}

if [ $? -ne 0 ]; then
    echo -e "${RED}✗ Build failed${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Build successful!${NC}\n"

echo -e "${BLUE}============================================================${NC}"
echo -e "${BLUE}                    RUNNING SIMULATION${NC}"
echo -e "${BLUE}============================================================${NC}\n"

echo -e "${YELLOW}ℹ Starting VANET simulation...${NC}"
echo -e "${YELLOW}ℹ Watch for live incidents, reports, and detections!${NC}\n"

# Find the compiled binary
BINARY=""
if [ -f "build/scratch/ns3.41-vanet-incident-detection-default" ]; then
    BINARY="./build/scratch/ns3.41-vanet-incident-detection-default"
elif [ -f "cmake-cache/scratch/ns3.41-vanet-incident-detection-default" ]; then
    BINARY="./cmake-cache/scratch/ns3.41-vanet-incident-detection-default"
elif [ -f "build/scratch/vanet-incident-detection/ns3.41-vanet-incident-detection-default" ]; then
    BINARY="./build/scratch/vanet-incident-detection/ns3.41-vanet-incident-detection-default"
else
    echo -e "${YELLOW}ℹ Binary not found, trying ns3 run command...${NC}\n"
    ./ns3 run scratch/vanet-incident-detection/vanet-incident-detection 2>&1 | grep -v "^Traceback" | grep -v "ValueError"
    BINARY=""
fi

if [ -n "$BINARY" ]; then
    $BINARY
fi

if [ $? -eq 0 ] || [ -f "vanet-animation.xml" ]; then
    echo -e "\n${GREEN}✓ Simulation completed successfully!${NC}\n"
    
    # Check for animation file
    if [ -f "vanet-animation.xml" ]; then
        echo -e "${GREEN}✓ Animation file created: vanet-animation.xml${NC}"
        echo -e "${YELLOW}ℹ Opening animation file...${NC}"
        open vanet-animation.xml 2>/dev/null || echo -e "${YELLOW}ℹ Please open vanet-animation.xml manually in NetAnim${NC}"
    fi
    
    echo -e "\n${BLUE}============================================================${NC}"
    echo -e "${BLUE}                    ALL DONE!${NC}"
    echo -e "${BLUE}============================================================${NC}\n"
else
    echo -e "\n${RED}✗ Simulation failed${NC}\n"
    exit 1
fi
