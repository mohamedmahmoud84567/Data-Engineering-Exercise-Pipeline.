import pandas as pd
import sqlite3
import os

# 1. محاكاة مرحلة جلب البيانات (Data Ingestion) لبيانات تحتوي على مشاكل جودة
def get_raw_data():
    print("[*] Phase 1: Ingesting raw transactional data...")
    # إنشاء بيانات وهمية تحتوي على أخطاء متعمدة (قيم فارغة وتكرارات وسوالب) لاختبار الجودة
    raw_data = {
        'TransactionID':[101, 102, 103, 104, 101, 105, 106],
        'CustomerID': [1, 2, None, 4, 1, 5, 6],
        'Product': ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Laptop', 'Headphones', 'SmartWatch'],
        'Amount': [1200, -50, 150, 300, 1200, None, 250],
        'Country': ['US', 'UK', 'EG', 'US', 'US', 'FR', 'EG']
    }
    return pd.DataFrame(raw_data)

# 2. مرحلة فحص وإدارة جودة البيانات (Data Quality & Cleaning)
def validate_data_quality(df):
    print("\n[*] Phase 2: Running Data Quality (DQ) checks...")
    initial_rows = len(df)
    
    # الفحص الأول: عزل وحذف السجلات المكررة (Duplicates)
    duplicate_rows = df[df.duplicated(subset=['TransactionID'])]
    if not duplicate_rows.empty:
        print(f" [!] DQ Alert: Found {len(duplicate_rows)} duplicate rows. Removing them...")
    df = df.drop_duplicates(subset=['TransactionID'], keep='first')
    
    # الفحص الثاني: عزل وحذف القيم الفارغة في الأعمدة الحساسة (Nulls)
    null_rows = df[df['CustomerID'].isnull() | df['Amount'].isnull()]
    if not null_rows.empty:
        print(f" [!] DQ Alert: Found {len(null_rows)} rows with missing critical values. Filtering...")
    df = df.dropna(subset=['CustomerID', 'Amount'])
    
    # الفحص الثالث: معالجة القيم المنطقية الخاطئة (مثل المبالغ السالبة)
    negative_amounts = df[df['Amount'] <= 0]
    if not negative_amounts.empty:
        print(f" [!] DQ Alert: Found {len(negative_amounts)} rows with negative amounts. Filtering...")
    df = df[df['Amount'] > 0]
    
    final_rows = len(df)
    print(f"[+] DQ Report: Success. Retained {final_rows}/{initial_rows} high-quality rows.")
    return df

# 3. مرحلة نمذجة وتحميل البيانات (Data Modeling & Ingestion to DB)
def load_to_star_schema(clean_df):
    print("\n[*] Phase 3: Transforming and loading data into Star Schema...")
    db_path = "enterprise_warehouse.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # أ. إنشاء جدول أبعاد العملاء والدول (Dim_Customers)
    dim_customers = clean_df[['CustomerID', 'Country']].drop_duplicates().copy()
    dim_customers['CustomerID'] = dim_customers['CustomerID'].astype(int)
    dim_customers.to_sql('Dim_Customers', conn, if_exists='replace', index=False)
    
    # ب. إنشاء جدول الحقائق والمبيعات الرئيسي (Fact_Transactions)
    fact_transactions = clean_df[['TransactionID', 'CustomerID', 'Product', 'Amount']].copy()
    fact_transactions['CustomerID'] = fact_transactions['CustomerID'].astype(int)
    fact_transactions.to_sql('Fact_Transactions', conn, if_exists='replace', index=False)
    
    print(f"[+] Success: Database '{db_path}' populated. Tables built: Fact_Transactions, Dim_Customers.")
    conn.close()

if __name__ == "__main__":
    # تشغيل خط الأنابيب بالكامل خطوة بخطوة
    raw_df = get_raw_data()
    clean_df = validate_data_quality(raw_df)
    load_to_star_schema(clean_df)
