# Zippto Night Owl: Are Late-Night Orders Making or Losing Money?

## Project Overview
An end-to-end data analytics project evaluating the profitability of late-night food delivery operations (12 AM–4 AM IST).

The project investigates whether late-night orders generate sufficient contribution to cover delivery and store operating costs.

## Business Problem
Late-night orders may increase order volume but also involve higher rider costs and additional store operating expenses. This project evaluates whether the additional demand is financially sustainable.

## Key Findings
- Night orders contribute 16.89% of delivered orders since launch.
- Night average order value is ₹475.08, compared with ₹575.30 during the day.
- Night on-time delivery rate is 80.31%, compared with 66.58% during the day.
- Night contribution after fixed store costs is negative ₹22.78 per order.
- Free delivery increased night orders per assigned user by 14.85%, but reduced contribution per assigned user by 30.97%.

## Tools Used
- Python
- Pandas
- Streamlit
- Google Colab
- GitHub

## Dashboard
[View Live Dashboard](https://zippto-night-owl-rxzbtahnz9ggbbuyoxeudc.streamlit.app/)

## Recommendation
Avoid unconditional free delivery. Test targeted promotions and minimum-order thresholds while monitoring incremental contribution and customer retention.

## Project Deliverables
- Interactive Streamlit dashboard
- Data cleaning and analysis
- A/B experiment evaluation
- Business recommendations

## M7: AI Judgment and Analytical Limitations

### Where analytical methods helped
- Python and Pandas helped clean duplicate records, standardize city names and convert timestamps into IST.
- Statistical testing and bootstrap confidence intervals helped evaluate whether the free-delivery experiment increased night-order frequency.
- Data analysis helped compare profitability across day and night operations.

### Where human judgment was necessary
- Duplicate order IDs required a business rule to select the preferred source record.
- The 12 AM–4 AM night period was defined explicitly to avoid classification errors.
- Refund records were checked against original order dates to identify pre-launch orders.
- The business recommendation considered contribution and operating costs, not just order growth.

### Limitations
- The analysis covers the available dataset period and may not represent future demand.
- The experiment's weekly lift declined over time, so the initial uplift may not be sustainable.
- The profitability calculation depends on the accuracy and completeness of the supplied cost assumptions.
- The experiment's contribution comparison is before allocation of fixed night-store costs.

### Final Judgment
AI and analytical tools supported data processing and statistical evaluation, but business rules, validation and final recommendations required human judgment. The results suggest that unconditional free delivery should not be expanded without further profitability testing.
