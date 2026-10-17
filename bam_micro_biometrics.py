"""
Binary Anchor Model (BAM) V2.0 - Micro-Biometric Simulation
================================================================
Theoretical Toy Model / Scenario-Based Illustration] This script conceptually illustrates how BAM's Hesitation Energy (H_t) 
translates into micro-scale physiological responses (e.g., Electrodermal Activity: EDA).
It simulates a 3000-second timeline including:
1. Baseline (0-1000s): Relaxed state.
2. Stress Task (1000-2000s): Forced compliance to System B (e.g., math/interview task).
3. Recovery (2000-3000s): Amusement/relaxation.

Theoretical Focus:
The model captures the "r=0.5 Conflict Spike" immediately following the onset 
of the stress task, followed by an exponential decay in r_t (subordination).
The Hesitation Energy (H_t) acts as a theoretical proxy for the physiological 
sympathetic arousal (EDA/Sweat) with a low-pass biological delay.

Author: Norimitsu Sawada (Independent Researcher)
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def simulate_micro_biometrics(T=3000):
    np.random.seed(42)  # Set seed for reproducibility
    t = np.arange(T)

    # 1. System B Demand (m_sys: Social pressure / Task demand)
    m_sys = np.zeros(T)
    m_sys[1000:2000] = 0.8  # Sudden high demand during stress task

    # 2. System A State (m_t: Biological allowance / Felt sense)
    m_t = np.full(T, 0.2)
    m_t[1000:2000] -= 0.15  # Loss of biological allowance due to pressure
    m_t[2000:3000] += 0.3   # Pleasure response during recovery/amusement

    # 3. Divergence (Delta_t)
    delta_t = m_t - m_sys

    # 4. Dynamic Responsibility Allocation (r_t)
    r_t = np.full(T, 0.8)   # Baseline: Self-determined (System A dominant)
    
    # Stress period: Sudden conflict (r=0.5) decaying to subordination (r=0.2)
    stress_time = np.arange(1000, 2000)
    decay_rate = 0.015
    # Exponential decay to simulate "gradual giving up" and compliance to System B
    r_t[1000:2000] = 0.2 + 0.3 * np.exp(-decay_rate * (stress_time - 1000))
    
    r_t[2000:3000] = 0.9    # Recovery: Purely instinctual/biological

    # 5. BAM Core Equation: Hesitation Energy (H_t)
    H_t = r_t * (1.0 - r_t) * (delta_t ** 2)

    # 6. Expected Sensor Output with Biological Lag (Low-pass filter for EDA)
    # The raw sympathetic signal is driven by Hesitation Energy and System B pressure
    raw_signal = H_t * 5.0 + m_sys * 2.0 + np.random.normal(0, 0.2, T)
    
    eda_signal = np.zeros(T)
    eda_signal[0] = raw_signal[0]
    alpha = 0.05  # Biological delay coefficient (EMA)
    
    for i in range(1, T):
        eda_signal[i] = alpha * raw_signal[i] + (1 - alpha) * eda_signal[i-1]

    # --- Plotting ---
    fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10), sharex=True)
    plt.subplots_adjust(hspace=0.25)

    # Top Panel: System A and B Divergence
    ax1.set_title("1. Scenario Setup: Exogenous System B Pressure vs System A State", fontsize=12, fontweight='bold')
    ax1.plot(t, m_sys, label="System B Demand (m_sys)", color="blue", linewidth=1.5)
    ax1.plot(t, m_t, label="System A State (m_t)", color="green", linewidth=1.5)
    ax1.axvspan(1000, 2000, color='red', alpha=0.1, label="Stress Task Window")
    ax1.set_title("1. Macro/Micro States: System B Pressure vs System A", fontsize=12, fontweight='bold')
    ax1.set_ylabel("Metric Value")
    ax1.legend(loc="upper left")
    ax1.grid(True, linestyle=':', alpha=0.6)

    # Middle Panel: BAM Theoretical Dynamics (r_t and H_t)
    ax2.set_title("2. Toy Model Dynamics: Simulated Conflict Spike & Subordination", fontsize=12, fontweight='bold')
    ax2.plot(t, r_t, label="Autonomy (r_t)", color="orange", linestyle="--", linewidth=2)
    ax2.plot(t, H_t, label="Hesitation Energy (H_t) [BAM Output]", color="purple", linewidth=2.5)
    ax2.axvspan(1000, 2000, color='red', alpha=0.1)
    ax2.set_title("2. BAM Theoretical Dynamics: Conflict Spike & Subordination", fontsize=12, fontweight='bold')
    ax2.set_ylabel("Theoretical Energy")
    ax2.legend(loc="upper left")
    ax2.grid(True, linestyle=':', alpha=0.6)

    # Bottom Panel: Simulated Physiological Signal (EDA / Sweat)
    ax3.set_title("3. Conceptual Biometric Translation (Low-Pass Filtered EDA Proxy)", fontsize=12, fontweight='bold')
    ax3.plot(t, eda_signal, label="Simulated EDA Signal (Skin Conductance)", color="darkred", alpha=0.8, linewidth=1.5)
    ax3.axvspan(1000, 2000, color='red', alpha=0.1)
    ax3.set_title("3. Expected Sensor Output (Biological Translation)", fontsize=12, fontweight='bold')
    ax3.set_xlabel("Time (seconds)", fontsize=11)
    ax3.set_ylabel("Sensor Amplitude")
    ax3.legend(loc="upper left")
    ax3.grid(True, linestyle=':', alpha=0.6)

    # Save and display
    output_filename = 'bam_micro_biometrics.png'
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
    print(f"[INFO] Simulation complete. Plot saved as '{output_filename}'")
    plt.show()

if __name__ == '__main__':
    simulate_micro_biometrics()