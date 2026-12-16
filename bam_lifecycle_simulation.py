"""
Binary Anchor Model (BAM) V2.0 - Lifecycle & Aging Dynamics Simulation
=======================================================================
This script simulates the life-course trajectory (Age 0 to 80) of BAM parameters:
1. Solidification (phi_t): Progressive rigidification from repeated prediction successes.
2. Effective Plasticity (eta_A): Age-dependent decay of System A's update rate.
3. Burst Susceptibility Shift:
   - Youth (Age 15-25): Susceptible to Type 2 Burst (Acute Outward Spikes) due to low phi_t.
   - Elderly (Age 65-80): Susceptible to Type 1 Freeze / Type 3 Rigid Execution due to phi_t -> 1.

Theoretical Mapping:
Conceptual mathematical illustration (heuristic toy model) for BAM Section 9.4 ("Intergenerational Structural Asymmetry").

Author: Norimitsu Sawada (Independent Researcher)
"""

import numpy as np
import matplotlib.pyplot as plt

def simulate_bam_lifecycle(max_age=80):
    np.random.seed(42)
    age = np.linspace(0, max_age, 500)
    
    # 1. Baseline parameters
    eta_A0 = 0.8  # Initial high plasticity in childhood
    
    # 2. Solidification (phi_t) accumulation curve over lifetime (Sigmoidal saturation)
    # phi starts near 0 in infancy, rises rapidly in adulthood, saturates near 1 in elderly
    phi_t = 1.0 / (1.0 + np.exp(-0.1 * (age - 35)))
    
    # 3. Effective Update Rate: eta_A(t) = eta_A0 * (1 - phi_t)
    eta_A = eta_A0 * (1.0 - phi_t)
    
    # 4. Burst Risk Profiles across Age:
    # - Type 2 (Acute Spikes / Impulsive Outrage): High in adolescence/young adulthood (low-to-mid phi_t, high energy)
    # - Type 1 / Type 3 (Inward Freeze / Fossilized Rigid Execution): Dominant in old age (phi_t > 0.7)
    type2_risk = np.exp(-0.5 * ((age - 20) / 7.0) ** 2) * (1.0 - phi_t * 0.7)
    type1_3_risk = phi_t ** 2.5
    
    # Normalize risks for visual comparison
    type2_risk = type2_risk / np.max(type2_risk) * 100
    type1_3_risk = type1_3_risk / np.max(type1_3_risk) * 100

    # ---------------------------------------------------------
    # Plotting (2-Panel Lifecycle Dynamics)
    # ---------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 9), sharex=True)
    plt.subplots_adjust(hspace=0.25)

    # Panel 1: Solidification and Neuro-Plasticity Trajectory
    ax1.set_title('1. Conceptual Trajectory: Maturation & Solidification (Age 0-80)', fontsize=13, fontweight='bold')
    ax1.plot(age, phi_t, color='darkred', linewidth=2.5, label=r'Solidification ($\phi_t$) [Belief Rigidification]')
    ax1.plot(age, eta_A, color='darkblue', linewidth=2.5, linestyle='--', label=r'Effective Plasticity ($\eta_A(t) = \eta_{A0}(1-\phi_t)$)')
    ax1.axhline(0.7, color='gray', linestyle=':', label=r'Type 3 Cutoff Threshold ($\phi_t > 0.7$)')
    ax1.set_title('1. BAM Cognitive Maturation & Fossilization Trajectory (Age 0-80)', fontsize=13, fontweight='bold')
    ax1.set_ylabel('Parameter Value (0.0 to 1.0)', fontsize=11)
    ax1.legend(loc='center left', fontsize=10)
    ax1.grid(True, linestyle=':', alpha=0.6)
    
    # Annotations
    ax1.annotate('Infancy/Youth: High Plasticity', xy=(5, 0.7), xytext=(8, 0.85),
                 arrowprops=dict(arrowstyle="->", color='blue'), fontsize=10, fontweight='bold', color='darkblue')
    ax1.annotate('Elderly: Cognitive Freezing (dm/dt ≈ 0)', xy=(75, 0.95), xytext=(50, 0.95),
                 arrowprops=dict(arrowstyle="->", color='red'), fontsize=10, fontweight='bold', color='darkred')

    # Panel 2: Burst Type Transition across Lifespan
    ax2.set_title('2. Heuristic Illustration: Shift in Burst Susceptibility across Lifespan', fontsize=13, fontweight='bold')
    ax2.plot(age, type2_risk, color='crimson', linewidth=2.5, label='Type 2 Burst Susceptibility (Sudden Spikes / Outrage)')
    ax2.plot(age, type1_3_risk, color='indigo', linewidth=2.5, linestyle='-.', label='Type 1 / Type 3 Susceptibility (Freeze / Planned Rigidity)')
    ax2.axvspan(15, 25, color='crimson', alpha=0.08, label='Adolescent Vulnerability Window (Type 2 Peak)')
    ax2.axvspan(60, 80, color='indigo', alpha=0.08, label='Geriatric Freezing Zone (Type 1/3 Dominance)')
    ax2.set_title('2. Structural Shift in Computational Breakdown (Burst Types) across Lifespan', fontsize=13, fontweight='bold')
    ax2.set_xlabel('Age (Years)', fontsize=12)
    ax2.set_ylabel('Relative Burst Vulnerability (%)', fontsize=11)
    ax2.legend(loc='upper left', fontsize=10)
    ax2.grid(True, linestyle=':', alpha=0.6)

    plt.tight_layout()
    output_filename = 'bam_lifecycle_dynamics.png'
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
    print(f"[*] Lifecycle simulation complete. Plot saved as '{output_filename}'")
    plt.show()

if __name__ == '__main__':
    simulate_bam_lifecycle()
