#!/usr/bin/env python3
"""Compound interest, amortization, and time-value-of-money calculator."""
import sys, math

def compound(principal, rate, periods, n=12):
    return principal * (1 + rate/n) ** (n * periods)

def present_value(future, rate, periods, n=12):
    return future / (1 + rate/n) ** (n * periods)

def annuity_pv(payment, rate, periods):
    if rate == 0: return payment * periods
    return payment * (1 - (1 + rate) ** -periods) / rate

def annuity_fv(payment, rate, periods):
    if rate == 0: return payment * periods
    return payment * ((1 + rate) ** periods - 1) / rate

def mortgage_payment(principal, annual_rate, years):
    r = annual_rate / 12; n = years * 12
    if r == 0: return principal / n
    return principal * r * (1 + r) ** n / ((1 + r) ** n - 1)

def amortization(principal, annual_rate, years):
    pmt = mortgage_payment(principal, annual_rate, years)
    r = annual_rate / 12; balance = principal; schedule = []
    for i in range(1, years * 12 + 1):
        interest = balance * r; princ = pmt - interest
        balance -= princ
        schedule.append({"month": i, "payment": pmt, "principal": princ, "interest": interest, "balance": max(0, balance)})
    return schedule

def rule_of_72(rate): return 72 / (rate * 100) if rate > 0 else float("inf")

def main():
    if len(sys.argv) < 2: print("Usage: compound_calc.py <demo|test>"); return
    if sys.argv[1] == "test":
        assert abs(compound(1000, 0.05, 10) - 1647.01) < 1
        assert abs(present_value(1647, 0.05, 10) - 1000) < 1
        pmt = mortgage_payment(300000, 0.06, 30)
        assert 1700 < pmt < 1900
        sched = amortization(300000, 0.06, 30)
        assert len(sched) == 360; assert sched[-1]["balance"] < 1
        assert sched[0]["interest"] > sched[0]["principal"]  # early = mostly interest
        assert sched[-1]["interest"] < sched[-1]["principal"]  # late = mostly principal
        assert abs(annuity_pv(100, 0.05, 10) - 772.17) < 1
        assert abs(annuity_fv(100, 0.05, 10) - 1257.79) < 1
        assert abs(rule_of_72(0.06) - 12) < 0.5
        print("All tests passed!")
    else:
        print(f"$1000 at 7% for 30 years: ${compound(1000, 0.07, 30):,.2f}")
        print(f"Mortgage $300k at 6%/30yr: ${mortgage_payment(300000, 0.06, 30):,.2f}/mo")

if __name__ == "__main__": main()
