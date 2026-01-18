#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ローン計算モジュール。

住宅ローンの借入可能額や返済シミュレーションを計算する機能を提供します。
"""

from ..constants import INTEREST_RATE, REPAYMENT_YEARS


def calculate_max_loan_amount(monthly_repayment):
    """
    月々の返済可能額から最大借入可能額を逆算します。
    元利均等返済の計算式を使用します。
    
    計算式：
    月返済額 = 借入額 × (月利) × (1 + 月利)^返済月数 / ((1 + 月利)^返済月数 - 1)
    
    これを逆算すると：
    借入額 = 月返済額 × ((1 + 月利)^返済月数 - 1) / (月利 × (1 + 月利)^返済月数)
    
    Args:
        monthly_repayment (float): 月々の返済可能額（円）
    
    Returns:
        float: 最大借入可能額（円）
    """
    monthly_interest_rate = INTEREST_RATE / 12  # 月利
    repayment_months = REPAYMENT_YEARS * 12  # 返済月数
    
    numerator = (1 + monthly_interest_rate) ** repayment_months - 1
    denominator = monthly_interest_rate * (1 + monthly_interest_rate) ** repayment_months
    
    return monthly_repayment * (numerator / denominator)


def calculate_monthly_repayment(loan_amount):
    """
    借入額から月々の返済額を計算します。
    元利均等返済方式を使用します。
    
    Args:
        loan_amount (float): 借入額（円）
    
    Returns:
        float: 月々の返済額（円）
    """
    monthly_interest_rate = INTEREST_RATE / 12
    repayment_months = REPAYMENT_YEARS * 12
    
    monthly_repayment = (loan_amount * monthly_interest_rate * 
                        (1 + monthly_interest_rate) ** repayment_months / 
                        ((1 + monthly_interest_rate) ** repayment_months - 1))
    
    return monthly_repayment


def calculate_max_house_price(loan_amount):
    """
    借入可能額から購入可能なマンション価格を計算します。
    フルローンの場合、マンション価格 = 借入額（頭金なし）となります。
    
    Args:
        loan_amount (float): 借入可能額（円）
    
    Returns:
        float: 購入可能なマンション価格（円）
    """
    # フルローンの場合、借入額 = マンション価格
    return loan_amount
