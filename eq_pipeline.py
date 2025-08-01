import pandas as pd
from datetime import datetime

# Load input file (NSE Equity Securities)
input_file = "C:/Users/HP/Downloads/Scripmaster.csv"  # use your own path
df = pd.read_csv(input_file)

# Mapping function for product_details_id
def map_product_details(ExchType):
    exch_type = str(ExchType).strip().upper()
    if exch_type == 'C':
        return 'P01'  # Equity
    elif exch_type == 'D':
        return 'P02'  # Derivatives
    elif exch_type == 'U':
        return 'P03'  # Currency
    elif exch_type in ['X', 'Y']:
        return 'P04'  # Commodities
    else:
        return None

# Create the final DataFrame
final_df = pd.DataFrame()

# Custom instrument_id in format IN001, IN002, ...
final_df['instrument_id'] = [f"IN{str(i+1).zfill(3)}" for i in range(len(df))]

final_df['instrument_name'] = df['FullName']
final_df['isin'] = df['ISIN'].astype(str).str.strip()
final_df['nse_code'] = df['Name']
final_df['bse_code'] = df['Scripcode']  # Can keep as-is or set to None if missing
final_df['product_details_id'] = df['ExchType'].apply(map_product_details)
final_df['created_date'] = datetime.now().strftime('%Y-%m-%d')

# Optional: Rearranging or renaming columns to match your target table schema
final_df = final_df[['instrument_id', 'instrument_name', 'isin', 'nse_code', 'bse_code', 'product_details_id', 'created_date']]

# Preview
print(final_df.head())

# Save to CSV or insert into DB
final_df.to_csv("equity_detail_output.csv", index=False)
