import numpy as np
import matplotlib.pyplot as plt

class BinaryAnchorModel:
    def __init__(self, w_s=2.0, w_delta=4.0, theta_bias=2.0, 
                 eta_A0=0.1, delta_break=0.3, kappa=0.1, epsilon=0.05, 
                 H_max=0.15, Theta_acc=5.0, gamma=0.02):
        # Network weights & thresholds
        self.w_s = w_s
        self.w_delta = w_delta
        self.theta_bias = theta_bias
        
        # Plasticity & Solidification parameters
        self.eta_A0 = eta_A0
        self.delta_break = delta_break
        self.kappa = kappa
        self.epsilon = epsilon
        
        # Burst thresholds & metabolic (leak) term
        self.H_max = H_max
        self.Theta_acc = Theta_acc
        self.gamma = gamma
        
    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))
    
    def simulate(self, steps, m_sys_seq, s_seq, m_init=0.5, r_force=None):
        """
        r_force: Used for forcing r_t externally 
                 (e.g., r=0.05 to simulate over-adaptation to institutions)
        """
        m = m_init
        phi = 0.0
        I = 0.0
        
        history = {'m': [], 'm_sys': [], 'r': [], 'H': [], 'I': [], 'Burst': []}
        
        for t in range(steps):
            m_sys = m_sys_seq[t]
            s = s_seq[t]
            
            delta = m - m_sys
            
            # Determine r_t (override if r_force is specified)
            if r_force is not None:
                r = r_force
            else:
                r = self.sigmoid(self.w_s * s + self.w_delta * abs(delta) - self.theta_bias)
            
            # H_t (Hesitation Energy) and I_t (Unprocessed Load)
            H = r * (1 - r) * (delta ** 2)
            I = (1 - self.gamma) * I + (1 - r) * abs(delta)  # Addition of metabolic leak term
            
            # Burst Evaluation (Phase Transition)
            burst_type = None
            if H > self.H_max:
                burst_type = 'Type2 (Acute)'
                # Temporary reset due to burst (heat dissipation / execution)
                H, I = 0, 0
            elif I > self.Theta_acc:
                burst_type = 'Type1 (Freeze)' if delta < 0 else 'Type3 (Planned)'
                I = 0 # Reset after collapse
                
            # Update phi_t (Solidification)
            if abs(delta) <= self.delta_break:
                phi = np.clip(phi + self.epsilon * (1 - abs(delta)), 0, 1) # Solidification due to prediction success
            else:
                phi = np.clip(phi - self.kappa * (abs(delta) - self.delta_break), 0, 1) # De-solidification due to catastrophic failure
                
            # Metabolic update of m_t (System A Auto-correction)
            eta_A = self.eta_A0 * (1 - phi)
            m = np.clip(m - eta_A * r * delta, 0, 1) # Self-correction (shrinking delta)
            
            # Record history
            history['m'].append(m)
            history['m_sys'].append(m_sys)
            history['r'].append(r)
            history['H'].append(H)
            history['I'].append(I)
            history['Burst'].append(burst_type)
            
        return history

# --- Simulation Execution & Visualization ---
steps = 150
t_axis = np.arange(steps)

# Environmental variables (Social anchor fluctuation & Survival stake)
m_sys_seq_normal = np.clip(0.5 + 0.3 * np.sin(t_axis / 20), 0, 1)
s_seq_low = np.full(steps, 0.2)
s_seq_high = np.full(steps, 0.8)

model = BinaryAnchorModel()

# Scenario 1: Adaptive Convergence (Normal Communication)
hist1 = model.simulate(steps, m_sys_seq_normal, s_seq_low)

# Scenario 2: Overload & Type 2 Burst (Strong survival pressure & sudden environmental change)
m_sys_seq_shock = np.ones(steps) * 0.9
hist2 = model.simulate(steps, m_sys_seq_shock, s_seq_high, m_init=0.1)

# Scenario 3: Institutional Over-adaptation & Chronic Burst (Fixed r_t -> 0.05)
hist3 = model.simulate(steps, m_sys_seq_normal, s_seq_low, r_force=0.05)

# --- Plotting ---
fig, axes = plt.subplots(3, 3, figsize=(15, 10))
scenarios = [("Scenario 1: Adaptive Convergence (Endogenous r_t)", hist1), 
             ("Scenario 2: Acute Burst Demo (High Shock)", hist2), 
             ("Scenario 3: Boundary Condition Demo (Fixed r_t = 0.05)", hist3)]

for i, (title, hist) in enumerate(scenarios):
    # Row 1: m_t vs m_sys
    axes[0, i].plot(hist['m_sys'], 'k--', label='$m_{sys}$ (System B)')
    axes[0, i].plot(hist['m'], 'b-', label='$m_t$ (System A)')
    axes[0, i].set_title(title, fontweight='bold')
    axes[0, i].set_ylim(0, 1)
    if i == 0: 
        axes[0, i].set_ylabel('Metric Value')
        axes[0, i].legend()
    
    # Row 2: r_t (Responsibility Allocation)
    axes[1, i].plot(hist['r'], 'g-', label='$r_t$ (Responsibility)')
    axes[1, i].set_ylim(0, 1.05)
    if i == 0: 
        axes[1, i].set_ylabel('Allocation Rate')
        axes[1, i].legend()
    
    # Row 3: H_t and I_t (Cognitive Load & Burst)
    ax3 = axes[2, i]
    ax3.plot(hist['H'], 'r-', label='$H_t$ (Hesitation)')
    ax3.plot(hist['I'], 'orange', label='$I_t$ (Accumulation)')
    ax3.axhline(model.H_max, color='r', linestyle=':', alpha=0.5)
    ax3.axhline(model.Theta_acc, color='orange', linestyle=':', alpha=0.5)
    
    # Burst Markers
    burst_t = [t for t, b in enumerate(hist['Burst']) if b is not None]
    burst_v = [hist['H'][t] if 'Type2' in hist['Burst'][t] else hist['I'][t] for t in burst_t]
    if burst_t:
        ax3.scatter(burst_t, burst_v, color='black', marker='X', s=100, zorder=5, label='Burst Event')
    
    ax3.set_ylim(0, max(model.Theta_acc * 1.2, 1.0))
    ax3.set_xlabel('Time Step ($t$)')
    if i == 0: 
        ax3.set_ylabel('Energy / Load')
        ax3.legend(loc='upper left')

plt.tight_layout()
plt.savefig('bam_dynamical_system_simulator.png', dpi=300, bbox_inches='tight')
plt.show()