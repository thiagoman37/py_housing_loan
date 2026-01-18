# 住宅ローン計算プログラム

年収900万円、金遣いが荒い人の場合の購入可能なマンション価格を計算するPythonプログラムです。
元利均等返済方式を使用し、フルローン（頭金なし）を前提としています。

## 機能

- 税金・社会保険料を考慮した手取り収入の計算
- 管理費・修繕積立金を考慮した返済可能額の計算
- 1500万円を上限に利息分を補助する制度を考慮
- 補助金を考慮した最大借入可能額の計算
- 返済シミュレーション

## ファイル構成

```
housing-loan-calculator/
├── README.md
├── requirements.txt
├── .gitignore
├── run.py                    # エントリーポイント
│
├── src/                      # ソースコード
│   ├── __init__.py
│   ├── main.py              # メイン処理
│   ├── constants.py         # 定数定義（年収、金利、返済比率など）
│   ├── display.py           # 表示・フォーマット関数
│   ├── housing_loan_calculator.py  # 元の単一ファイル版（参考用）
│   └── calculators/         # 計算モジュール
│       ├── __init__.py
│       ├── tax_calculator.py        # 税金・手取り計算
│       ├── loan_calculator.py       # ローン計算ロジック
│       └── subsidy_calculator.py    # 補助金計算
│
└── tests/                   # テストコード
    └── __init__.py
```

## 実行方法

```bash
python run.py
```

または、モジュールとして実行：

```bash
python -m src.main
```

## 必要な環境

- Python 3.x

## 設定

`src/constants.py` ファイルで以下の設定を変更できます：

- `ANNUAL_INCOME` - 年収
- `INTEREST_RATE` - 金利（年利）
- `REPAYMENT_YEARS` - 返済期間
- `REPAYMENT_RATIO_CONSERVATIVE` - 保守的な返済比率
- `MONTHLY_MAINTENANCE_FEE` - 月々の管理費
- `SUBSIDY_LOAN_LIMIT` - 補助対象上限額
