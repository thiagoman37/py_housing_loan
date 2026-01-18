#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
補助金計算モジュール。

利息補助の計算機能を提供します。
"""

from ..constants import INTEREST_RATE, SUBSIDY_LOAN_LIMIT
from .loan_calculator import calculate_max_loan_amount


def calculate_monthly_interest_subsidy(loan_amount):
    """
    借入額に対する月々の利息補助額を計算します。
    1500万円を上限に利息分を補助します。
    
    Args:
        loan_amount (float): 借入額（円）
    
    Returns:
        float: 月々の利息補助額（円）
    """
    monthly_interest_rate = INTEREST_RATE / 12
    # 補助対象となる借入額（1500万円を上限）
    subsidized_amount = min(loan_amount, SUBSIDY_LOAN_LIMIT)
    # 補助される利息額
    return subsidized_amount * monthly_interest_rate


def calculate_max_loan_amount_with_subsidy(monthly_repayment):
    """
    補助金を考慮した最大借入可能額を計算します。
    1500万円を上限に利息分を補助するため、反復計算で収束させます。
    
    Args:
        monthly_repayment (float): 月々の返済可能額（円）
    
    Returns:
        tuple: (最大借入可能額, 月々の補助額) のタプル
    """
    # 初期値：補助金なしで計算
    loan_amount = calculate_max_loan_amount(monthly_repayment)
    
    # 反復計算で収束させる（最大100回）
    for _ in range(100):
        # 現在の借入額に対する補助金を計算
        monthly_subsidy = calculate_monthly_interest_subsidy(loan_amount)
        
        # 補助金を考慮した実質返済可能額
        effective_monthly_repayment = monthly_repayment + monthly_subsidy
        
        # 新しい借入可能額を計算
        new_loan_amount = calculate_max_loan_amount(effective_monthly_repayment)
        
        # 収束判定（1円未満の差で収束とみなす）
        if abs(new_loan_amount - loan_amount) < 1:
            break
        
        loan_amount = new_loan_amount
    
    # 最終的な補助額を計算
    final_subsidy = calculate_monthly_interest_subsidy(loan_amount)
    
    return (loan_amount, final_subsidy)
