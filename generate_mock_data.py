import pandas as pd
import os
import random
from datetime import datetime, timedelta

def generate_data(num_files=3, rows_per_file=50):
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(script_dir, 'data', 'input')
    os.makedirs(input_dir, exist_ok=True)

    products = {
        'Laptop': 'Electronics',
        'Mouse': 'Electronics',
        'Keyboard': 'Electronics',
        'Monitor': 'Electronics',
        'Chair': 'Furniture',
        'Desk': 'Furniture',
        'Pen': 'Stationery',
        'Notebook': 'Stationery'
    }
    regions = ['North', 'South', 'East', 'West']

    start_date = datetime.now() - timedelta(days=30)

    for i in range(1, num_files + 1):
        data = []
        for _ in range(rows_per_file):
            prod = random.choice(list(products.keys()))
            data.append({
                'Order ID': f'ORD-{random.randint(1000, 9999)}',
                'Product': prod,
                'Category': products[prod],
                'Amount': round(random.uniform(10.0, 1500.0), 2),
                'Date': (start_date + timedelta(days=random.randint(0, 30))).strftime('%Y-%m-%d'),
                'Region': random.choice(regions)
            })
        
        df = pd.DataFrame(data)
        filename = f'sales_region_{random.choice(regions)}_{i}.xlsx'
        filepath = os.path.join(input_dir, filename)
        df.to_excel(filepath, index=False)
        print(f"Generated {filepath}")

if __name__ == "__main__":
    generate_data()
