#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
住宅ローン計算プログラム。

年収900万円、金遣いが荒い人の場合の購入可能なマンション価格を計算します。
元利均等返済方式を使用し、フルローン（頭金なし）を前提としています。

@author 作成者名
@version 1.0
@since 1.0
"""

import locale

# 定数
ANNUAL_INCOME = 9_000_000  # 年収900万円
REPAYMENT_RATIO_CONSERVATIVE = 0.25  # 金遣いが荒い場合の返済比率（25%）
REPAYMENT_RATIO_NORMAL = 0.30  # 通常の返済比率（30%）
INTEREST_RATE = 0.007  # 金利1.0%（年利）
REPAYMENT_YEARS = 35  # 返済期間35年
DOWN_PAYMENT_RATIO = 0.0  # 頭金比率0%（フルローン）

# 税金・社会保険料の定数
SOCIAL_INSURANCE_RATIO = 0.15  # 社会保険料率（健康保険、厚生年金、雇用保険など）約15%

# マンション維持費の定数
MONTHLY_MAINTENANCE_FEE = 20_000  # 月々の管理費・修繕積立金など（円）

# 補助金の定数
SUBSIDY_LOAN_LIMIT = 15_000_000  # 利息補助の対象となる借入額の上限（1500万円）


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
    annual_repayment_capacity = calculate_annual_repayment_capacity()
    monthly_repayment_capacity = annual_repayment_capacity / 12
    
    # 管理費を差し引いた実際のローン返済可能額
    monthly_loan_repayment_capacity = monthly_repayment_capacity - MONTHLY_MAINTENANCE_FEE
    
    print("\n【返済可能額の計算】")
    print(f"年収: {format_currency(ANNUAL_INCOME)}")
    print(f"  - 社会保険料: {format_currency(social_insurance)}")
    print(f"  - 所得税: {format_currency(income_tax)}")
    print(f"  - 住民税: {format_currency(resident_tax)}")
    print(f"手取り収入: {format_currency(take_home_income)}")
    print(f"返済比率（金遣いが荒い場合）: {REPAYMENT_RATIO_CONSERVATIVE * 100:.1f}%（手取り収入に対する比率）")
    print(f"年間返済可能額: {format_currency(annual_repayment_capacity)}")
    print(f"月々返済可能額: {format_currency(monthly_repayment_capacity)}")
    print(f"  - 管理費・修繕積立金: {format_currency(MONTHLY_MAINTENANCE_FEE)}")
    print(f"  - 実際のローン返済可能額: {format_currency(monthly_loan_repayment_capacity)}")
    
    # 借入可能額の計算（補助金を考慮）
    max_loan_amount, monthly_subsidy = calculate_max_loan_amount_with_subsidy(monthly_loan_repayment_capacity)
    
    print("\n【借入可能額の計算】")
    print(f"金利: {INTEREST_RATE * 100:.2f}%（年利）")
    print(f"返済期間: {REPAYMENT_YEARS}年")
    print(f"利息補助: 1500万円を上限に利息分を補助")
    print(f"  - 補助対象上限: {format_currency(SUBSIDY_LOAN_LIMIT)}")
    print(f"  - 月々の補助額: {format_currency(monthly_subsidy)}")
    print(f"  - 年間の補助額: {format_currency(monthly_subsidy * 12)}")
    print(f"最大借入可能額: {format_currency(max_loan_amount)}")
    
    # 購入可能なマンション価格の計算
    max_house_price = calculate_max_house_price(max_loan_amount)
    
    print("\n【購入可能なマンション価格（フルローン）】")
    print(f"頭金比率: {DOWN_PAYMENT_RATIO * 100:.0f}%（フルローン）")
    print(f"最大購入可能価格: {format_currency(max_house_price)}")
    print(f"  - 借入額: {format_currency(max_loan_amount)}（全額借入）")
    print(f"  - 頭金: {format_currency(max_house_price - max_loan_amount)}")
    
    # 実際の返済シミュレーション
    print("\n【返済シミュレーション】")
    simulate_repayment(max_loan_amount)
    
    # 月々の総支出を表示
    monthly_interest_rate = INTEREST_RATE / 12
    repayment_months = REPAYMENT_YEARS * 12
    monthly_repayment = (max_loan_amount * monthly_interest_rate * 
                        (1 + monthly_interest_rate) ** repayment_months / 
                        ((1 + monthly_interest_rate) ** repayment_months - 1))
    print(f"\n【月々の総支出】")
    print(f"  - ローン返済額（補助前）: {format_currency(monthly_repayment)}")
    print(f"  - 利息補助額: {format_currency(monthly_subsidy)}")
    print(f"  - ローン返済額（補助後）: {format_currency(monthly_repayment - monthly_subsidy)}")
    print(f"  - 管理費・修繕積立金: {format_currency(MONTHLY_MAINTENANCE_FEE)}")
    print(f"  - 合計: {format_currency(monthly_repayment - monthly_subsidy + MONTHLY_MAINTENANCE_FEE)}")
    
    # 比較：通常の返済比率の場合
    print("\n【参考：通常の返済比率（30%）の場合】")
    normal_annual_repayment = take_home_income * REPAYMENT_RATIO_NORMAL
    normal_monthly_repayment = normal_annual_repayment / 12
    normal_monthly_loan_repayment = normal_monthly_repayment - MONTHLY_MAINTENANCE_FEE
    normal_max_loan_amount, normal_monthly_subsidy = calculate_max_loan_amount_with_subsidy(normal_monthly_loan_repayment)
    normal_max_house_price = calculate_max_house_price(normal_max_loan_amount)
    print(f"年間返済可能額: {format_currency(normal_annual_repayment)}")
    print(f"月々返済可能額: {format_currency(normal_monthly_repayment)}")
    print(f"  - 管理費・修繕積立金: {format_currency(MONTHLY_MAINTENANCE_FEE)}")
    print(f"  - 実際のローン返済可能額: {format_currency(normal_monthly_loan_repayment)}")
    print(f"  - 月々の利息補助額: {format_currency(normal_monthly_subsidy)}")
    print(f"最大購入可能価格: {format_currency(normal_max_house_price)}")
    print(f"差額: {format_currency(normal_max_house_price - max_house_price)}")


def calculate_take_home_income(annual_income):
    """
    年収から手取り収入を計算します。
    所得税、住民税、社会保険料を差し引いた金額を返します。
    
    Args:
        annual_income (float): 年収（円）
    
    Returns:
        tuple: (手取り収入, 所得税, 住民税, 社会保険料) のタプル
    """
    # 社会保険料の計算（健康保険、厚生年金、雇用保険など）
    social_insurance = annual_income * SOCIAL_INSURANCE_RATIO
    
    # 給与所得控除後の所得金額を計算
    # 年収900万円の場合、給与所得控除額は約195万円
    if annual_income <= 1_800_000:
        deduction = annual_income * 0.4
        if deduction < 550_000:
            deduction = 550_000
    elif annual_income <= 3_600_000:
        deduction = annual_income * 0.3 + 180_000
    elif annual_income <= 6_600_000:
        deduction = annual_income * 0.2 + 540_000
    elif annual_income <= 8_500_000:
        deduction = annual_income * 0.1 + 1_200_000
    else:
        deduction = 1_950_000
    
    taxable_income = annual_income - deduction - social_insurance
    
    # 基礎控除（48万円）
    taxable_income -= 480_000
    if taxable_income < 0:
        taxable_income = 0
    
    # 所得税の計算（簡易計算）
    income_tax = 0
    if taxable_income > 0:
        if taxable_income <= 1_950_000:
            income_tax = taxable_income * 0.05
        elif taxable_income <= 3_300_000:
            income_tax = 1_950_000 * 0.05 + (taxable_income - 1_950_000) * 0.10
        elif taxable_income <= 6_950_000:
            income_tax = 1_950_000 * 0.05 + 1_350_000 * 0.10 + (taxable_income - 3_300_000) * 0.20
        elif taxable_income <= 9_000_000:
            income_tax = 1_950_000 * 0.05 + 1_350_000 * 0.10 + 3_650_000 * 0.20 + (taxable_income - 6_950_000) * 0.23
        else:
            income_tax = 1_950_000 * 0.05 + 1_350_000 * 0.10 + 3_650_000 * 0.20 + 2_050_000 * 0.23 + (taxable_income - 9_000_000) * 0.33
    
    # 住民税の計算（簡易計算：課税所得の10%）
    resident_tax = taxable_income * 0.10
    
    # 手取り収入 = 年収 - 社会保険料 - 所得税 - 住民税
    take_home_income = annual_income - social_insurance - income_tax - resident_tax
    
    return (take_home_income, income_tax, resident_tax, social_insurance)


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


def calculate_annual_repayment_capacity():
    """
    年間返済可能額を計算します。
    金遣いが荒い場合は保守的に手取り収入の25%を返済可能額とします。
    
    Returns:
        float: 年間返済可能額（円）
    """
    take_home_income, _, _, _ = calculate_take_home_income(ANNUAL_INCOME)
    return take_home_income * REPAYMENT_RATIO_CONSERVATIVE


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
    monthly_interest_rate = INTEREST_RATE / 12
    repayment_months = REPAYMENT_YEARS * 12
    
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
    monthly_repayment = (loan_amount * monthly_interest_rate * 
                        (1 + monthly_interest_rate) ** repayment_months / 
                        ((1 + monthly_interest_rate) ** repayment_months - 1))
    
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


if __name__ == "__main__":
    main()
