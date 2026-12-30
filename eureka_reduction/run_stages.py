#!/usr/bin/env python3
"""
CHRONOS ENGINE — Fictional Time Machine Simulator
A fun, physics-flavored simulation. Not a real time machine (sorry!).
Just copy-paste and run: python chronos.py
"""

import time
import math
import random
import sys
from datetime import datetime, timedelta

# ---------- Visual helpers ----------

def typewriter(text, delay=0.015):
    for ch in text:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def progress_bar(label, duration=1.5, width=40):
    steps = 40
    for i in range(steps + 1):
        filled = int(width * i / steps)
        bar = "█" * filled + "░" * (width - filled)
        pct = int(100 * i / steps)
        sys.stdout.write(f"\r{label:<28} [{bar}] {pct:3d}%")
        sys.stdout.flush()
        time.sleep(duration / steps)
    print()

def hr(char="═", n=60):
    print(char * n)

# ---------- "Physics" (playful, not literal) ----------

C = 299_792_458.0          # speed of light, m/s
K_B = 1.380649e-23         # Boltzmann constant, J/K
G = 6.67430e-11            # gravitational constant

def lorentz_factor(v_fraction_of_c):
    v = min(max(v_fraction_of_c, 0), 0.999999)
    return 1 / math.sqrt(1 - v**2)

def time_dilation(delta_years, gamma):
    return delta_years * gamma

def fake_entropy_curve(step, total_steps):
    """
    Playful entropy oscillation representing 'chronon field' stabilization.
    Not real thermodynamics — just for flavor.
    """
    base = 4.2  # arbitrary baseline in kB units
    noise = random.uniform(-0.15, 0.15)
    wave = 0.6 * math.sin(step / total_steps * math.pi * 3)
    return round(base + wave + noise, 4)

def schwarzschild_radius(mass_kg):
    return (2 * G * mass_kg) / (C ** 2)

def spacetime_curvature_index(gamma):
    # purely illustrative "curvature units"
    return round(gamma * random.uniform(0.8, 1.2), 5)

# ---------- Core simulation ----------

def get_target_datetime():
    typewriter("⏳ CHRONOS ENGINE — TEMPORAL DESTINATION INPUT")
    hr()
    print("Enter your destination date & time.")
    print("Format: YYYY-MM-DD HH:MM   (e.g. 1969-07-20 20:17, or 2157-01-01 00:00)")
    while True:
        raw = input(">> Destination: ").strip()
        try:
            target = datetime.strptime(raw, "%Y-%m-%d %H:%M")
            return target
        except ValueError:
            print("⚠ Invalid format. Try again, e.g. 1885-01-01 06:00")

def run_diagnostics():
    hr()
    typewriter("🔧 RUNNING PRE-JUMP DIAGNOSTICS...")
    checks = [
        "Calibrating flux capacitor array",
        "Charging tachyon condenser banks",
        "Aligning quantum chronometer",
        "Verifying spacetime fabric integrity",
        "Synchronizing dilithium-plasma coils",
        "Loading temporal displacement matrices",
    ]
    for c in checks:
        progress_bar(c, duration=random.uniform(0.6, 1.2))
    print()

def compute_jump_physics(now, target):
    delta = target - now
    delta_years = abs(delta.total_seconds()) / (3600 * 24 * 365.25)

    # Scale "velocity fraction of c" with how far you're jumping (just for fun)
    v_fraction = min(0.999999, 0.05 + math.log10(1 + delta_years) * 0.15)
    gamma = lorentz_factor(v_fraction)
    dilated_years = time_dilation(delta_years, gamma)

    # Pretend energy requirement scaling (very loosely inspired by E=mc^2)
    payload_mass_kg = 82.0  # let's say that's you
    energy_required_j = payload_mass_kg * (C ** 2) * gamma
    r_s = schwarzschild_radius(payload_mass_kg * gamma * 1e6)  # dramatized mass-energy
    curvature = spacetime_curvature_index(gamma)

    return {
        "delta_years": delta_years,
        "v_fraction": v_fraction,
        "gamma": gamma,
        "dilated_years": dilated_years,
        "energy_required_j": energy_required_j,
        "schwarzschild_radius_m": r_s,
        "curvature_index": curvature,
    }

def print_physics_readout(physics):
    hr("─")
    typewriter("📐 GENERAL RELATIVITY / JUMP PARAMETERS", 0.008)
    hr("─")
    print(f"  Temporal displacement       : {physics['delta_years']:.4f} years")
    print(f"  Velocity fraction of c (v/c): {physics['v_fraction']:.6f}")
    print(f"  Lorentz factor (γ)          : {physics['gamma']:.6f}")
    print(f"  Dilated proper time         : {physics['dilated_years']:.4f} years")
    print(f"  Energy required (E=γmc²)    : {physics['energy_required_j']:.3e} J")
    print(f"  Effective Schwarzschild r_s : {physics['schwarzschild_radius_m']:.3e} m")
    print(f"  Spacetime curvature index   : {physics['curvature_index']}")
    hr("─")
    print()

def entropy_stream(total_steps=30):
    typewriter("🌀 MONITORING CHRONON FIELD ENTROPY DURING JUMP...")
    hr("·")
    for step in range(1, total_steps + 1):
        s = fake_entropy_curve(step, total_steps)
        bar_len = int(abs(s) * 8)
        arrow = "▲" if s > 4.2 else "▼"
        print(f"  t+{step:02d} | Entropy ≈ {s:6.3f} kB·units {arrow} " + "▓" * bar_len)
        time.sleep(0.06)
    hr("·")
    print()

def temporal_countdown():
    typewriter("🚀 INITIATING TEMPORAL JUMP SEQUENCE")
    for n in range(5, 0, -1):
        print(f"   T-minus {n}...")
        time.sleep(0.5)
    print("   ⚡ JUMP!")
    time.sleep(0.4)
    print()

def arrival_report(now, target, physics):
    hr("═")
    typewriter(f"✅ ARRIVAL CONFIRMED: {target.strftime('%A, %d %B %Y — %H:%M')}")
    hr("═")
    direction = "FUTURE" if target > now else "PAST"
    print(f"  Direction of travel     : {direction}")
    print(f"  Origin timestamp        : {now.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Destination timestamp   : {target.strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"  Subjective time elapsed : {physics['dilated_years']*365.25:.2f} days (dilated)")
    print(f"  Chronon field status    : STABLE")
    hr("═")
    print()
    typewriter("🕰️  Welcome to your destination, time traveler.")
    print()
    typewriter("(Reminder: this is a fictional simulation for fun — not real physics uplift.)")

# ---------- Main ----------

def main():
    hr("█")
    typewriter("     ⏱️  C H R O N O S   E N G I N E  —  v1.0", 0.01)
    hr("█")
    print()

    now = datetime.now()
    print(f"Current temporal coordinate: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    target = get_target_datetime()
    physics = compute_jump_physics(now, target)

    print()
    run_diagnostics()
    print_physics_readout(physics)
    entropy_stream()
    temporal_countdown()
    arrival_report(now, target, physics)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠ Jump aborted. Chronon field destabilized safely. Goodbye!")