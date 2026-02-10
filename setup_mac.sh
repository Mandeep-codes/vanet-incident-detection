#!/bin/bash

# VANET Project - Mac Setup Helper
# This script helps set up NS-3 on macOS if not already installed

set -e

echo "╔════════════════════════════════════════════════════════╗"
echo "║      VANET Project - Mac Setup Helper                 ║"
echo "╚════════════════════════════════════════════════════════╝"
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check if NS-3 is already installed
echo -e "${YELLOW}Checking for NS-3 installation...${NC}"

NS3_FOUND=false
NS3_PATH=""

# Check common locations
SEARCH_PATHS=(
    "$HOME/ns-3-dev"
    "$HOME/ns-allinone-3.41/ns-3.41"
    "$HOME/ns-allinone-3.40/ns-3.40"
    "$HOME/ns3"
    "$HOME/workspace/ns-3-dev"
)

for path in "${SEARCH_PATHS[@]}"; do
    if [ -d "$path" ] && ([ -f "$path/ns3" ] || [ -f "$path/waf" ]); then
        NS3_FOUND=true
        NS3_PATH="$path"
        echo -e "${GREEN}✓ Found NS-3 at: $path${NC}"
        break
    fi
done

if [ "$NS3_FOUND" = false ]; then
    echo -e "${YELLOW}NS-3 not found. Would you like to install it? (y/n)${NC}"
    read -r response
    
    if [[ "$response" =~ ^([yY][eE][sS]|[yY])$ ]]; then
        echo -e "${YELLOW}Installing NS-3...${NC}"
        
        # Check if Homebrew is installed
        if ! command -v brew &> /dev/null; then
            echo -e "${RED}Homebrew not found. Please install Homebrew first:${NC}"
            echo "  /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
            exit 1
        fi
        
        # Install dependencies
        echo -e "${YELLOW}Installing dependencies via Homebrew...${NC}"
        brew install cmake python3 qt@5 boost gsl
        
        # Download NS-3
        echo -e "${YELLOW}Downloading NS-3...${NC}"
        cd "$HOME"
        
        if [ ! -f "ns-allinone-3.41.tar.bz2" ]; then
            curl -L -O https://www.nsnam.org/releases/ns-allinone-3.41.tar.bz2
        fi
        
        echo -e "${YELLOW}Extracting NS-3...${NC}"
        tar xjf ns-allinone-3.41.tar.bz2
        
        cd ns-allinone-3.41
        
        echo -e "${YELLOW}Building NS-3 (this will take 10-20 minutes)...${NC}"
        ./build.py --enable-examples --enable-tests
        
        NS3_PATH="$HOME/ns-allinone-3.41/ns-3.41"
        echo -e "${GREEN}✓ NS-3 installed successfully at: $NS3_PATH${NC}"
    else
        echo -e "${RED}Please install NS-3 manually and run this script again.${NC}"
        exit 1
    fi
fi

# Now set up our simulation
echo ""
echo -e "${YELLOW}Setting up VANET simulation in NS-3...${NC}"

# Create scratch directory if it doesn't exist
SCRATCH_DIR="$NS3_PATH/scratch/vanet-incident-detection"
mkdir -p "$SCRATCH_DIR"

# Copy simulation file
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cp "$SCRIPT_DIR/vanet-incident-detection.cc" "$SCRATCH_DIR/"

echo -e "${GREEN}✓ Copied simulation files to: $SCRATCH_DIR${NC}"

# Configure and build
echo ""
echo -e "${YELLOW}Configuring NS-3...${NC}"
cd "$NS3_PATH"

if [ -f "ns3" ]; then
    ./ns3 configure --enable-examples --enable-tests
    echo -e "${YELLOW}Building simulation...${NC}"
    ./ns3 build
elif [ -f "waf" ]; then
    ./waf configure --enable-examples --enable-tests
    echo -e "${YELLOW}Building simulation...${NC}"
    ./waf build
else
    echo -e "${RED}Error: Cannot find NS-3 build system${NC}"
    exit 1
fi

echo ""
echo -e "${GREEN}════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}✓ Setup Complete!${NC}"
echo -e "${GREEN}════════════════════════════════════════════════════════${NC}"
echo ""
echo "To run the simulation:"
echo "  cd $NS3_PATH"
echo "  ./ns3 run scratch/vanet-incident-detection/vanet-incident-detection"
echo ""
echo "Or use the Python launcher:"
echo "  python3 $SCRIPT_DIR/run_simulation.py"
echo ""
echo -e "${YELLOW}To view the visualization:${NC}"
echo "  1. After running, open NetAnim"
echo "  2. Load the file: vanet-animation.xml"
echo ""
