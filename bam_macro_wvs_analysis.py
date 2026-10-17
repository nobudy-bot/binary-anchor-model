# ---------------------------------------------------------
# Data Access & Citation for Reproducibility:
# Due to licensing restrictions, the EVS/WVS Joint Dataset (v5.0) cannot be
# redistributed in this submission.
#
# To replicate this exploratory proxy analysis, please download the specific dataset
# "EVS_WVS_Joint_Csv_v5_0.csv" from the official WVS data archive:
# URL: https://www.worldvaluessurvey.org/WVSEVSjoint2017.jsp
#
# Official Citation:
# EVS/WVS (2022). European Values Study and World Values Survey:
# Joint EVS/WVS 2017-2022 Dataset (Joint EVS/WVS).
# GESIS Data Archive, Cologne / JD Systems Institute & WVSA.
# Dataset Version 5.0.0, doi:10.14281/18241.26 / doi:10.4232/1.14320
# ---------------------------------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

def run_wvs_exploratory_analysis(csv_file='EVS_WVS_Joint_Csv_v5_0.csv'):
    # Check file existence
    if not os.path.exists(csv_file):
        print(f"[ERROR] Dataset not found at '{csv_file}'.")
        print("Please download the official dataset from the URL above and place it in the same directory.")
        return

    print("[*] Loading EVS/WVS Joint Dataset (This may take a moment)...")
    df = pd.read_csv(csv_file, low_memory=False)

    # ---------------------------------------------------------
    # 1. Target Proxy Variables Selection & Cleaning
    # A170: Life satisfaction (1-10) -> m_t proxy
    # A173: Freedom of choice/Autonomy (1-10) -> r_t proxy
    # A009: State of health (1: Very good -> 5: Very poor) -> Type 1 Burst proxy
    # E027: Peaceful demonstrations (1: Have done) -> Outward Action proxy
    # ---------------------------------------------------------
    target_cols = ['cntry', 'A170', 'A173', 'A009', 'E027']
    df_bam = df[target_cols].copy()

    # Filter out missing/invalid responses (negative values in WVS usually mean No Answer/Don't Know)
    df_bam = df_bam[(df_bam['A170'] > 0) & (df_bam['A173'] > 0) &
                    (df_bam['A009'] > 0) & (df_bam['E027'] > 0)]

    print(f"[*] Valid N = {len(df_bam)} after cleaning.")

    # ---------------------------------------------------------
    # 2. BAM Mathematical Metric Computation (Operational Proxies)
    # ---------------------------------------------------------
    # Normalize internal metric proxy (m_t) to [0, 1]
    df_bam['m_t'] = (df_bam['A170'] - 1) / 9.0

    # Calculate social standard metric proxy (m_sys) as the country mean
    df_bam['m_sys'] = df_bam.groupby('cntry')['m_t'].transform('mean')

    # Calculate Divergence (Delta_t) and Autonomy (r_t)
    df_bam['Delta_t'] = df_bam['m_t'] - df_bam['m_sys']
    df_bam['r_t'] = (df_bam['A173'] - 1) / 9.0

    # Unprocessed Load Proxy (I_t)
    df_bam['I_t_proxy'] = (1.0 - df_bam['r_t']) * np.abs(df_bam['Delta_t'])

    # ---------------------------------------------------------
    # 3. Defining the Double Dissociation Proxy Events
    # ---------------------------------------------------------
    # Event A: Type 1 Burst Proxy (Inward Collapse) = Health is Poor (4) or Very Poor (5)
    df_bam['Type1_Burst'] = df_bam['A009'].apply(lambda x: 1 if x in [4, 5] else 0)

    # Event B: Outward Action Proxy = Have attended peaceful demonstrations (1)
    df_bam['Outward_Action'] = df_bam['E027'].apply(lambda x: 1 if x == 1 else 0)

    # Binning I_t into 5 quantiles
    df_bam['I_t_bin'] = pd.qcut(df_bam['I_t_proxy'], q=5, labels=['Low', 'Med-Low', 'Medium', 'Med-High', 'High'])

    # Calculate probabilities (%)
    burst_rates = df_bam.groupby('I_t_bin', observed=False)['Type1_Burst'].mean() * 100
    action_rates = df_bam.groupby('I_t_bin', observed=False)['Outward_Action'].mean() * 100

    # ---------------------------------------------------------
    # 4. Academic Plotting (2-Panel Double Dissociation)
    # ---------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    fig.suptitle('BAM Exploratory Macro-Proxy Analysis: Double Dissociation by Unprocessed Load Proxy ($I_t$)',
                 fontsize=15, fontweight='bold', y=1.02)

    # Panel 1: Type 1 Burst Proxy (J-Curve Spike)
    sns.barplot(x=burst_rates.index, y=burst_rates.values, palette='Reds', ax=ax1)
    ax1.set_title('1. Inward Collapse Proxy (Poor Subjective Health)', fontsize=13, fontweight='bold')
    ax1.set_xlabel('Unprocessed Load Proxy $I_t$ \n($r_t \\rightarrow 0$ $\\times$ High $|\\Delta_t|$)', fontsize=11)
    ax1.set_ylabel('Probability of Poor Health [%]', fontsize=11)
    ax1.grid(axis='y', linestyle=':', alpha=0.7)

    for p in ax1.patches:
        ax1.annotate(f'{p.get_height():.1f}%', (p.get_x() + p.get_width() / 2., p.get_height()),
                     ha='center', va='bottom', xytext=(0, 5), textcoords='offset points', fontweight='bold')

    # Panel 2: Outward Action Proxy (Apathy / Freeze Drop)
    sns.barplot(x=action_rates.index, y=action_rates.values, palette='Blues', ax=ax2)
    ax2.set_title('2. Outward Action Proxy (Demonstration Attendance)', fontsize=13, fontweight='bold')
    ax2.set_xlabel('Unprocessed Load Proxy $I_t$ \n($r_t \\rightarrow 0$ $\\times$ High $|\\Delta_t|$)', fontsize=11)
    ax2.set_ylabel('Probability of Demonstration Attendance [%]', fontsize=11)
    ax2.grid(axis='y', linestyle=':', alpha=0.7)

    for p in ax2.patches:
        ax2.annotate(f'{p.get_height():.1f}%', (p.get_x() + p.get_width() / 2., p.get_height()),
                     ha='center', va='bottom', xytext=(0, 5), textcoords='offset points', fontweight='bold')

    plt.tight_layout()
    output_filename = 'bam_wvs_double_dissociation.png'
    plt.savefig(output_filename, dpi=300, bbox_inches='tight')
    print(f"[*] High-resolution academic plot saved as '{output_filename}'")
    plt.show()

if __name__ == '__main__':
    # Run the exploratory proxy analysis
    run_wvs_exploratory_analysis()