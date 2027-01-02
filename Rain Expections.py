# Rainy Days Forecast: how likely is a very wet month?

from scipy.stats import binom


# PART 1: Set up the month

days = int(input("How many days in the month? "))

excepted = float(input("How many rainy days do we expect? "))

p = 0 # TODO 1: chance of rain on one day = expected / days

print("Chance of rain on any one day:", round(p, 4))


# PART 2: 12 or more rainy days

p_12_or_more = 0 # TODO 2: 1 - binom.cdf(11, days, p)

print("P(12 or more rainy days):", round(p_12_or_more, 4))


# PART 3: Between 12 and 18 rainy days (both included)

p_12_to_18 = 0 # TODO 3: binom.cdf(18, days, p) - binom.cdf(11, days, p)

print("P(12 to 18 rainy days):", round(p_12_to_18, 4))

 How many days in the month? How many rainy days do we except? Chance of rain on any one day: 0.3333

 P(12 or more rainy days): 0.2761\

 P(12 to 18 rainy days): 0.2754

 #Rainy Days Forecast: how likely is a very wet month?

 from scipy.stats import binom

 # PART 1: Set up the month

 days = int(input("How many days in the month? "))

 expected = float(input("How many rainy days do we expect? "))

 p = expected / days

 print("Chance of rain on any one day:", round(p, 4))


 # PART 2: 12 or more rainy days

 p_12_or_more = 1 - binom.cdf(11, days, p)

 print("P(12 or more rainy days):", round(p_12_or_more, 4))


 # PART 3: Between 12 and 18 rainy days (both included)

 p_12_to_18 = binom.cdf(18, days, p) - binom.cdf(11, days, p)

 print("P(12 to 18 rainy days):", round(p_12_to_18, 4))