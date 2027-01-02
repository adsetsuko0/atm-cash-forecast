# EDA Findings

## ATM T1 — Time Series

- The series shows an overall increasing trend.
- A strong repeating pattern is visible, possibly weekly seasonality.
- Several sharp spikes and drops are present.
- Zero values occur on some dates and should be investigated.
- Missing observations are present.

## Initial Conclusion

The ATM time series contains trend, recurring patterns,
and irregular fluctuations. These characteristics should
be considered when selecting forecasting models.

## Comparison of ATM Time Series

### ATM T34
- Strong repeating weekly pattern.
- Slight increasing trend.
- Several sharp spikes and drops.

### ATM T68
- High volatility.
- Increasing overall level.
- Extreme spikes are present.

### ATM T95
- Weekly pattern is less clearly visible.
- A possible change in the series level appears in late 1997.
- Several sharp spikes and drops.

### Comparison Conclusion
Different ATMs show different time series characteristics.
Some have strong recurring patterns, while others are
more volatile or have changes in their overall level.

## Analysis by Day of Week

Average values across all ATM series:

- Monday: 14.21
- Tuesday: 15.05
- Wednesday: 19.61
- Thursday: 27.71
- Friday: 24.34
- Saturday: 12.73
- Sunday: 15.26

### Findings

- Thursday has the highest average value.
- Friday has the second-highest average value.
- Saturday has the lowest average value.
- Values increase noticeably on Wednesday and Thursday.
- A weekly pattern is visible across the dataset.

### Initial Conclusion

Day of week is likely to be an important feature
for the forecasting model.

## Analysis by Month

Average values across all ATM series:

- January: 16.74
- February: 17.91
- March: 18.06
- April: 18.04
- May: 18.94
- June: 18.01
- July: 18.64
- August: 18.97
- September: 18.48
- October: 18.85
- November: 18.36
- December: 20.37

### Findings

- December has the highest average value.
- January has the lowest average value.
- Monthly averages vary, but differences are relatively moderate.
- The dataset covers only two years, so annual seasonality
  requires further investigation.

### Initial Conclusion

Month of year may be a useful forecasting feature,
but its effect should be validated separately.

## Distribution of Average Withdrawals Across ATMs

- Number of ATMs: 111
- Overall mean: 18.45
- Standard deviation: 5.30
- Minimum ATM mean: 7.83
- Median ATM mean: 18.10
- Maximum ATM mean: 38.10
- Most ATM averages are concentrated between 15 and 22.

### Findings

- Average withdrawal levels vary considerably across ATMs.
- The distribution has a right tail.
- A small number of ATMs have unusually high average values.
- Some ATMs have substantially lower average values.

### Initial Conclusion

ATM-specific characteristics may be important
for forecasting. Further analysis should identify
ATMs with unusually high and low average demand.

## ATMs with Lowest and Highest Average Demand

### Lowest Average Demand
- T103: 7.83
- T81: 8.02
- T27: 8.54
- T9: 8.68
- T55: 9.06

### Highest Average Demand
- T1: 28.82
- T47: 28.82
- T24: 29.07
- T34: 30.20
- T68: 38.10

### Findings

- T68 has the highest average demand across all ATMs.
- T103 has the lowest average demand.
- There is substantial variation in average demand between ATMs.

### Initial Conclusion

ATM identity should be considered during feature engineering.
A forecasting model may benefit from ATM-specific features.

## Missing Values Over Time

### Findings

- June 1997 has the highest missing rate: 13.69%.
- May 1996: 5.23%.
- November 1997: 5.02%.
- April 1997: 3.84%.
- November 1996: 3.69%.
- Most other months have missing rates around 0.5–1.5%.

### Initial Conclusion

Missing values are not uniformly distributed over time.
June 1997 requires further investigation before selecting
an imputation strategy.

The first and last months are incomplete because the
dataset starts and ends mid-month.

### Investigation of June 1997 Missing Values

- Total missing observations: 456.
- All 111 ATMs are affected.
- The highest number of missing values for one ATM is 7.
- Missing values are spread across the entire ATM network.

### Conclusion

The missing values in June 1997 are not concentrated
in a small group of ATMs.

This may indicate a broader data collection or recording
issue. The actual cause is unknown and requires further
investigation.

### Detailed Investigation of June 1997

Missing values are heavily concentrated on four dates:

- June 13: 108 missing values.
- June 14: 111 missing values.
- June 20: 108 missing values.
- June 21: 111 missing values.

These four dates account for 438 of 456 missing
observations in June (approximately 96.1%).

### Conclusion

Missing values show a synchronized pattern across
almost the entire ATM network on four specific dates.

A shared data collection or recording issue is a
possible explanation, but the actual cause is unknown.

### Weekday Pattern in Missing Values

The four dates with the highest number of missing
observations fall on Friday and Saturday:

- June 13, 1997: Friday — 108 missing values.
- June 14, 1997: Saturday — 111 missing values.
- June 20, 1997: Friday — 108 missing values.
- June 21, 1997: Saturday — 111 missing values.

The missing values are concentrated on the same
two weekdays across two consecutive weeks.

### Conclusion

This pattern may indicate a recurring data collection
or recording issue affecting the ATM network.

The underlying cause cannot be established from
the dataset alone.

## Analysis of Zero Values

- Total zero values: 419.
- Saturday: 298 (71.1%).
- Sunday: 65 (15.5%).
- Friday: 36 (8.6%).
- Monday: 6.
- Tuesday: 6.
- Wednesday: 5.
- Thursday: 3.

### Findings

- Most zero values occur on Saturdays.
- Approximately 86.6% of all zero values occur
  on Saturdays and Sundays.
- Zero values are not evenly distributed across
  weekdays.

### Initial Conclusion

Zero values may reflect recurring differences
in ATM usage during weekends.

They should not be automatically treated as missing
values or removed during data cleaning.

### Saturday Zero Values Across ATMs

- 91 out of 111 ATMs have at least one zero value
  on Saturday.
- 20 ATMs have no Saturday zero values.
- Approximately 82% of ATMs are affected.

The highest counts of Saturday zero values are:

- T31: 11
- T48: 9
- T41: 8
- T8: 8
- T91: 8

### Conclusion

Saturday zero values are widespread across the ATM network,
rather than being limited to a few individual ATMs.

This pattern may reflect recurring weekend demand
characteristics, but the underlying reason is unknown.

## Outlier Analysis

### Global IQR Method

- Global upper threshold: 57.60.
- Total potential outliers: 261.
- ATMs with at least one outlier: 39 out of 111.
- ATMs without outliers: 72.

The highest number of global outliers was found in:
- T68: 37
- T52: 32
- T1: 21
- T34: 21
- T47: 21

### ATM-Specific IQR Method

The IQR threshold was calculated separately
for each ATM.

- Total potential outliers: 66.

The highest counts were:
- T81: 4
- T60: 4
- T67: 4
- T64: 3
- T84: 3
- T99: 3

### Comparison and Conclusion

The global IQR method identified 261 potential outliers,
while the ATM-specific method identified only 66.

This indicates that differences in normal demand levels
between ATMs affect global outlier detection.

ATM-specific thresholds may provide a more appropriate
way to identify unusual observations.

Outliers should not be automatically removed because
some high values may represent genuine demand spikes.

## Volatility Analysis Across ATMs

Standard deviation was calculated separately
for each ATM.

### Highest Volatility

- T52: 15.39
- T19: 13.30
- T83: 13.19
- T24: 12.43
- T34: 12.42

### Lowest Volatility

- T103: 3.14
- T55: 3.27
- T27: 3.28
- T9: 3.40
- T71: 3.71

### Findings

- Volatility varies considerably across ATMs.
- T52 has the highest standard deviation.
- T103 has the lowest standard deviation.
- Different ATMs may require different forecasting approaches.

### Initial Conclusion

ATM-specific volatility should be considered
during model evaluation.

A single forecasting model may perform differently
across ATMs with different demand characteristics.