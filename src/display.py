#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
表示・フォーマットモジュール。

計算結果の表示や通貨フォーマットなどの機能を提供します。
"""

import locale

from .constants import (
    ANNUAL_INCOME,
    REPAYMENT_RATIO_CONSERVATIVE,
    REPAYMENT_RATIO_NORMAL,
    INTEREST_RATE,
    REPAYMENT_YEARS,
    DOWN_PAYMENT_RATIO,
    MONTHLY_MAINTENANCE_FEE,
    SUBSIDY_LOAN_LIMIT,
)
from .calculators.tax_calculator import calculate_take_home_income
from .calculators.loan_calculator import calculate_monthly_repayment
from .calculators.subsidy_calculator import calculate_monthly_interest_subsidy


def format_currency(amount):
    """
    数値を日本の通貨フォーマット（円）に変換します。
    
    例：1000000 → "¥1,000,000"
    
    Args:
        amount (float): フォーマットする金額
    
    Returns:
        str: フォーマットされた通貨文字列（例：¥1,000,000）
    """
    # ロケールを日本語に設定
    try:
        locale.setlocale(locale.LC_ALL, 'ja_JP.UTF-8')
    except locale.Error:
        # ロケール設定に失敗した場合は、手動でフォーマット
        return f"¥{amount:,.0f}"
    
    return locale.currency(amount, grouping=True)


def display_basic_info():
    """
    基本情報を表示します。
    年収と金遣いの状況を標準出力に出力します。
    """
    take_home, income_tax, resident_tax, social_insurance = calculate_take_home_income(ANNUAL_INCOME)
    
    print("【基本情報】")
    print(f"年収: {format_currency(ANNUAL_INCOME)}")
    print(f"  - 社会保険料: {format_currency(social_insurance)}")
    print(f"  - 所得税: {format_currency(income_tax)}")
    print(f"  - 住民税: {format_currency(resident_tax)}")
    print(f"手取り収入: {format_currency(take_home)}")
    print("金遣い: 荒い（生活費が高い）")
    print("→ 返済可能額を保守的に設定（手取り収入の25%）")
    print(f"\n【補助制度】")
    print(f"利息補助: 1500万円を上限に利息分を補助")
    print(f"  - 補助対象上限: {format_currency(SUBSIDY_LOAN_LIMIT)}")


def display_repayment_capacity(take_home_income, annual_repayment_capacity, monthly_repayment_capacity):
    """
    返済可能額の計算結果を表示します。
    
    Args:
        take_home_income (float): 手取り収入（円）
        annual_repayment_capacity (float): 年間返済可能額（円）
        monthly_repayment_capacity (float): 月々返済可能額（円）
    """
    print("\n【返済可能額の計算】")
    print(f"年収: {format_currency(ANNUAL_INCOME)}")
    take_home, income_tax, resident_tax, social_insurance = calculate_take_home_income(ANNUAL_INCOME)
    print(f"  - 社会保険料: {format_currency(social_insurance)}")
    print(f"  - 所得税: {format_currency(income_tax)}")
    print(f"  - 住民税: {format_currency(resident_tax)}")
    print(f"手取り収入: {format_currency(take_home_income)}")
    print(f"返済比率（金遣いが荒い場合）: {REPAYMENT_RATIO_CONSERVATIVE * 100:.1f}%（手取り収入に対する比率）")
    print(f"年間返済可能額: {format_currency(annual_repayment_capacity)}")
    print(f"月々返済可能額: {format_currency(monthly_repayment_capacity)}")
    print(f"  - 管理費・修繕積立金: {format_currency(MONTHLY_MAINTENANCE_FEE)}")
    print(f"  - 実際のローン返済可能額: {format_currency(monthly_repayment_capacity - MONTHLY_MAINTENANCE_FEE)}")


def display_loan_amount_info(max_loan_amount, monthly_subsidy):
    """
    借入可能額の情報を表示します。
    
    Args:
        max_loan_amount (float): 最大借入可能額（円）
        monthly_subsidy (float): 月々の補助額（円）
    """
    print("\n【借入可能額の計算】")
    print(f"金利: {INTEREST_RATE * 100:.2f}%（年利）")
    print(f"返済期間: {REPAYMENT_YEARS}年")
    print(f"利息補助: 1500万円を上限に利息分を補助")
    print(f"  - 補助対象上限: {format_currency(SUBSIDY_LOAN_LIMIT)}")
    print(f"  - 月々の補助額: {format_currency(monthly_subsidy)}")
    print(f"  - 年間の補助額: {format_currency(monthly_subsidy * 12)}")
    print(f"最大借入可能額: {format_currency(max_loan_amount)}")


def display_house_price_info(max_house_price, max_loan_amount):
    """
    購入可能なマンション価格の情報を表示します。
    
    Args:
        max_house_price (float): 最大購入可能価格（円）
        max_loan_amount (float): 借入額（円）
    """
    print("\n【購入可能なマンション価格（フルローン）】")
    print(f"頭金比率: {DOWN_PAYMENT_RATIO * 100:.0f}%（フルローン）")
    print(f"最大購入可能価格: {format_currency(max_house_price)}")
    print(f"  - 借入額: {format_currency(max_loan_amount)}（全額借入）")
    print(f"  - 頭金: {format_currency(max_house_price - max_loan_amount)}")


def simulate_repayment(loan_amount):
    """
    返済シミュレーションを実行し、結果を標準出力に表示します。
    月々返済額、年間返済額、総返済額、支払利息総額、初年度の返済内訳を表示します。
    補助金を考慮した実質的な返済額も表示します。
    
    Args:
        loan_amount (float): 借入額（円）
    """
    monthly_interest_rate = INTEREST_RATE / 12
    repayment_months = REPAYMENT_YEARS * 12
    
    # 元利均等返済の月返済額を計算
    monthly_repayment = calculate_monthly_repayment(loan_amount)
    
    # 補助金を計算
    monthly_subsidy = calculate_monthly_interest_subsidy(loan_amount)
    effective_monthly_repayment = monthly_repayment - monthly_subsidy
    
    print(f"借入額: {format_currency(loan_amount)}")
    print(f"月々返済額（補助前）: {format_currency(monthly_repayment)}")
    print(f"月々の利息補助額: {format_currency(monthly_subsidy)}")
    print(f"月々返済額（補助後）: {format_currency(effective_monthly_repayment)}")
    print(f"年間返済額（補助後）: {format_currency(effective_monthly_repayment * 12)}")
    print(f"総返済額（補助後）: {format_currency(effective_monthly_repayment * repayment_months)}")
    print(f"支払利息総額: {format_currency(monthly_repayment * repayment_months - loan_amount)}")
    print(f"受取補助総額: {format_currency(monthly_subsidy * repayment_months)}")
    print(f"実質支払利息総額: {format_currency((monthly_repayment * repayment_months - loan_amount) - (monthly_subsidy * repayment_months))}")
    
    # 初年度と最終年度の返済内訳を表示
    print("\n【返済内訳（初年度）】")
    remaining_principal = loan_amount
    first_year_interest = 0
    first_year_principal = 0
    
    for i in range(12):
        interest = remaining_principal * monthly_interest_rate
        principal = monthly_repayment - interest
        first_year_interest += interest
        first_year_principal += principal
        remaining_principal -= principal
    
    first_year_subsidy = monthly_subsidy * 12
    print(f"利息: {format_currency(first_year_interest)}")
    print(f"利息補助: {format_currency(first_year_subsidy)}")
    print(f"実質利息: {format_currency(first_year_interest - first_year_subsidy)}")
    print(f"元金: {format_currency(first_year_principal)}")
    print(f"合計（補助後）: {format_currency(first_year_interest + first_year_principal - first_year_subsidy)}")


def display_monthly_expenses(max_loan_amount, monthly_subsidy):
    """
    月々の総支出を表示します。
    
    Args:
        max_loan_amount (float): 借入額（円）
        monthly_subsidy (float): 月々の補助額（円）
    """
    monthly_repayment = calculate_monthly_repayment(max_loan_amount)
    
    print(f"\n【月々の総支出】")
    print(f"  - ローン返済額（補助前）: {format_currency(monthly_repayment)}")
    print(f"  - 利息補助額: {format_currency(monthly_subsidy)}")
    print(f"  - ローン返済額（補助後）: {format_currency(monthly_repayment - monthly_subsidy)}")
    print(f"  - 管理費・修繕積立金: {format_currency(MONTHLY_MAINTENANCE_FEE)}")
    print(f"  - 合計: {format_currency(monthly_repayment - monthly_subsidy + MONTHLY_MAINTENANCE_FEE)}")
