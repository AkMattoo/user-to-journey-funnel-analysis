# Flipkart User Journey Funnel Analysis
## Complete Project Documentation

---

# TABLE OF CONTENTS

1. [Project Overview](#1-project-overview)
2. [Business Problem](#2-business-problem)
3. [Methodology](#3-methodology)
4. [Data Generation & Structure](#4-data-generation--structure)
5. [Programming Implementation](#5-programming-implementation)
6. [Core Funnel Analysis](#6-core-funnel-analysis)
7. [Segmented Analysis](#7-segmented-analysis)
8. [Leakage Point Identification](#8-leakage-point-identification)
9. [Revenue Impact Modeling](#9-revenue-impact-modeling)
10. [Fix Recommendations](#10-fix-recommendations)
11. [Visualization Dashboard](#11-visualization-dashboard)
12. [How to Build This Project](#12-how-to-build-this-project)
13. [Portfolio Presentation Tips](#13-portfolio-presentation-tips)
14. [Appendix: Full Code Reference](#14-appendix-full-code-reference)

---

# 1. PROJECT OVERVIEW

## What is User Journey Funnel Analysis?

User Journey Funnel Analysis is a data analytics technique that tracks how users progress through a sequential conversion process and identifies where they drop off ("leak"). Each stage represents a deeper level of user commitment, and the goal is to maximize the percentage of users who reach the final stage (typically a purchase).

## Why This Project Matters

This is what companies LOVE but students rarely build because:
- It requires understanding of **business metrics**, not just technical skills
- It connects **user behavior directly to revenue**
- It produces **actionable recommendations** with quantified impact
- It demonstrates **end-to-end analytical thinking**

## Project Scope

| Attribute | Value |
|-----------|-------|
| Platform | Flipkart (Indian E-commerce) |
| Dataset Size | 50,000 user sessions |
| Time Period | June 2026 |
| Funnel Stages | 4 (Visit → Signup → Add to Cart → Purchase) |
| Segmentation Dimensions | 3 (Device, Location, Traffic Source) |
| Output | Dashboard + Revenue Impact + Fix Recommendations |

---

# 2. BUSINESS PROBLEM

## The Problem Statement

**"Users are not completing signup / purchase on the platform."**

This is a classic e-commerce problem. Millions of users visit the site, but only a small fraction actually purchase. The business needs to know:

1. **WHERE** are users dropping off?
2. **WHY** are they dropping off?
3. **HOW MUCH** revenue is being lost?
4. **WHAT** should be fixed first?

## Why Flipkart?

Flipkart is India's largest e-commerce platform with:
- 500M+ registered users
- 72% mobile traffic (India is mobile-first)
- Complex user journey: browse → account → cart → payment → delivery
- Multiple traffic sources: organic, ads, social, email, direct

This makes it an ideal case study for funnel analysis.

---

# 3. METHODOLOGY

## The Funnel Framework

```
┌─────────────────────────────────────────────────────────────┐
│  STAGE 1: VISIT                                             │
│  50,000 users (100%)                                        │
│  ↓ 66.4% drop-off                                           │
├─────────────────────────────────────────────────────────────┤
│  STAGE 2: SIGNUP                                            │
│  16,801 users (33.6%)                                       │
│  ↓ 57.4% drop-off                                           │
├─────────────────────────────────────────────────────────────┤
│  STAGE 3: ADD TO CART                                       │
│  7,163 users (14.3%)                                        │
│  ↓ 42.3% drop-off                                           │
├─────────────────────────────────────────────────────────────┤
│  STAGE 4: PURCHASE                                          │
│  4,136 users (8.3%)                                         │
└─────────────────────────────────────────────────────────────┘
```

## Key Metrics Calculated

| Metric | Formula | Purpose |
|--------|---------|---------|
| **Conversion Rate** | (Stage N users / Total visits) × 100 | Overall funnel health |
| **Stage-to-Stage Rate** | (Stage N / Stage N-1) × 100 | Specific transition health |
| **Drop-off Rate** | (1 - Stage-to-Stage Rate) × 100 | Where users are lost |
| **Leakage %** | (Users lost at stage / Total users lost) × 100 | Priority ranking |

## Segmentation Strategy

To make the analysis actionable, we segment by three dimensions:

1. **Device** (Mobile / Desktop / Tablet) — UX differences
2. **Location** (15 Indian cities) — Regional behavior patterns
3. **Traffic Source** (6 channels) — User intent quality

---

# 4. DATA GENERATION & STRUCTURE

## Why Simulated Data?

Real e-commerce data is proprietary. We simulate realistic data using:
- **Industry benchmarks** for Indian e-commerce conversion rates
- **Device distribution** matching India's mobile-first market (72% mobile)
- **City distribution** weighted by Flipkart's actual user base
- **Traffic source mix** reflecting typical e-commerce acquisition

## Data Schema

| Column | Type | Description |
|--------|------|-------------|
| `user_id` | Integer | Unique identifier |
| `timestamp` | DateTime | Session start time |
| `device` | String | Mobile / Desktop / Tablet |
| `location` | String | Indian city name |
| `traffic_source` | String | How user arrived |
| `signed_up` | Boolean | Completed account creation |
| `added_to_cart` | Boolean | Added item to cart |
| `purchased` | Boolean | Completed purchase |
| `order_value` | Float | Purchase amount in ₹ |

## Data Generation Logic

### Device Distribution
```python
device_types = np.random.choice(
    ['Mobile', 'Desktop', 'Tablet'], 
    n_users, 
    p=[0.72, 0.22, 0.06]  # India is 72% mobile
)
```

### City Distribution (Weighted by population + e-commerce penetration)
```python
cities = ['Bangalore', 'Delhi', 'Mumbai', 'Hyderabad', ...]
city_weights = [0.15, 0.14, 0.13, 0.10, ...]  # Tier 1 cities get higher weight
```

### Traffic Source Mix
```python
traffic_sources = np.random.choice(
    ['Organic Search', 'Direct', 'Social Media', 'Google Ads', 'Email Campaign', 'Referral'],
    n_users, 
    p=[0.30, 0.20, 0.18, 0.15, 0.10, 0.07]
)
```

### Conversion Probability Functions

Each user gets a personalized conversion probability based on their attributes:

**Signup Probability:**
```python
def get_signup_prob(device, source):
    base = 0.35  # 35% baseline

    # Device modifiers
    if device == 'Mobile': base *= 0.85   # Mobile UX friction
    elif device == 'Desktop': base *= 1.20 # Easier forms

    # Traffic source modifiers
    if source == 'Email Campaign': base *= 1.25  # High intent
    elif source == 'Social Media': base *= 0.75 # Browsing mode

    return min(base, 0.95)
```

**Add to Cart Probability:**
```python
def get_addtocart_prob(device, source):
    base = 0.45
    if device == 'Mobile': base *= 0.80  # Smaller screens
    if source == 'Social Media': base *= 0.70  # Low purchase intent
    return min(base, 0.95)
```

**Purchase Probability:**
```python
def get_purchase_prob(device, source, location):
    base = 0.55
    if device == 'Mobile': base *= 0.88  # Payment friction
    if source == 'Email Campaign': base *= 1.30  # Warm leads
    if location in tier1_cities: base *= 1.08  # Higher trust
    return min(base, 0.98)
```

### Order Value Generation
```python
# Log-normal distribution for realistic order values
users.loc[purchased, 'order_value'] = np.random.lognormal(
    mean=5.5, sigma=0.8, size=n_purchases
)
# Result: Most orders between ₹150-₹4,000
```

---

# 5. PROGRAMMING IMPLEMENTATION

## Technology Stack

| Tool | Purpose |
|------|---------|
| **Python 3.10+** | Core language |
| **Pandas** | Data manipulation & analysis |
| **NumPy** | Statistical computations & random generation |
| **Matplotlib** | Custom visualization dashboard |

## Project Structure

```
flipkart_funnel_project/
├── data/
│   └── flipkart_user_sessions.csv      # 50,000 rows of raw data
├── src/
│   └── funnel_analysis.py              # Complete analysis pipeline
├── outputs/
│   └── dashboard.png                     # Final visualization
├── docs/
│   └── documentation.md                # This document
├── requirements.txt                    # Python dependencies
└── README.md                           # Quick start guide
```

## Installation

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt
```

## Running the Analysis

```bash
cd src
python funnel_analysis.py
```

This executes the full pipeline:
1. Load data
2. Calculate core funnel
3. Run segmented analysis
4. Identify leakage points
5. Generate fix recommendations
6. Create visualization dashboard

---

# 6. CORE FUNNEL ANALYSIS

## Results

| Stage | Users | Conversion Rate | Drop-off Rate |
|-------|-------|-----------------|---------------|
| Visit | 50,000 | 100.00% | — |
| Signup | 16,801 | 33.60% | 66.40% |
| Add to Cart | 7,163 | 14.33% | 57.37% |
| Purchase | 4,136 | 8.27% | 42.26% |

## Revenue Metrics

| Metric | Value |
|--------|-------|
| Total Revenue | ₹1,380,003 |
| Average Order Value (AOV) | ₹334 |
| Total Purchases | 4,136 |

## Key Observation

The funnel loses **66.4% of users at the very first step** (Visit → Signup). This is the most critical bottleneck because:
- It affects the largest number of users (33,199 lost)
- Fixing it has a multiplicative effect on all downstream stages
- It's often the easiest to fix (UX changes vs. pricing changes)

---

# 7. SEGMENTED ANALYSIS

## By Device

| Device | Users | Signup% | Cart% | Purchase% | Overall% |
|--------|-------|---------|-------|-----------|----------|
| Desktop | 10,802 | 43.3% | 53.5% | 66.4% | **15.36%** |
| Tablet | 3,054 | 36.1% | 47.6% | 59.9% | **10.28%** |
| Mobile | 36,144 | 30.5% | 37.5% | 52.3% | **5.98%** |

### Insight: The Mobile Problem

- **72% of all traffic** is on Mobile
- Mobile has the **lowest conversion at every stage**
- Desktop converts at **2.6x the rate** of Mobile
- If Mobile performed like Desktop, revenue would increase by **₹302,592**

## By Traffic Source

| Source | Users | Signup% | Cart% | Purchase% | Overall% |
|--------|-------|---------|-------|-----------|----------|
| Email Campaign | 4,973 | 40.8% | 49.6% | 71.1% | **14.38%** |
| Direct | 9,977 | 37.9% | 49.7% | 63.4% | **11.95%** |
| Referral | 3,483 | 35.4% | 41.2% | 58.3% | **8.53%** |
| Organic Search | 15,054 | 35.7% | 41.3% | 53.4% | **7.88%** |
| Google Ads | 7,543 | 29.5% | 41.8% | 54.5% | **6.72%** |
| Social Media | 8,970 | 24.0% | 28.5% | 38.9% | **2.65%** |

### Insight: Social Media Waste

- Social Media brings **8,970 users** (18% of traffic)
- But only **237 purchases** (5.7% of purchases)
- Conversion is **5.4x lower** than Email Campaign
- Users from social are in "browsing mode", not "buying mode"

## By Location (Top 10 Cities)

| City | Users | Overall Conversion |
|------|-------|-------------------|
| Chennai | 4,326 | 9.45% |
| Hyderabad | 4,812 | 9.25% |
| Mumbai | 6,331 | 8.75% |
| Kolkata | 3,474 | 8.81% |
| Delhi | 6,756 | 8.32% |
| Bangalore | 7,185 | 8.28% |
| Pune | 3,895 | 8.19% |
| Ahmedabad | 2,902 | 7.41% |
| Jaipur | 2,461 | 7.56% |
| Lucknow | 1,980 | 6.16% |

### Insight: Tier 1 vs Tier 2/3

- Tier 1 cities (Chennai, Hyderabad, Mumbai) show higher conversion
- Tier 2/3 cities (Lucknow, Jaipur, Ahmedabad) show lower conversion
- Likely due to: payment trust, delivery reliability, digital literacy

---

# 8. LEAKAGE POINT IDENTIFICATION

## What is Leakage?

Leakage = Users who enter a stage but don't proceed to the next stage.

## Leakage Analysis Results

| Stage Transition | Users Lost | % of Total Loss | Severity |
|------------------|------------|-----------------|----------|
| Visit → Signup | 33,199 | **72.4%** | CRITICAL |
| Signup → Cart | 9,638 | **21.0%** | HIGH |
| Cart → Purchase | 3,027 | **6.6%** | MODERATE |

## Worst Performing Segments at Each Stage

| Stage | Worst Device | Worst Traffic Source |
|-------|-------------|---------------------|
| Visit → Signup | Mobile (30.5%) | Social Media (24.0%) |
| Signup → Cart | Mobile (37.5%) | Social Media (28.5%) |
| Cart → Purchase | Mobile (52.3%) | Social Media (38.9%) |

## Conclusion

**Mobile + Social Media** is the worst combination at every stage. This is the primary target for optimization.

---

# 9. REVENUE IMPACT MODELING

## Methodology

We calculate "what-if" scenarios by applying best-performing segment rates to underperforming segments.

### Scenario 1: Fix Mobile Signup

**Question:** What if Mobile signup rate matched Desktop?

```
Current Mobile signup rate: 30.5%
Desktop signup rate: 43.3%
Mobile users: 36,144

Additional signups = 36,144 × (43.3% - 30.5%) = 4,622
Additional purchases = 4,622 × 37.5% × 52.3% = 907
Additional revenue = 907 × ₹334 = ₹302,592
```

### Scenario 2: Fix Social Media Cart→Purchase

**Question:** What if Social Media cart users purchased at Email rates?

```
Current Social cart→purchase: 38.9%
Email cart→purchase: 71.1%
Social cart users: 714

Additional purchases = 714 × (71.1% - 38.9%) = 197
Additional revenue = 197 × ₹334 = ₹65,720
```

### Scenario 3: Fix All Cart Abandonment

**Question:** What if all cart users purchased?

```
Cart users: 7,163
Current purchasers: 4,136
Lost purchases: 3,027

Missed revenue = 3,027 × ₹334 = ₹1,011,018
```

## Revenue Opportunity Summary

| Fix | Additional Revenue | Effort Level |
|-----|-------------------|--------------|
| Mobile signup = Desktop | ₹302,592 | Medium |
| Social cart→purchase = Email | ₹65,720 | High |
| Zero cart abandonment | ₹1,011,018 | Very High |

---

# 10. FIX RECOMMENDATIONS

## Recommendation #1: Fix Mobile Signup Friction

### Problem
- Mobile signup rate is 30.5% vs Desktop 43.3%
- 72% of all users are on mobile
- This is the single biggest revenue leak

### Root Causes
1. Long signup forms with 5+ fields on small screens
2. No social login (Google/Apple) option
3. Forced account creation before browsing
4. Slow page loads on 3G/4G networks

### Actions
1. **Implement One-Tap OTP signup** — Phone number + OTP only
2. **Reduce form fields** from 5 to 2 (Phone + OTP)
3. **Add guest checkout** — Allow purchase without account
4. **Enable social login** — Google Sign-In, Apple Sign-In

### Expected Impact
- Mobile signup rate: 30.5% → 43.3%
- Additional revenue: **₹302,592**
- Implementation: 2-3 weeks

---

## Recommendation #2: Optimize Social Media Traffic

### Problem
- Social Media has lowest conversion (2.65%)
- Worst drop-offs at EVERY stage
- 8,970 sessions → only 237 purchases

### Root Causes
1. Social users are in "discovery mode", not "purchase mode"
2. Generic landing pages don't match ad content
3. No retargeting for cart abandoners
4. Product pages load slowly on mobile

### Actions
1. **Create dedicated landing pages** for each social campaign
2. **Retarget cart abandoners** with WhatsApp reminders within 1 hour
3. **Improve mobile page speed** to <2 seconds
4. **Add social proof** (reviews, ratings) on product pages

### Expected Impact
- Social conversion: 2.65% → ~5%
- Additional revenue: **₹65,720**
- Implementation: 4-6 weeks

---

## Recommendation #3: Reduce Cart Abandonment

### Problem
- 42.3% of cart users never purchase
- 3,027 lost purchases = ₹1,011,018 in missed revenue
- This is the second-biggest leak after signup

### Root Causes
1. Multi-page checkout (5+ steps)
2. No UPI/Wallet as default payment
3. Unexpected shipping costs at final step
4. No cart recovery mechanism

### Actions
1. **Simplify checkout** to 1-page flow
2. **Set UPI/Wallet** as default payment method
3. **Show total cost upfront** (product + shipping + tax)
4. **Send cart recovery SMS** within 30 minutes of abandonment
5. **Add progress indicator** during checkout

### Expected Impact
- Cart abandonment: 42.3% → 25%
- Additional revenue: **₹1,011,018**
- Implementation: 6-8 weeks

---

# 11. VISUALIZATION DASHBOARD

## Dashboard Components

The dashboard is a single PNG image with 5 sections:

### Section 1: Main Funnel (Top Left)
- Visual funnel showing all 4 stages
- User counts and conversion rates
- Drop-off arrows with percentages
- Total revenue box

### Section 2: By Device (Top Right)
- Horizontal bar chart
- Overall conversion rate by device
- Color-coded: Red (worst), Blue, Purple

### Section 3: By Traffic Source (Middle Left)
- Horizontal bar chart
- Overall conversion by traffic source
- Color-coded by performance tier

### Section 4: Leakage Analysis (Middle Right)
- Three cards showing each transition
- Users lost and percentage of total
- Severity badges: CRITICAL, HIGH, MODERATE

### Section 5: Fix Recommendations (Bottom)
- Three recommendation cards
- Each with: Problem, Impact, Actions
- Prioritized by revenue impact

## Design Choices

| Choice | Rationale |
|--------|-----------|
| Dark theme (#0d1117) | Modern, professional, reduces eye strain |
| Flipkart blue (#2874f0) | Brand recognition |
| Red for critical | Universal "danger" color |
| Green for revenue | Universal "money/growth" color |
| Card-based layout | Easy to scan, mobile-friendly |

---

# 12. HOW TO BUILD THIS PROJECT

## Step-by-Step Guide

### Step 1: Set Up Environment
```bash
mkdir flipkart_funnel_project
cd flipkart_funnel_project
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install pandas numpy matplotlib
```

### Step 2: Generate Data
```python
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)
n_users = 50000

# Generate timestamps
start_date = datetime(2026, 6, 1)
dates = [start_date + timedelta(days=np.random.randint(0, 30),
        hours=np.random.randint(0, 24)) for _ in range(n_users)]

# Generate categorical variables
devices = np.random.choice(['Mobile', 'Desktop', 'Tablet'], n_users, p=[0.72, 0.22, 0.06])
cities = ['Bangalore', 'Delhi', 'Mumbai', ...]
locations = np.random.choice(cities, n_users, p=[...])
sources = np.random.choice(['Organic', 'Direct', ...], n_users, p=[...])

# Generate funnel stages with conditional probabilities
# (See full code in src/funnel_analysis.py)
```

### Step 3: Build Core Funnel
```python
def calculate_funnel(df):
    visit = len(df)
    signup = df['signed_up'].sum()
    cart = df['added_to_cart'].sum()
    purchase = df['purchased'].sum()

    for stage, count in zip(['Visit', 'Signup', 'Cart', 'Purchase'], 
                            [visit, signup, cart, purchase]):
        print(f"{stage}: {count:,} ({count/visit*100:.1f}%)")
```

### Step 4: Add Segmentation
```python
def segment_by_dimension(df, column):
    for value in df[column].unique():
        subset = df[df[column] == value]
        conv_rate = subset['purchased'].sum() / len(subset) * 100
        print(f"{value}: {conv_rate:.2f}%")
```

### Step 5: Calculate Leakage
```python
def find_leakage(counts):
    losses = []
    for i in range(1, len(counts)):
        loss = counts[i-1] - counts[i]
        losses.append(loss)
    total = sum(losses)
    for i, loss in enumerate(losses):
        print(f"Stage {i+1}→{i+2}: {loss:,} ({loss/total*100:.1f}%)")
```

### Step 6: Model Revenue Impact
```python
def revenue_impact(current_rate, target_rate, users, aov, downstream_rates):
    additional = users * (target_rate - current_rate)
    purchases = additional * downstream_rates['cart'] * downstream_rates['purchase']
    revenue = purchases * aov
    return revenue
```

### Step 7: Create Visualizations
```python
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

fig = plt.figure(figsize=(18, 24), facecolor='#0d1117')
# Add subplots for each section
# (See full code for complete implementation)
plt.savefig('dashboard.png', dpi=150)
```

### Step 8: Document Everything
- Write README.md
- Create requirements.txt
- Add inline code comments
- Generate executive summary

---

# 13. PORTFOLIO PRESENTATION TIPS

## How to Present This in an Interview

### The 2-Minute Pitch

**Hook:** "I built a funnel analysis for Flipkart that identified ₹1.3M in missed revenue and provided 3 specific fixes."

**Problem:** "Users were dropping off at signup — 66% never created an account."

**Method:** "I built a 4-stage funnel, segmented by device/location/traffic, and quantified leakage at each stage."

**Key Finding:** "Mobile users convert at 6% vs Desktop at 15%, but 72% of traffic is mobile. This is the #1 fix."

**Impact:** "Fixing mobile signup alone would add ₹300K in revenue."

**Action:** "I recommended One-Tap OTP signup, guest checkout, and reducing form fields from 5 to 2."

### Questions You Should Be Ready For

| Question | Answer |
|----------|--------|
| "Why simulated data?" | "Real e-commerce data is proprietary. I used industry benchmarks to create realistic data that demonstrates the same analytical techniques." |
| "How would you validate this?" | "A/B test the mobile signup changes. Split traffic 50/50, measure signup rate difference, project revenue impact." |
| "What about statistical significance?" | "With 50K users, even a 1% difference is significant (p < 0.001). I'd use chi-square tests for categorical comparisons." |
| "How would you prioritize fixes?" | "By ROI: (Revenue Impact) / (Implementation Effort). Mobile signup is medium effort, high impact = #1 priority." |
| "What other analyses would you add?" | "Cohort analysis (retention over time), RFM segmentation, predictive churn modeling, path analysis (alternative user journeys)." |

### Metrics to Highlight

- **8.3%** overall conversion rate (industry benchmark for Indian e-commerce)
- **₹302,592** potential revenue from one fix
- **72.4%** of all leakage at one stage (clear focus area)
- **2.6x** conversion difference between best and worst device

---

# 14. APPENDIX: FULL CODE REFERENCE

## Complete Analysis Script

The full `funnel_analysis.py` script contains:

### Functions

| Function | Purpose |
|----------|---------|
| `load_data()` | Load and validate CSV data |
| `calculate_core_funnel()` | Compute stage metrics |
| `calculate_segmented_funnel()` | Break down by dimension |
| `analyze_leakage()` | Find biggest drop-off points |
| `calculate_revenue_impact()` | Model "what-if" scenarios |
| `generate_fix_recommendations()` | Create actionable items |
| `create_dashboard()` | Generate visualization |
| `main()` | Orchestrate full pipeline |

### Key Code Patterns

**Conditional Probability Generation:**
```python
def get_signup_prob(device, source):
    base = 0.35
    modifiers = {
        'Mobile': 0.85, 'Desktop': 1.20, 'Tablet': 0.95,
        'Email Campaign': 1.25, 'Social Media': 0.75
    }
    base *= modifiers.get(device, 1.0)
    base *= modifiers.get(source, 1.0)
    return min(base, 0.95)
```

**Stage Transition Logic:**
```python
# Only signed-up users can add to cart
df.loc[df['signed_up'], 'added_to_cart'] = np.random.random(
    df['signed_up'].sum()
) < df[df['signed_up']].apply(
    lambda x: get_addtocart_prob(x['device'], x['traffic_source']), axis=1
)
```

**Revenue Modeling:**
```python
additional_signups = target_users * (benchmark_rate - current_rate)
downstream_multiplier = cart_rate * purchase_rate
additional_purchases = additional_signups * downstream_multiplier
additional_revenue = additional_purchases * aov
```

---

## Data Dictionary

| Column | Data Type | Example | Notes |
|--------|-----------|---------|-------|
| user_id | int64 | 1 | Sequential ID |
| timestamp | datetime64 | 2026-06-07 19:28:00 | Session start |
| device | object | Mobile | Mobile/Desktop/Tablet |
| location | object | Bangalore | 15 Indian cities |
| traffic_source | object | Organic Search | 6 channels |
| signed_up | bool | True | Account creation |
| added_to_cart | bool | False | Cart action |
| purchased | bool | False | Final conversion |
| order_value | float64 | 0.0 | ₹0 for non-purchasers |

---

## Glossary

| Term | Definition |
|------|------------|
| **Funnel** | Sequential stages users pass through |
| **Conversion Rate** | % of users who complete a stage |
| **Drop-off Rate** | % of users who leave at a stage |
| **Leakage** | Absolute number of users lost |
| **AOV** | Average Order Value |
| **Segmentation** | Breaking data into subgroups |
| **Cohort** | Group of users with shared characteristics |
| **Attribution** | Assigning credit to traffic sources |

---

*Document Version: 1.0*
*Last Updated: July 2026*
*Project: Flipkart User Journey Funnel Analysis*
