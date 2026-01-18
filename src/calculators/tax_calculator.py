#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
税金計算モジュール。

年収から手取り収入を計算する機能を提供します。
"""

from ..constants import SOCIAL_INSURANCE_RATIO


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


def calculate_annual_repayment_capacity(annual_income, repayment_ratio):
    """
    年間返済可能額を計算します。
    
    Args:
        annual_income (float): 年収（円）
        repayment_ratio (float): 返済比率
    
    Returns:
        float: 年間返済可能額（円）
    """
    take_home_income, _, _, _ = calculate_take_home_income(annual_income)
    return take_home_income * repayment_ratio
