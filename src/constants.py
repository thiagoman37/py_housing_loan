#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
定数定義モジュール。

住宅ローン計算に使用する各種定数を定義します。
"""

# 年収・返済比率の定数
ANNUAL_INCOME = 9_000_000  # 年収900万円
REPAYMENT_RATIO_CONSERVATIVE = 0.25  # 金遣いが荒い場合の返済比率（25%）
REPAYMENT_RATIO_NORMAL = 0.30  # 通常の返済比率（30%）

# ローン条件の定数
INTEREST_RATE = 0.007  # 金利0.7%（年利）
REPAYMENT_YEARS = 35  # 返済期間35年
DOWN_PAYMENT_RATIO = 0.0  # 頭金比率0%（フルローン）

# 税金・社会保険料の定数
SOCIAL_INSURANCE_RATIO = 0.15  # 社会保険料率（健康保険、厚生年金、雇用保険など）約15%

# マンション維持費の定数
MONTHLY_MAINTENANCE_FEE = 20_000  # 月々の管理費・修繕積立金など（円）

# 補助金の定数
SUBSIDY_LOAN_LIMIT = 15_000_000  # 利息補助の対象となる借入額の上限（1500万円）
