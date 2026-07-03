# UPI Fraud Statistical Analysis

## 1. Problem Statement

UPI transactions are increasing rapidly, creating challenges in detecting fraudulent activities.
This project focuses on analyzing UPI transaction data using statistical techniques to identify fraud patterns, suspicious behaviours, and important fraud signals.

The objective is to understand transaction behaviour, detect risky patterns, and provide business recommendations for fraud prevention.

---

## 2. Dataset Description

Dataset: UPI Fraud Detection Dataset

- Total Records: 26,394
- Total Features: 65
- Target Variable: is_fraud

The dataset contains:
- Transaction details
- Customer information
- Device information
- Location details
- Authentication behaviour
- Account-related information

The target variable represents whether a transaction is fraudulent or legitimate.

---

## 3. Statistical Methods

The following statistical techniques were applied:

- Descriptive Statistics
  - Mean
  - Median
  - Standard Deviation
  - Quartiles
  - Percentiles

- Data Distribution Analysis

- Outlier Detection using IQR method

- Correlation Analysis

- Hypothesis Testing

These methods were used to understand transaction patterns and identify fraud-related signals.

---

## 4. Fraud Signal Findings

The analysis identified several important fraud indicators:

### High Transaction Amount
Large transaction values can indicate suspicious activity.

### Unusual Device Usage
Transactions from unfamiliar devices require additional verification.

### Suspicious IP Address
Unknown IP addresses may indicate risky transactions.

### Unusual Location
Unexpected transaction locations can be potential fraud signals.

### Rapid Transaction Velocity
Multiple transactions within a short time period indicate suspicious behaviour.

### Failed Authentication Attempts
Repeated authentication failures may indicate unauthorized access.

### New Receiver Accounts
New accounts require closer monitoring due to limited transaction history.

---

## 5. Visual Analysis

The project includes multiple visualizations:

- Fraud Distribution Analysis
- Transaction Amount Analysis
- Correlation Heatmap
- Receiver Account Age Analysis
- Transaction Frequency Analysis

These visualizations help understand fraud patterns and suspicious transaction behaviour.

---

## 6. Business Recommendations

Based on the analysis:

1. Implement real-time fraud monitoring.
2. Enable Multi-Factor Authentication (MFA) for suspicious transactions.
3. Monitor unusual devices, IP addresses, and locations.
4. Detect rapid transaction bursts.
5. Monitor newly created receiver accounts.
6. Use risk-based fraud scoring instead of single-factor detection.
7. Continuously update fraud detection models.

---

## 7. Future Scope

Future improvements include:

- Developing machine learning fraud detection models.
- Building real-time fraud prediction systems.
- Automating fraud alert generation.
- Improving accuracy using advanced feature engineering.
- Deploying the solution as an API or dashboard.
