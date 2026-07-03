"""
================================================================================
FLIPKART USER JOURNEY FUNNEL ANALYSIS
================================================================================
A complete data analytics project that tracks user conversion through an
e-commerce funnel (Visit → Signup → Add to Cart → Purchase) and identifies
revenue-impacting leakage points with data-driven fix recommendations.

Author: Data Analyst
Date: July 2026
Dataset: 50,000 Flipkart-style user sessions
================================================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.rcParams['figure.facecolor'] = '#0d1117'
plt.rcParams['axes.facecolor'] = '#161b22'
plt.rcParams['text.color'] = 'white'
plt.rcParams['axes.labelcolor'] = 'white'
plt.rcParams['xtick.color'] = 'white'
plt.rcParams['ytick.color'] = 'white'

# Flipkart brand colors
FLIPKART_BLUE = '#2874f0'
FLIPKART_YELLOW = '#ffe11b'


def load_data(filepath='data/flipkart_user_sessions.csv'):
    """Load the user session dataset."""
    df = pd.read_csv(filepath, parse_dates=['timestamp'])
    print(f"Loaded {len(df):,} user sessions")
    return df


def calculate_core_funnel(df):
    """Calculate the main funnel metrics."""
    visit = len(df)
    signup = df['signed_up'].sum()
    cart = df['added_to_cart'].sum()
    purchase = df['purchased'].sum()

    stages = ['Visit', 'Signup', 'Add to Cart', 'Purchase']
    counts = [visit, signup, cart, purchase]

    print("\n" + "="*60)
    print("CORE FUNNEL ANALYSIS")
    print("="*60)
    print(f"{'Stage':<20} {'Users':>10} {'Conv Rate':>12} {'Drop-off':>10}")
    print("-"*60)

    for i, (stage, count) in enumerate(zip(stages, counts)):
        conv_rate = (count / visit) * 100
        drop = 0 if i == 0 else ((counts[i-1] - count) / counts[i-1]) * 100
        print(f"{stage:<20} {count:>10,} {conv_rate:>11.2f}% {drop:>9.2f}%")

    revenue = df['order_value'].sum()
    aov = df[df['purchased']]['order_value'].mean()
    print(f"\nTotal Revenue: ₹{revenue:,.0f}")
    print(f"Average Order Value: ₹{aov:.0f}")

    return {
        'stages': stages,
        'counts': counts,
        'revenue': revenue,
        'aov': aov
    }


def calculate_segmented_funnel(df, segment_col):
    """Calculate funnel metrics segmented by a dimension."""
    results = []

    for segment in df[segment_col].unique():
        subset = df[df[segment_col] == segment]
        v = len(subset)
        s = subset['signed_up'].sum()
        c = subset['added_to_cart'].sum()
        p = subset['purchased'].sum()

        results.append({
            'segment': segment,
            'visit': v,
            'signup': s,
            'cart': c,
            'purchase': p,
            'visit_to_signup': (s/v*100) if v > 0 else 0,
            'signup_to_cart': (c/s*100) if s > 0 else 0,
            'cart_to_purchase': (p/c*100) if c > 0 else 0,
            'overall_conv': (p/v*100) if v > 0 else 0
        })

    return pd.DataFrame(results).sort_values('overall_conv', ascending=False)


def analyze_leakage(funnel_data):
    """Identify the biggest leakage points in the funnel."""
    counts = funnel_data['counts']

    losses = {
        'Visit → Signup': counts[0] - counts[1],
        'Signup → Cart': counts[1] - counts[2],
        'Cart → Purchase': counts[2] - counts[3]
    }

    total_loss = sum(losses.values())

    print("\n" + "="*60)
    print("LEAKAGE POINT ANALYSIS")
    print("="*60)
    print(f"{'Stage Transition':<25} {'Users Lost':>12} {'% of Total':>12}")
    print("-"*60)

    for transition, loss in losses.items():
        pct = (loss / total_loss) * 100
        severity = 'CRITICAL' if pct > 50 else 'HIGH' if pct > 20 else 'MODERATE'
        print(f"{transition:<25} {loss:>12,} {pct:>11.1f}% [{severity}]")

    return losses


def calculate_revenue_impact(df, benchmark_segment, target_segment, 
                              dimension, stage='signup'):
    """Calculate potential revenue from fixing a leakage point."""

    benchmark_df = df[df[dimension] == benchmark_segment]
    target_df = df[df[dimension] == target_segment]

    if stage == 'signup':
        benchmark_rate = benchmark_df['signed_up'].mean()
        target_rate = target_df['signed_up'].mean()
        target_users = len(target_df)

        additional_signups = target_users * (benchmark_rate - target_rate)

        # Apply target's downstream rates
        target_cart_rate = target_df[target_df['signed_up']]['added_to_cart'].mean()
        target_purchase_rate = target_df[target_df['added_to_cart']]['purchased'].mean()

        additional_purchases = additional_signups * target_cart_rate * target_purchase_rate

    aov = df[df['purchased']]['order_value'].mean()
    additional_revenue = additional_purchases * aov

    return {
        'additional_signups': additional_signups,
        'additional_purchases': additional_purchases,
        'additional_revenue': additional_revenue
    }


def generate_fix_recommendations(df, device_results, traffic_results):
    """Generate data-driven fix recommendations."""

    aov = df[df['purchased']]['order_value'].mean()

    # Find worst performers
    worst_device = device_results.loc[device_results['overall_conv'].idxmin()]
    best_device = device_results.loc[device_results['overall_conv'].idxmax()]

    worst_traffic = traffic_results.loc[traffic_results['overall_conv'].idxmin()]
    best_traffic = traffic_results.loc[traffic_results['overall_conv'].idxmax()]

    # Calculate revenue impacts
    mobile_fix = calculate_revenue_impact(
        df, best_device['segment'], worst_device['segment'], 'device', 'signup'
    )

    recommendations = [
        {
            'priority': 1,
            'title': f'Fix {worst_device["segment"]} Signup Friction',
            'problem': f'{worst_device["segment"]} signup rate is {worst_device["visit_to_signup"]:.1f}% '
                      f'vs {best_device["segment"]} {best_device["visit_to_signup"]:.1f}% — '
                      f'{worst_device["visit"]/len(df)*100:.0f}% of all traffic is on {worst_device["segment"]}',
            'impact': f'Potential revenue gain: ₹{mobile_fix["additional_revenue"]:,.0f}',
            'actions': [
                'Implement One-Tap Google/Phone OTP signup',
                'Reduce form fields from 5 to 2',
                'Add guest checkout option'
            ]
        },
        {
            'priority': 2,
            'title': f'Optimize {worst_traffic["segment"]} Traffic',
            'problem': f'{worst_traffic["segment"]} has lowest conversion ({worst_traffic["overall_conv"]:.2f}%) '
                      f'and worst drop-offs at every stage',
            'impact': f'{worst_traffic["segment"]} users: {worst_traffic["visit"]:,} sessions '
                     f'but only {worst_traffic["purchase"]:.0f} purchases',
            'actions': [
                'Create dedicated landing pages for social campaigns',
                'Retarget cart abandoners with WhatsApp reminders',
                'Improve mobile product page load speed (<2s)'
            ]
        },
        {
            'priority': 3,
            'title': 'Reduce Cart Abandonment',
            'problem': f'{((df["added_to_cart"].sum() - df["purchased"].sum()) / df["added_to_cart"].sum() * 100):.1f}% '
                      f'of users who add to cart never purchase',
            'impact': f'{df["added_to_cart"].sum() - df["purchased"].sum():,} lost purchases = '
                     f'₹{(df["added_to_cart"].sum() - df["purchased"].sum()) * aov:,.0f} in missed revenue',
            'actions': [
                'Simplify checkout to 1-page flow',
                'Add UPI/Wallet payment as default',
                'Send cart recovery SMS within 30 minutes'
            ]
        }
    ]

    print("\n" + "="*60)
    print("FIX RECOMMENDATIONS")
    print("="*60)

    for rec in recommendations:
        print(f"\n#{rec['priority']}: {rec['title']}")
        print(f"Problem: {rec['problem']}")
        print(f"Impact: {rec['impact']}")
        print("Actions:")
        for action in rec['actions']:
            print(f"  • {action}")

    return recommendations


def create_dashboard(df, funnel_data, device_results, traffic_results, 
                     leakage, recommendations, output_path='outputs/dashboard.png'):
    """Create the complete visualization dashboard."""

    fig = plt.figure(figsize=(18, 24), facecolor='#0d1117')

    # --- PLOT 1: Main Funnel ---
    ax1 = fig.add_axes([0.05, 0.72, 0.55, 0.25], facecolor='#0d1117')
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis('off')

    ax1.text(5, 9.5, 'FLIPKART USER JOURNEY FUNNEL', fontsize=20, fontweight='bold', 
             color='white', ha='center')
    ax1.text(5, 8.9, '50,000 Sessions | June 2026', fontsize=12, color='#8b949e', ha='center')

    stages = funnel_data['stages']
    counts = funnel_data['counts']
    max_width = 8

    for i, (stage, count) in enumerate(zip(stages, counts)):
        y = 7.5 - i * 2.2
        width = (count / max(counts)) * max_width
        color = FLIPKART_BLUE if i in [0, 3] else '#3b82f6'

        rect = FancyBboxPatch((5 - width/2, y - 0.6), width, 1.2,
                              boxstyle="round,pad=0.05", 
                              facecolor=color, edgecolor=FLIPKART_YELLOW, linewidth=2)
        ax1.add_patch(rect)

        ax1.text(5, y, stage, fontsize=13, fontweight='bold', color='white', ha='center', va='center')
        ax1.text(5, y - 0.35, f'{count:,} users', fontsize=10, color='#e6edf3', ha='center')

        conv_rate = (count / counts[0]) * 100
        ax1.text(1.2, y, f'{conv_rate:.1f}%', fontsize=14, fontweight='bold', 
                color='#58a6ff', ha='center')

        if i > 0:
            drop = ((counts[i-1] - count) / counts[i-1]) * 100
            ax1.text(8.8, y + 1.1, f'↓ {drop:.1f}% drop', fontsize=10, 
                    color='#f85149', ha='center')

    # Revenue box
    rev_box = FancyBboxPatch((6.5, 0.3), 3, 1.2, boxstyle="round,pad=0.1",
                             facecolor='#238636', edgecolor='#3fb950', linewidth=2)
    ax1.add_patch(rev_box)
    ax1.text(8, 1.1, f'₹{funnel_data["revenue"]:,.0f}', fontsize=16, 
            fontweight='bold', color='white', ha='center')
    ax1.text(8, 0.6, 'Total Revenue', fontsize=10, color='#8b949e', ha='center')

    # --- PLOT 2: By Device ---
    ax2 = fig.add_axes([0.62, 0.72, 0.35, 0.25], facecolor='#161b22')
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis('off')
    ax2.text(5, 9.5, 'BY DEVICE', fontsize=14, fontweight='bold', color='white', ha='center')

    colors = ['#f85149', '#58a6ff', '#a371f7']
    for i, row in device_results.iterrows():
        y = 7.5 - i * 2.8
        bar_width = (row['overall_conv'] / device_results['overall_conv'].max()) * 6
        ax2.barh(y, 6, height=0.6, left=2, color='#30363d', alpha=0.5)
        ax2.barh(y, bar_width, height=0.6, left=2, color=colors[i], alpha=0.85)
        ax2.text(1.5, y, row['segment'], fontsize=11, color='white', ha='right', va='center')
        ax2.text(2 + bar_width + 0.2, y, f'{row["overall_conv"]:.2f}%', 
                fontsize=11, fontweight='bold', color=colors[i], ha='left')

    # --- PLOT 3: By Traffic Source ---
    ax3 = fig.add_axes([0.05, 0.42, 0.45, 0.26], facecolor='#161b22')
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 10)
    ax3.axis('off')
    ax3.text(5, 9.5, 'BY TRAFFIC SOURCE', fontsize=14, fontweight='bold', color='white', ha='center')

    src_colors = ['#238636', '#58a6ff', '#a371f7', '#d29922', '#8b949e', '#f85149']
    for i, row in traffic_results.iterrows():
        y = 8.0 - i * 1.5
        bar_width = (row['overall_conv'] / traffic_results['overall_conv'].max()) * 5.5
        ax3.barh(y, 5.5, height=0.5, left=2.5, color='#30363d', alpha=0.5)
        ax3.barh(y, bar_width, height=0.5, left=2.5, color=src_colors[i], alpha=0.85)
        ax3.text(2.3, y, row['segment'].replace(' ', '\n'), fontsize=9, color='white', ha='right', va='center')
        ax3.text(2.5 + bar_width + 0.15, y, f'{row["overall_conv"]:.2f}%', 
                fontsize=10, fontweight='bold', color=src_colors[i], ha='left')

    # --- PLOT 4: Leakage Analysis ---
    ax4 = fig.add_axes([0.52, 0.42, 0.45, 0.26], facecolor='#161b22')
    ax4.set_xlim(0, 10)
    ax4.set_ylim(0, 10)
    ax4.axis('off')
    ax4.text(5, 9.5, 'LEAKAGE POINT ANALYSIS', fontsize=14, fontweight='bold', color='white', ha='center')

    transitions = list(leakage.keys())
    losses = list(leakage.values())
    total_loss = sum(losses)

    for i, (trans, loss) in enumerate(zip(transitions, losses)):
        y = 7.5 - i * 2.5
        pct = (loss / total_loss) * 100
        severity_color = '#f85149' if pct > 50 else '#d29922' if pct > 20 else '#58a6ff'
        severity_text = 'CRITICAL' if pct > 50 else 'HIGH' if pct > 20 else 'MODERATE'

        box = FancyBboxPatch((1, y - 0.8), 8, 1.6, boxstyle="round,pad=0.1",
                             facecolor='#21262d', edgecolor=severity_color, linewidth=2)
        ax4.add_patch(box)
        ax4.text(1.5, y + 0.3, trans, fontsize=12, fontweight='bold', color='white', ha='left')
        ax4.text(1.5, y - 0.2, f'{loss:,} users lost', fontsize=10, color='#8b949e', ha='left')
        ax4.text(8.5, y + 0.3, f'{pct:.1f}%', fontsize=14, fontweight='bold', 
                color=severity_color, ha='right')
        ax4.text(8.5, y - 0.2, severity_text, fontsize=9, color=severity_color, ha='right')

    # --- PLOT 5: Recommendations ---
    ax5 = fig.add_axes([0.05, 0.05, 0.92, 0.33], facecolor='#0d1117')
    ax5.set_xlim(0, 10)
    ax5.set_ylim(0, 10)
    ax5.axis('off')
    ax5.text(5, 9.5, 'FIX RECOMMENDATIONS', fontsize=16, fontweight='bold', color='white', ha='center')
    ax5.text(5, 9.0, 'Data-Driven Action Items to Reduce Funnel Leakage', 
            fontsize=11, color='#8b949e', ha='center')

    for i, rec in enumerate(recommendations):
        x = 0.5 + i * 3.2
        y = 7.5

        card = FancyBboxPatch((x, y - 3.8), 3.0, 4.0, boxstyle="round,pad=0.15",
                              facecolor='#161b22', edgecolor='#30363d', linewidth=1.5)
        ax5.add_patch(card)

        ax5.text(x + 1.5, y - 0.3, rec['title'], fontsize=11, fontweight='bold', 
                color='#58a6ff', ha='center', va='top')
        ax5.text(x + 0.15, y - 0.9, 'Problem:', fontsize=9, fontweight='bold', 
                color='#f85149', ha='left')
        ax5.text(x + 0.15, y - 1.3, rec['problem'], fontsize=8, color='#c9d1d9', 
                ha='left', va='top', wrap=True, linespacing=1.5)
        ax5.text(x + 0.15, y - 2.3, 'Impact:', fontsize=9, fontweight='bold', 
                color='#d29922', ha='left')
        ax5.text(x + 0.15, y - 2.7, rec['impact'], fontsize=8, color='#c9d1d9', ha='left', va='top')
        ax5.text(x + 0.15, y - 3.2, 'Actions:', fontsize=9, fontweight='bold', 
                color='#3fb950', ha='left')
        for j, action in enumerate(rec['actions']):
            ax5.text(x + 0.15, y - 3.5 - j*0.3, action, fontsize=8, color='#8b949e', ha='left')

    plt.savefig(output_path, dpi=150, bbox_inches='tight', facecolor='#0d1117')
    plt.close()
    print(f"\nDashboard saved to: {output_path}")


def main():
    """Run the complete analysis pipeline."""
    print("="*60)
    print("FLIPKART USER JOURNEY FUNNEL ANALYSIS")
    print("="*60)

    # Step 1: Load data
    df = load_data()

    # Step 2: Core funnel
    funnel_data = calculate_core_funnel(df)

    # Step 3: Segmented analysis
    print("\n" + "="*60)
    print("SEGMENTED FUNNEL ANALYSIS")
    print("="*60)

    device_results = calculate_segmented_funnel(df, 'device')
    print("\nBy Device:")
    print(device_results[['segment', 'visit', 'visit_to_signup', 'signup_to_cart', 
                          'cart_to_purchase', 'overall_conv']].to_string(index=False))

    traffic_results = calculate_segmented_funnel(df, 'traffic_source')
    print("\nBy Traffic Source:")
    print(traffic_results[['segment', 'visit', 'visit_to_signup', 'signup_to_cart', 
                           'cart_to_purchase', 'overall_conv']].to_string(index=False))

    # Step 4: Leakage analysis
    leakage = analyze_leakage(funnel_data)

    # Step 5: Recommendations
    recommendations = generate_fix_recommendations(df, device_results, traffic_results)

    # Step 6: Create dashboard
    create_dashboard(df, funnel_data, device_results, traffic_results, 
                     leakage, recommendations)

    print("\n" + "="*60)
    print("ANALYSIS COMPLETE")
    print("="*60)


if __name__ == "__main__":
    main()
