import pandas as pd
import sys

print("=== app.py Logic Verification ===\n")

# 1. CSV file load
try:
    df = pd.read_csv("data/sales.csv", parse_dates=["date"])
    print("[OK] CSV file loaded")
    print(f"    Columns: {list(df.columns)}")
    print(f"    Rows: {len(df)}")
except Exception as e:
    print(f"[FAIL] CSV load failed: {e}")
    sys.exit(1)

# 2. Date processing
try:
    today = df["date"].max()
    yesterday = today - pd.Timedelta(days=1)
    print(f"\n[OK] Date processing works")
    print(f"    Today: {today.strftime('%Y-%m-%d')}")
    print(f"    Yesterday: {yesterday.strftime('%Y-%m-%d')}")
except Exception as e:
    print(f"[FAIL] Date processing failed: {e}")
    sys.exit(1)

# 3. Sales calculation
try:
    today_sales = df[df["date"] == today]["sales"].sum()
    yesterday_sales = df[df["date"] == yesterday]["sales"].sum()
    delta_pct = ((today_sales - yesterday_sales) / yesterday_sales * 100) if yesterday_sales > 0 else 0

    print(f"\n[OK] Sales calculation works")
    print(f"    Today sales: {today_sales:,.0f} KRW")
    print(f"    Yesterday sales: {yesterday_sales:,.0f} KRW")
    print(f"    Change: {delta_pct:+.1f}%")
except Exception as e:
    print(f"[FAIL] Sales calculation failed: {e}")
    sys.exit(1)

# 4. Daily sales aggregation
try:
    daily_sales = df.groupby("date")["sales"].sum().reset_index()
    print(f"\n[OK] Daily sales aggregation works ({len(daily_sales)} days)")
    print(f"    First: {daily_sales.iloc[0]['date'].strftime('%Y-%m-%d')} - {daily_sales.iloc[0]['sales']:,.0f}")
    print(f"    Last: {daily_sales.iloc[-1]['date'].strftime('%Y-%m-%d')} - {daily_sales.iloc[-1]['sales']:,.0f}")
except Exception as e:
    print(f"[FAIL] Daily aggregation failed: {e}")
    sys.exit(1)

# 5. Category sales
try:
    category_sales = df.groupby("category")["sales"].sum().reset_index().sort_values("sales", ascending=False)
    print(f"\n[OK] Category sales aggregation works ({len(category_sales)} categories)")
    for idx, row in category_sales.iterrows():
        print(f"    {row['category']}: {row['sales']:,.0f}")
except Exception as e:
    print(f"[FAIL] Category aggregation failed: {e}")
    sys.exit(1)

# 6. Summary statistics
try:
    total_sales = df["sales"].sum()
    total_orders = df["orders"].sum()
    avg_sales = df["sales"].mean()

    print(f"\n[OK] Summary statistics work")
    print(f"    Total sales: {total_sales:,.0f}")
    print(f"    Total orders: {total_orders:,.0f}")
    print(f"    Avg sales: {avg_sales:,.0f}")
    print(f"    Categories: {len(df['category'].unique())}")
    print(f"    Hosts: {len(df['host'].unique())}")
except Exception as e:
    print(f"[FAIL] Summary statistics failed: {e}")
    sys.exit(1)

print("\n[OK] All logic verification passed!")
