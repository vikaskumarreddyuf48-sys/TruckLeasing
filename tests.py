from otree.api import Bot
from TruckLeasing.pages import *


class PlayerBot(Bot):
    def play_round(self):
        # Introduction page with consent
        yield Introduction, {'consent': True}

        # Experiment 1: Interest Rate Decision
        yield Exp1InterestRate, {'exp1_interest_decision': 'Buy'}

        # Experiment 2: Down Payment Decision
        yield Exp2DownPayment, {'exp2_downpayment_decision': 'Lease'}

        # Experiment 3: Payment Period Decision
        yield Exp3PaymentPeriod, {'exp3_payment_decision': 'Buy'}

        # Experiment 4: Instructions
        yield Exp4Instructions

        # Experiment 4: Multi-Period Decision with calculations
        yield Exp4MultiPeriod, {
            # Period 4 (108,000 miles)
            'exp4_period4_buy_cost': 0,
            'exp4_period4_maintenance': 5000,
            'exp4_period4_penalty': 800,  # (108000-100000) * 0.10
            'exp4_period4_total_buy': 5800,
            'exp4_period4_lease_cost': 12000,
            'exp4_period4_lease_penalty': 800,
            'exp4_period4_total_lease': 12800,

            # Period 5 (99,000 miles - within limit)
            'exp4_period5_buy_cost': 0,
            'exp4_period5_maintenance': 5000,
            'exp4_period5_penalty': 0,
            'exp4_period5_total_buy': 5000,
            'exp4_period5_lease_cost': 12000,
            'exp4_period5_lease_penalty': 0,
            'exp4_period5_total_lease': 12000,

            # Period 6 (115,000 miles)
            'exp4_period6_buy_cost': 0,
            'exp4_period6_maintenance': 5000,
            'exp4_period6_penalty': 1500,  # (115000-100000) * 0.10
            'exp4_period6_total_buy': 6500,
            'exp4_period6_lease_cost': 12000,
            'exp4_period6_lease_penalty': 1500,
            'exp4_period6_total_lease': 13500,

            # Period 7 (89,000 miles - within limit)
            'exp4_period7_buy_cost': 0,
            'exp4_period7_maintenance': 5000,
            'exp4_period7_penalty': 0,
            'exp4_period7_total_buy': 5000,
            'exp4_period7_lease_cost': 12000,
            'exp4_period7_lease_penalty': 0,
            'exp4_period7_total_lease': 12000,

            # Period 8 (111,000 miles)
            'exp4_period8_buy_cost': 0,
            'exp4_period8_maintenance': 5000,
            'exp4_period8_penalty': 1100,  # (111000-100000) * 0.10
            'exp4_period8_total_buy': 6100,
            'exp4_period8_lease_cost': 12000,
            'exp4_period8_lease_penalty': 1100,
            'exp4_period8_total_lease': 13100,

            # Period 9 (98,000 miles - within limit)
            'exp4_period9_buy_cost': 0,
            'exp4_period9_maintenance': 5000,
            'exp4_period9_penalty': 0,
            'exp4_period9_total_buy': 5000,
            'exp4_period9_lease_cost': 12000,
            'exp4_period9_lease_penalty': 0,
            'exp4_period9_total_lease': 12000,

            # Period 10 (92,000 miles - within limit)
            'exp4_period10_buy_cost': 0,
            'exp4_period10_maintenance': 5000,
            'exp4_period10_penalty': 0,
            'exp4_period10_total_buy': 5000,
            'exp4_period10_lease_cost': 12000,
            'exp4_period10_lease_penalty': 0,
            'exp4_period10_total_lease': 12000,

            # Totals (including first 3 periods)
            'exp4_total_buy_cost': 194100,  # Sum of all buying costs
            'exp4_total_lease_cost': 131400,  # Sum of all leasing costs
            'exp4_decision': 'Lease'
        }

        # Risk Assessment
        yield RiskAssessment, {
            'risk_item1': 1, 'risk_item2': 1, 'risk_item3': 1, 'risk_item4': 1, 'risk_item5': 1,
            'risk_item6': 2, 'risk_item7': 2, 'risk_item8': 3, 'risk_item9': 3, 'risk_item10': 4,
            'risk_item11': 4, 'risk_item12': 2, 'risk_item13': 3, 'risk_item14': 2, 'risk_item15': 1,
            'risk_item16': 3, 'risk_item17': 4, 'risk_item18': 3, 'risk_item19': 4, 'risk_item20': 4,
            'risk_item21': 3, 'risk_item22': 3, 'risk_item23': 3, 'risk_item24': 2, 'risk_item25': 4
        }

        # Demographics
        yield Demographics, {
            'age': 35,
            'gender': 'Male',
            'occupation': 'Logistics Manager',
            'years_experience': 10,
            'education': 'Bachelor\'s Degree',
            'state': 'TX',
            'zipcode': '75201',
            'industry': 'Transportation/Logistics',
            'income': '$75,000 - $99,999',
            'marital_status': 'Married'
        }

        # Payment Info
        yield PaymentInfo