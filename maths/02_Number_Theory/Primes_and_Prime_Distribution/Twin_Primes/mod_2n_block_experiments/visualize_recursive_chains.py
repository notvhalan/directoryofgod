"""
Visualize recursive twin prime chains with triplet analysis.
Creates multiple visualizations of the data from all_recursive_twin_chains_with_triplets.csv
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from collections import Counter
import ast

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)

# Load the data
csv_path = r"C:\Users\vhalan\Desktop\directoryofgod\maths\02_Number_Theory\Primes_and_Prime_Distribution\Twin_Primes\mod_2n_block_experiments\all_recursive_twin_chains_with_triplets.csv"
df = pd.read_csv(csv_path)

print(f"Loaded {len(df)} recursive chains")
print(f"Columns: {list(df.columns)}")
print(f"\nDepth distribution:")
print(df['Max_Depth'].value_counts().sort_index())

# Create figure with multiple subplots
fig = plt.figure(figsize=(18, 12))

# 1. Depth Distribution (Bar Chart)
ax1 = plt.subplot(2, 3, 1)
depth_counts = df['Max_Depth'].value_counts().sort_index()
bars = ax1.bar(depth_counts.index, depth_counts.values, color='steelblue', edgecolor='black', alpha=0.7)
ax1.set_xlabel('Recursion Depth', fontsize=12, fontweight='bold')
ax1.set_ylabel('Number of Chains', fontsize=12, fontweight='bold')
ax1.set_title('Distribution of Recursion Depths', fontsize=14, fontweight='bold')
ax1.grid(axis='y', alpha=0.3)
# Add value labels on bars
for bar in bars:
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(height)}',
            ha='center', va='bottom', fontweight='bold')

# 2. Terminal Pair Frequency
ax2 = plt.subplot(2, 3, 2)
terminal_counts = df['Final_Pair'].value_counts().head(15)
terminal_counts.plot(kind='barh', ax=ax2, color='coral', edgecolor='black', alpha=0.7)
ax2.set_xlabel('Number of Chains', fontsize=12, fontweight='bold')
ax2.set_ylabel('Terminal Twin Pair', fontsize=12, fontweight='bold')
ax2.set_title('Top 15 Most Common Terminal Pairs', fontsize=14, fontweight='bold')
ax2.grid(axis='x', alpha=0.3)

# 3. Triplet Extensions Distribution
ax3 = plt.subplot(2, 3, 3)
triplet_ext_counts = df['Terminal_Triplet_Extensions'].value_counts().sort_index()
colors_ext = ['lightgreen', 'gold', 'salmon']
bars3 = ax3.bar(triplet_ext_counts.index, triplet_ext_counts.values, 
                color=colors_ext, edgecolor='black', alpha=0.7)
ax3.set_xlabel('Number of Triplet Extensions', fontsize=12, fontweight='bold')
ax3.set_ylabel('Number of Terminal Pairs', fontsize=12, fontweight='bold')
ax3.set_title('Triplet Extensions per Terminal Pair', fontsize=14, fontweight='bold')
ax3.grid(axis='y', alpha=0.3)
for bar in bars3:
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(height)}',
            ha='center', va='bottom', fontweight='bold')

# 4. Both Triplets Involvement
ax4 = plt.subplot(2, 3, 4)
both_triplets = df['Terminal_Both_Triplets'].value_counts().sort_index()
colors_triplets = plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(both_triplets)))
bars4 = ax4.bar(both_triplets.index, both_triplets.values, 
                color=colors_triplets, edgecolor='black', alpha=0.7)
ax4.set_xlabel('Count (Both m and q₁ in Triplets)', fontsize=12, fontweight='bold')
ax4.set_ylabel('Number of Terminal Pairs', fontsize=12, fontweight='bold')
ax4.set_title('Terminal Pairs with Both m & q₁ in Triplets', fontsize=14, fontweight='bold')
ax4.grid(axis='y', alpha=0.3)
for bar in bars4:
    height = bar.get_height()
    ax4.text(bar.get_x() + bar.get_width()/2., height,
            f'{int(height)}',
            ha='center', va='bottom', fontweight='bold')

# 5. Depth vs Terminal Pair (Heatmap for top terminals)
ax5 = plt.subplot(2, 3, 5)
top_terminals = df['Final_Pair'].value_counts().head(10).index
depth_terminal_data = []
for terminal in top_terminals:
    terminal_df = df[df['Final_Pair'] == terminal]
    depth_dist = [len(terminal_df[terminal_df['Max_Depth'] == d]) for d in range(1, 6)]
    depth_terminal_data.append(depth_dist)

depth_terminal_df = pd.DataFrame(depth_terminal_data, 
                                 index=[t.strip('"') for t in top_terminals],
                                 columns=['Depth 1', 'Depth 2', 'Depth 3', 'Depth 4', 'Depth 5'])
sns.heatmap(depth_terminal_df, annot=True, fmt='d', cmap='YlOrRd', ax=ax5, 
            cbar_kws={'label': 'Chain Count'}, linewidths=0.5)
ax5.set_xlabel('Recursion Depth', fontsize=12, fontweight='bold')
ax5.set_ylabel('Terminal Twin Pair', fontsize=12, fontweight='bold')
ax5.set_title('Depth Distribution by Terminal Pair', fontsize=14, fontweight='bold')

# 6. Level 0 Starting Pairs (Sample)
ax6 = plt.subplot(2, 3, 6)
level0_counts = df['Level0_Pair'].value_counts().head(15)
level0_counts.plot(kind='barh', ax=ax6, color='mediumpurple', edgecolor='black', alpha=0.7)
ax6.set_xlabel('Number of Chains', fontsize=12, fontweight='bold')
ax6.set_ylabel('Starting Twin Pair (Level 0)', fontsize=12, fontweight='bold')
ax6.set_title('Top 15 Starting Pairs', fontsize=14, fontweight='bold')
ax6.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('recursive_chains_overview.png', dpi=300, bbox_inches='tight')
print("\nSaved: recursive_chains_overview.png")

# Create second figure for triplet analysis
fig2 = plt.figure(figsize=(16, 10))

# Extract and analyze triplet data
def parse_triplet_values(val_str):
    """Parse comma-separated values, handling empty strings and floats"""
    if pd.isna(val_str) or val_str == '':
        return []
    # Handle floats by converting via float first
    return [int(float(x.strip())) for x in str(val_str).split(',') if x.strip()]

# Count m values in triplets
m_123_all = []
m_357_all = []
q1_123_all = []
q1_357_all = []

for idx, row in df.iterrows():
    m_123 = parse_triplet_values(row['Terminal_m_in_123'])
    m_357 = parse_triplet_values(row['Terminal_m_in_357'])
    q1_123 = parse_triplet_values(row['Terminal_q1_in_123'])
    q1_357 = parse_triplet_values(row['Terminal_q1_in_357'])
    
    m_123_all.extend(m_123)
    m_357_all.extend(m_357)
    q1_123_all.extend(q1_123)
    q1_357_all.extend(q1_357)

# 1. m values in triplet (1,2,3)
ax1 = plt.subplot(2, 3, 1)
if m_123_all:
    m_123_counts = Counter(m_123_all)
    ax1.bar(m_123_counts.keys(), m_123_counts.values(), color='lightblue', edgecolor='black', alpha=0.7)
    ax1.set_xlabel('m value', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Frequency', fontsize=12, fontweight='bold')
    ax1.set_title('m values in Triplet (1,2,3)', fontsize=14, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)

# 2. m values in triplet (3,5,7)
ax2 = plt.subplot(2, 3, 2)
if m_357_all:
    m_357_counts = Counter(m_357_all)
    ax2.bar(m_357_counts.keys(), m_357_counts.values(), color='lightcoral', edgecolor='black', alpha=0.7)
    ax2.set_xlabel('m value', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Frequency', fontsize=12, fontweight='bold')
    ax2.set_title('m values in Triplet (3,5,7)', fontsize=14, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)

# 3. q1 values in triplet (1,2,3)
ax3 = plt.subplot(2, 3, 3)
if q1_123_all:
    q1_123_counts = Counter(q1_123_all)
    ax3.bar(q1_123_counts.keys(), q1_123_counts.values(), color='lightgreen', edgecolor='black', alpha=0.7)
    ax3.set_xlabel('q₁ value', fontsize=12, fontweight='bold')
    ax3.set_ylabel('Frequency', fontsize=12, fontweight='bold')
    ax3.set_title('q₁ values in Triplet (1,2,3)', fontsize=14, fontweight='bold')
    ax3.grid(axis='y', alpha=0.3)

# 4. q1 values in triplet (3,5,7)
ax4 = plt.subplot(2, 3, 4)
if q1_357_all:
    q1_357_counts = Counter(q1_357_all)
    ax4.bar(q1_357_counts.keys(), q1_357_counts.values(), color='gold', edgecolor='black', alpha=0.7)
    ax4.set_xlabel('q₁ value', fontsize=12, fontweight='bold')
    ax4.set_ylabel('Frequency', fontsize=12, fontweight='bold')
    ax4.set_title('q₁ values in Triplet (3,5,7)', fontsize=14, fontweight='bold')
    ax4.grid(axis='y', alpha=0.3)

# 5. Depth vs Triplet Involvement
ax5 = plt.subplot(2, 3, 5)
depth_triplet_data = []
for depth in range(1, 6):
    depth_df = df[df['Max_Depth'] == depth]
    avg_both = depth_df['Terminal_Both_Triplets'].mean() if len(depth_df) > 0 else 0
    avg_ext = depth_df['Terminal_Triplet_Extensions'].mean() if len(depth_df) > 0 else 0
    depth_triplet_data.append([avg_ext, avg_both])

depth_triplet_df = pd.DataFrame(depth_triplet_data, 
                                index=[f'Depth {i}' for i in range(1, 6)],
                                columns=['Avg Extensions', 'Avg Both Triplets'])
depth_triplet_df.plot(kind='bar', ax=ax5, color=['steelblue', 'orange'], 
                      edgecolor='black', alpha=0.7)
ax5.set_xlabel('Recursion Depth', fontsize=12, fontweight='bold')
ax5.set_ylabel('Average Count', fontsize=12, fontweight='bold')
ax5.set_title('Average Triplet Metrics by Depth', fontsize=14, fontweight='bold')
ax5.legend(loc='best')
ax5.grid(axis='y', alpha=0.3)
plt.setp(ax5.xaxis.get_majorticklabels(), rotation=45)

# 6. Summary Statistics Box
ax6 = plt.subplot(2, 3, 6)
ax6.axis('off')
summary_text = f"""
RECURSIVE TWIN CHAINS SUMMARY
═════════════════════════════════════════

Total Chains: {len(df)}
Unique Terminal Pairs: {df['Final_Pair'].nunique()}
Unique Starting Pairs: {df['Level0_Pair'].nunique()}

Depth Distribution:
  Depth 1: {len(df[df['Max_Depth']==1])} chains
  Depth 2: {len(df[df['Max_Depth']==2])} chains
  Depth 3: {len(df[df['Max_Depth']==3])} chains
  Depth 4: {len(df[df['Max_Depth']==4])} chains
  Depth 5: {len(df[df['Max_Depth']==5])} chains

Triplet Analysis:
  Avg Extensions: {df['Terminal_Triplet_Extensions'].mean():.2f}
  Avg Both Triplets: {df['Terminal_Both_Triplets'].mean():.2f}
  
Most Common Terminal Pairs:
  {df['Final_Pair'].value_counts().index[0]}: {df['Final_Pair'].value_counts().values[0]} chains
  {df['Final_Pair'].value_counts().index[1]}: {df['Final_Pair'].value_counts().values[1]} chains
  {df['Final_Pair'].value_counts().index[2]}: {df['Final_Pair'].value_counts().values[2]} chains
"""
ax6.text(0.1, 0.95, summary_text, transform=ax6.transAxes,
         fontsize=11, verticalalignment='top', fontfamily='monospace',
         bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

plt.tight_layout()
plt.savefig('triplet_analysis.png', dpi=300, bbox_inches='tight')
print("Saved: triplet_analysis.png")

# Create third figure: Network-style visualization of recursion paths
fig3 = plt.figure(figsize=(16, 12))
ax = plt.subplot(111)

# Focus on depth 4 and 5 chains for clarity
deep_chains = df[df['Max_Depth'] >= 4].copy()
print(f"\nVisualizing {len(deep_chains)} deep chains (depth >= 4)")

# Parse recursive paths and create node positions
from collections import defaultdict
import re

# Extract unique pairs at each level
level_pairs = defaultdict(set)
for idx, row in deep_chains.iterrows():
    path = row['Recursive_Path']
    # Extract pairs from path like "L0:(41, 43) -> L1:(11, 13)"
    matches = re.findall(r'L(\d+):\((\d+), (\d+)\)', path)
    for level, p1, p2 in matches:
        level_pairs[int(level)].add((int(p1), int(p2)))

# Create visualization
max_level = max(level_pairs.keys())
colors = plt.cm.viridis(np.linspace(0, 1, max_level + 1))

y_positions = {}
for level in sorted(level_pairs.keys()):
    pairs = sorted(list(level_pairs[level]))
    for i, pair in enumerate(pairs):
        y_positions[(level, pair)] = i

# Draw nodes
for level, pairs in level_pairs.items():
    pairs_list = sorted(list(pairs))
    y_coords = np.arange(len(pairs_list))
    x_coords = [level] * len(pairs_list)
    
    ax.scatter(x_coords, y_coords, s=200, c=[colors[level]], 
              edgecolors='black', linewidths=2, alpha=0.7, zorder=3)
    
    # Add labels
    for pair, y in zip(pairs_list, y_coords):
        ax.text(level + 0.15, y, f"{pair}", fontsize=8, 
               verticalalignment='center')

# Draw edges (sample to avoid clutter)
for idx, row in deep_chains.head(30).iterrows():  # Limit to 30 for clarity
    path = row['Recursive_Path']
    matches = re.findall(r'L(\d+):\((\d+), (\d+)\)', path)
    
    for i in range(len(matches) - 1):
        level1, p1_1, p2_1 = matches[i]
        level2, p1_2, p2_2 = matches[i + 1]
        
        level1, level2 = int(level1), int(level2)
        pair1 = (int(p1_1), int(p2_1))
        pair2 = (int(p1_2), int(p2_2))
        
        if (level1, pair1) in y_positions and (level2, pair2) in y_positions:
            y1 = y_positions[(level1, pair1)]
            y2 = y_positions[(level2, pair2)]
            ax.plot([level1, level2], [y1, y2], 'gray', alpha=0.3, linewidth=1, zorder=1)

ax.set_xlabel('Recursion Level', fontsize=14, fontweight='bold')
ax.set_ylabel('Twin Pair Index', fontsize=14, fontweight='bold')
ax.set_title('Recursion Flow Network (Depth ≥ 4 Chains, Sample)', fontsize=16, fontweight='bold')
ax.grid(True, alpha=0.3)
ax.set_xticks(range(max_level + 1))
ax.set_xticklabels([f'L{i}' for i in range(max_level + 1)])

plt.tight_layout()
plt.savefig('recursion_network.png', dpi=300, bbox_inches='tight')
print("Saved: recursion_network.png")

plt.show()

print("\n" + "="*60)
print("VISUALIZATION COMPLETE")
print("="*60)
print("Generated 3 visualization files:")
print("  1. recursive_chains_overview.png - Overall statistics")
print("  2. triplet_analysis.png - Triplet involvement details")
print("  3. recursion_network.png - Network flow of recursion paths")
print("="*60)
