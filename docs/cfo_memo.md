# CFO Decision Memo: Night Owl (00:00-04:00 IST)

**Decision**: Charge the **Rs 25 night delivery fee** to all users, **keep Bengaluru open**, **put Mumbai on 4-week probation** (pause if orders per store per night stay below its fee break-even, ~37, for 2 consecutive weeks), and **pause night delivery in Gurugram and Hyderabad**.

## Why (3 Evidence Points)
1. **Night loses money today**: Night orders lose **Rs 21.52/order** (day earns **Rs 97.17**). Only **1 of 16** night stores is profitable over 8 weeks because fixed store cost is **Rs 70.23/order** against **Rs 48.71** margin before store cost.
2. **Free delivery lowers night profit and its lift is fading**: Night-order lift fell from **37%** in Week 1 to **0%** in Week 8; night CM0 fell **Rs 12.48/user** (`p_holm = 4.4e-47`). Total CM0/user fell **Rs 7.47** (raw `p = 0.020`, `p_holm = 0.10`, not significant at 5% after Holm correction).
3. **No daytime habit spillover**: Night adopters did not increase daytime orders relative to non-adopters (`diff = -0.053` orders/user, `p-value = 0.089`).

## Counter-Argument: Does 85.7% Night Repeat Prove a Habit?
No. Conditioning on users who placed at least one night order selects heavy users rather than proving causality. Randomized free-delivery lift faded to near zero by Week 8, and night adopters showed no daytime order lift.

## Key Risks & Mumbai Probation
- **Mumbai is near break-even**: At 93.1% volume retention with the Rs 25 fee, Bengaluru earns **Rs 64,473** in Weeks 1-8 (**Rs 21,242** in Weeks 5-8), while Mumbai earns only **Rs 2,174** in Weeks 1-8 and **-Rs 2,862** in Weeks 5-8. Combined BLR+MUM breaks even near **87.4%** retention.
- **Unobserved churn & experiment scope**: Closing Gurugram/Hyderabad may lose multi-band customers (untested), and the A/B test compared free delivery vs. Rs 25 fee rather than removing night service.
- **Refund sensitivity**: Baseline margin excludes refunds; deducting full refunds yields **-Rs 34.44/order** at night.

## 4-Week Probation Trigger (Mumbai)
Pause any Mumbai night store whose volume stays below its **Rs 25-fee break-even (~37 orders/store/night, the volume needed to cover the Rs 2,300 nightly store cost)** for **2 consecutive weeks**.
