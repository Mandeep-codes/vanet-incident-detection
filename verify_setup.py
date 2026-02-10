#!/usr/bin/env python3
"""
Pre-Demo Verification Script
Checks if everything is ready for the demonstration
"""

import os
import sys
import subprocess
from pathlib import Path

def colorize(text, color):
    colors = {
        'green': '\033[92m',
        'red': '\033[91m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'end': '\033[0m'
    }
    return f"{colors.get(color, '')}{text}{colors['end']}"

def check(name, condition, success_msg, fail_msg, fix_hint=None):
    """Check a condition and print result"""
    status = "✓" if condition else "✗"
    color = "green" if condition else "red"
    msg = success_msg if condition else fail_msg
    
    print(f"{colorize(status, color)} {name}: {msg}")
    
    if not condition and fix_hint:
        print(f"  💡 {colorize(fix_hint, 'yellow')}")
    
    return condition

def main():
    print("\n" + "="*60)
    print(colorize("VANET SIMULATION - PRE-DEMO VERIFICATION", "blue"))
    print("="*60 + "\n")
    
    all_passed = True
    
    # Check 1: Python version
    print(colorize("1. Python Environment", "blue"))
    py_version = sys.version_info
    py_ok = py_version >= (3, 7)
    all_passed &= check(
        "Python Version",
        py_ok,
        f"Python {py_version.major}.{py_version.minor} (OK)",
        f"Python {py_version.major}.{py_version.minor} (Need 3.7+)",
        "Install Python 3.7+ from python.org or via brew"
    )
    print()
    
    # Check 2: Project files
    print(colorize("2. Project Files", "blue"))
    required_files = [
        "vanet-incident-detection.cc",
        "run_simulation.py",
        "setup_mac.sh",
        "README.md",
        "DEMO_GUIDE.md"
    ]
    
    script_dir = Path(__file__).parent
    for filename in required_files:
        filepath = script_dir / filename
        all_passed &= check(
            filename,
            filepath.exists(),
            "Found",
            "Missing",
            f"File should be in {script_dir}"
        )
    print()
    
    # Check 3: NS-3 Installation
    print(colorize("3. NS-3 Installation", "blue"))
    
    ns3_locations = [
        Path.home() / "ns-3-dev",
        Path.home() / "ns-allinone-3.41" / "ns-3.41",
        Path.home() / "ns-allinone-3.40" / "ns-3.40",
        Path.home() / "ns3",
    ]
    
    ns3_found = False
    ns3_path = None
    
    for path in ns3_locations:
        if path.exists() and (path / "ns3").exists():
            ns3_found = True
            ns3_path = path
            break
    
    all_passed &= check(
        "NS-3 Directory",
        ns3_found,
        f"Found at {ns3_path}" if ns3_path else "Found",
        "Not found",
        "Run ./setup_mac.sh to install NS-3"
    )
    
    if ns3_found and ns3_path:
        ns3_exec = ns3_path / "ns3"
        all_passed &= check(
            "NS-3 Executable",
            ns3_exec.exists(),
            "Found",
            "Missing",
            "NS-3 may be corrupted, reinstall recommended"
        )
    print()
    
    # Check 4: Simulation in NS-3
    print(colorize("4. Simulation Setup", "blue"))
    if ns3_found and ns3_path:
        scratch_dir = ns3_path / "scratch" / "vanet-incident-detection"
        sim_file = scratch_dir / "vanet-incident-detection.cc"
        
        check(
            "Simulation in NS-3",
            sim_file.exists(),
            "Installed",
            "Not copied to NS-3",
            "Run: python3 run_simulation.py (it will copy automatically)"
        )
    else:
        print("  ⊘ Skipped (NS-3 not found)")
    print()
    
    # Check 5: Dependencies (macOS)
    print(colorize("5. System Dependencies (macOS)", "blue"))
    
    # Check for Homebrew
    try:
        subprocess.run(["brew", "--version"], capture_output=True, check=True)
        brew_ok = True
    except:
        brew_ok = False
    
    check(
        "Homebrew",
        brew_ok,
        "Installed",
        "Not found",
        "Install: /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
    )
    
    # Check for cmake
    try:
        subprocess.run(["cmake", "--version"], capture_output=True, check=True)
        cmake_ok = True
    except:
        cmake_ok = False
    
    check(
        "CMake",
        cmake_ok,
        "Installed",
        "Not found",
        "Install: brew install cmake"
    )
    print()
    
    # Check 6: Previous run artifacts
    print(colorize("6. Previous Run Check", "blue"))
    
    animation_files = [
        Path("vanet-animation.xml"),
        Path.home() / "vanet-animation.xml",
    ]
    
    if ns3_path:
        animation_files.append(ns3_path / "vanet-animation.xml")
    
    anim_exists = any(f.exists() for f in animation_files)
    
    check(
        "Animation File",
        anim_exists,
        "Found (simulation was run before)",
        "Not found (first run)",
        None
    )
    print()
    
    # Final verdict
    print("="*60)
    if all_passed:
        print(colorize("✓ ALL CHECKS PASSED - READY FOR DEMO!", "green"))
        print("\nTo run simulation:")
        print(colorize("  python3 run_simulation.py", "blue"))
    else:
        print(colorize("✗ SOME CHECKS FAILED - FIX REQUIRED", "red"))
        print("\nPlease fix the issues above before demo.")
        print("\nFor help:")
        print("  - Read: README.md")
        print("  - Check: QUICK_REFERENCE.md")
        print("  - Setup: ./setup_mac.sh")
    print("="*60 + "\n")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
