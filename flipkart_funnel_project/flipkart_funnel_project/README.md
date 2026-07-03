# Flipkart User Journey Funnel Analysis

A complete data analytics project that tracks user conversion through an e-commerce funnel and identifies revenue-impacting leakage points with data-driven fix recommendations.

## Project Overview

**Problem:** Users are not completing signup/purchase on Flipkart's platform.
**Solution:** Build a funnel analysis model that calculates drop-offs at each stage, segments by device/location/traffic source, identifies the biggest leakage point, and provides quantified fix recommendations.

## Dataset

- **Size:** 50,000 user sessions
- **Time Period:** June 2026
- **Columns:** user_id, timestamp, device, location, traffic_source, signed_up, added_to_cart, purchased, order_value
- **Source:** Simulated realistic Flipkart-style e-commerce data

## Funnel Stages

```
Visit → Signup → Add to Cart → Purchase
```

## Key Results

| Metric | Value |
|--------|-------|
| Total Sessions | 50,000 |
| Signup Rate | 33.6% |
| Add to Cart Rate | 14.3% |
| Purchase Rate | 8.3% |
| Total Revenue | ₹1,380,003 |
| Average Order Value | ₹334 |

## Key Findings

1. **Biggest Leakage:** Visit → Signup (72.4% of all lost users = 33,199 users)
2. **Device Gap:** Mobile has 5.98% conversion vs Desktop 15.36%, but 72% of traffic is mobile
3. **Worst Traffic Source:** Social Media at 2.65% overall conversion
4. **Cart Abandonment:** 42.3% of cart users never purchase

## Revenue Opportunities

| Fix | Potential Revenue Gain |
|-----|----------------------|
| Fix Mobile signup to match Desktop | +₹302,592 |
| Fix Social Media cart→purchase | +₹65,720 |
| Fix all Cart abandonment | +₹1,011,018 |

## Project Structure

```
flipkart_funnel_project/
├── data/
│   └── flipkart_user_sessions.csv    # Raw dataset (50K rows)
├── src/
│   └── funnel_analysis.py            # Main analysis script
├── outputs/
│   └── dashboard.png                 # Visualization dashboard
├── docs/
│   └── documentation.md              # Full project documentation
├── requirements.txt                  # Python dependencies
└── README.md                         # This file
```

## How to Run

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the analysis:
```bash
cd src
python funnel_analysis.py
```

3. View the dashboard in `outputs/dashboard.png`

## Technologies Used

- **Python** - Data processing and analysis
- **Pandas** - Data manipulation
- **NumPy** - Statistical computations
- **Matplotlib** - Data visualization

## Author

Data Analytics Portfolio Project
