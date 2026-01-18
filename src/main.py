#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
住宅ローン計算プログラム - メイン処理。

年収900万円、金遣いが荒い人の場合の購入可能なマンション価格を計算します。
元利均等返済方式を使用し、フルローン（頭金なし）を前提としています。

@author 作成者名
@version 1.0
@since 1.0
"""

from .constants import (
    ANNUAL_INCOME,
    REPAYMENT_RATIO_CONSERVATIVE,
    REPAYMENT_RATIO_NORMAL,
    MONTHLY_MAINTENANCE_FEE,
)
from .calculators.tax_calculator import (
    calculate_take_home_income,
    calculate_annual_repayment_capacity,
)
from .calculators.loan_calculator import calculate_max_house_price
from .calculators.subsidy_calculator import calculate_max_loan_amount_with_subsidy
from .display import (
    display_basic_info,
    display_repayment_capacity,
    display_loan_amount_info,
    display_house_price_info,
    simulate_repayment,
    display_monthly_expenses,
    format_currency,
)


def main():
    """メイン処理"""
    print("==========================================")
    print("住宅ローン計算プログラム")
    print("年収900万円、金遣いが荒い人の場合")
    print("【フルローン（頭金なし）】")
    print("==========================================\n")
    
    # 基本情報の表示
    display_basic_info()
    
    # 返済可能額の計算
    take_home_income, income_tax, resident_tax, social_insurance = calculate_take_home_income(ANNUAL_INCOME)
    annual_repayment_capacity = calculate_annual_repayment_capacity(
        ANNUAL_INCOME, REPAYMENT_RATIO_CONSERVATIVE
    )
    monthly_repayment_capacity = annual_repayment_capacity / 12
    
    # 管理費を差し引いた実際のローン返済可能額
    monthly_loan_repayment_capacity = monthly_repayment_capacity - MONTHLY_MAINTENANCE_FEE
    
    display_repayment_capacity(
        take_home_income,
        annual_repayment_capacity,
        monthly_repayment_capacity
    )
    
    # 借入可能額の計算（補助金を考慮）
    max_loan_amount, monthly_subsidy = calculate_max_loan_amount_with_subsidy(
        monthly_loan_repayment_capacity
    )
    
    display_loan_amount_info(max_loan_amount, monthly_subsidy)
    
    # 購入可能なマンション価格の計算
    max_house_price = calculate_max_house_price(max_loan_amount)
    
    display_house_price_info(max_house_price, max_loan_amount)
    
    # 実際の返済シミュレーション
    print("\n【返済シミュレーション】")
    simulate_repayment(max_loan_amount)
    
    # 月々の総支出を表示
    display_monthly_expenses(max_loan_amount, monthly_subsidy)
    
    # 比較：通常の返済比率の場合
    print("\n【参考：通常の返済比率（30%）の場合】")
    normal_annual_repayment = calculate_annual_repayment_capacity(
        ANNUAL_INCOME, REPAYMENT_RATIO_NORMAL
    )
    normal_monthly_repayment = normal_annual_repayment / 12
    normal_monthly_loan_repayment = normal_monthly_repayment - MONTHLY_MAINTENANCE_FEE
    normal_max_loan_amount, normal_monthly_subsidy = calculate_max_loan_amount_with_subsidy(
        normal_monthly_loan_repayment
    )
    normal_max_house_price = calculate_max_house_price(normal_max_loan_amount)
    print(f"年間返済可能額: {format_currency(normal_annual_repayment)}")
    print(f"月々返済可能額: {format_currency(normal_monthly_repayment)}")
    print(f"  - 管理費・修繕積立金: {format_currency(MONTHLY_MAINTENANCE_FEE)}")
    print(f"  - 実際のローン返済可能額: {format_currency(normal_monthly_loan_repayment)}")
    print(f"  - 月々の利息補助額: {format_currency(normal_monthly_subsidy)}")
    print(f"最大購入可能価格: {format_currency(normal_max_house_price)}")
    print(f"差額: {format_currency(normal_max_house_price - max_house_price)}")


if __name__ == "__main__":
    main()
