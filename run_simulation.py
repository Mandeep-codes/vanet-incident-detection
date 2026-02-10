#!/usr/bin/env python3
"""
VANET Incident Detection - One-Command Launcher
Automatically compiles and runs the NS-3 simulation with live visualization
"""

import os
import sys
import subprocess
import shutil
import time
from pathlib import Path

# ANSI colors for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'

def print_header(msg):
    print(f"\n{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{msg.center(60)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.BLUE}{'='*60}{Colors.END}\n")

def print_success(msg):
    print(f"{Colors.GREEN}✓ {msg}{Colors.END}")

def print_error(msg):
    print(f"{Colors.RED}✗ {msg}{Colors.END}")

def print_info(msg):
    print(f"{Colors.YELLOW}ℹ {msg}{Colors.END}")

def find_ns3_installation():
    """Find NS-3 installation directory"""
    
    # Common NS-3 installation locations
    possible_paths = [
        Path.home() / "ns-3-dev",
        Path.home() / "ns-allinone-3.41" / "ns-3.41",
        Path.home() / "ns-allinone-3.40" / "ns-3.40",
        Path.home() / "ns-allinone-3.39" / "ns-3.39",
        Path.home() / "ns3",
        Path.home() / "ns-3",
        Path.home() / "workspace" / "ns-3-dev",
        Path("/usr/local/ns-3-dev"),
        Path("/opt/ns-3-dev"),
    ]
    
    # Also check subdirectories in home
    home = Path.home()
    for item in home.iterdir():
        if item.is_dir() and 'ns-3' in item.name.lower():
            possible_paths.append(item)
    
    # Check each path
    for path in possible_paths:
        if path.exists() and (path / "ns3").exists():
            return path
        # Check for waf
        if path.exists() and (path / "waf").exists():
            return path
    
    return None

def setup_simulation(ns3_path):
    """Copy simulation file to NS-3 scratch directory"""
    
    scratch_dir = ns3_path / "scratch"
    if not scratch_dir.exists():
        print_error(f"Scratch directory not found: {scratch_dir}")
        return False
    
    # Create our simulation directory in scratch
    sim_dir = scratch_dir / "vanet-incident-detection"
    sim_dir.mkdir(exist_ok=True)
    
    # Copy the C++ file
    source_file = Path(__file__).parent / "vanet-incident-detection.cc"
    dest_file = sim_dir / "vanet-incident-detection.cc"
    
    if source_file.exists():
        shutil.copy(source_file, dest_file)
        print_success(f"Copied simulation to {dest_file}")
        return True
    else:
        print_error(f"Source file not found: {source_file}")
        return False

def compile_simulation(ns3_path):
    """Compile the NS-3 simulation"""
    
    print_header("COMPILING SIMULATION")
    print_info("This may take a few minutes on first run...")
    
    os.chdir(ns3_path)
    
    # Try using ns3 command (newer versions)
    if (ns3_path / "ns3").exists():
        print_info("Using ns3 build system...")
        result = subprocess.run(
            ["./ns3", "configure", "--enable-examples", "--enable-tests"],
            capture_output=False
        )
        if result.returncode != 0:
            print_error("Configuration failed")
            return False
        
        result = subprocess.run(
            ["./ns3", "build"],
            capture_output=False
        )
        if result.returncode != 0:
            print_error("Build failed")
            return False
            
    # Try using waf (older versions)
    elif (ns3_path / "waf").exists():
        print_info("Using waf build system...")
        result = subprocess.run(
            ["./waf", "configure", "--enable-examples"],
            capture_output=False
        )
        if result.returncode != 0:
            print_error("Configuration failed")
            return False
        
        result = subprocess.run(
            ["./waf", "build"],
            capture_output=False
        )
        if result.returncode != 0:
            print_error("Build failed")
            return False
    else:
        print_error("No build system found (ns3 or waf)")
        return False
    
    print_success("Compilation successful!")
    return True

def run_simulation(ns3_path):
    """Run the compiled simulation"""
    
    print_header("RUNNING SIMULATION")
    print_info("Starting VANET Incident Detection simulation...")
    print_info("Watch for live output below and NetAnim visualization!")
    print()
    
    os.chdir(ns3_path)
    
    # Run with ns3 or waf
    if (ns3_path / "ns3").exists():
        cmd = ["./ns3", "run", "scratch/vanet-incident-detection/vanet-incident-detection"]
    elif (ns3_path / "waf").exists():
        cmd = ["./waf", "--run", "scratch/vanet-incident-detection/vanet-incident-detection"]
    else:
        print_error("Cannot find build system")
        return False
    
    result = subprocess.run(cmd, capture_output=False)
    
    if result.returncode == 0:
        print_success("\nSimulation completed successfully!")
        return True
    else:
        print_error("\nSimulation failed")
        return False

def open_netanim(ns3_path):
    """Try to open NetAnim for visualization"""
    
    print_header("OPENING VISUALIZATION")
    
    anim_file = ns3_path / "vanet-animation.xml"
    
    if not anim_file.exists():
        # Check in other possible locations
        alt_locations = [
            Path.home() / "vanet-animation.xml",
            Path(__file__).parent / "vanet-animation.xml",
        ]
        for loc in alt_locations:
            if loc.exists():
                anim_file = loc
                break
    
    if anim_file.exists():
        print_success(f"Animation file created: {anim_file}")
        print_info("\nTo view the visualization:")
        print(f"  1. Install NetAnim if not already installed")
        print(f"  2. Open NetAnim")
        print(f"  3. Load the file: {anim_file}")
        print(f"\nOr run: NetAnim {anim_file}")
        
        # Try to open NetAnim automatically
        netanim_paths = [
            "/usr/bin/NetAnim",
            "/usr/local/bin/NetAnim",
            ns3_path / "netanim" / "NetAnim",
        ]
        
        for netanim in netanim_paths:
            if Path(netanim).exists():
                print_info(f"\nLaunching NetAnim from {netanim}...")
                try:
                    subprocess.Popen([str(netanim), str(anim_file)])
                    print_success("NetAnim launched!")
                    return True
                except Exception as e:
                    print_error(f"Failed to launch: {e}")
        
        print_info("\nNetAnim not found in standard locations")
        print_info("Please open the animation file manually")
    else:
        print_error(f"Animation file not found: {anim_file}")
    
    return False

def main():
    print_header("VANET INCIDENT DETECTION - ONE-COMMAND LAUNCHER")
    
    # Step 1: Find NS-3
    print_info("Searching for NS-3 installation...")
    ns3_path = find_ns3_installation()
    
    if ns3_path is None:
        print_error("NS-3 installation not found!")
        print_info("\nPlease ensure NS-3 is installed. Common locations checked:")
        print("  - ~/ns-3-dev")
        print("  - ~/ns-allinone-*/ns-3.*")
        print("  - ~/ns3")
        print("\nIf NS-3 is installed elsewhere, please specify the path:")
        custom_path = input("Enter NS-3 path (or press Enter to exit): ").strip()
        if custom_path:
            ns3_path = Path(custom_path)
            if not ns3_path.exists():
                print_error("Invalid path!")
                sys.exit(1)
        else:
            sys.exit(1)
    
    print_success(f"Found NS-3 at: {ns3_path}")
    
    # Step 2: Setup simulation files
    if not setup_simulation(ns3_path):
        print_error("Failed to setup simulation files")
        sys.exit(1)
    
    # Step 3: Compile
    if not compile_simulation(ns3_path):
        print_error("Compilation failed")
        sys.exit(1)
    
    # Step 4: Run simulation
    if not run_simulation(ns3_path):
        print_error("Simulation failed")
        sys.exit(1)
    
    # Step 5: Open visualization
    open_netanim(ns3_path)
    
    print_header("ALL DONE!")
    print_success("Simulation completed successfully!")
    print_info("\nKey files created:")
    print(f"  - Simulation: {ns3_path}/scratch/vanet-incident-detection/")
    print(f"  - Animation: vanet-animation.xml")
    print()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print_error("\n\nInterrupted by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
