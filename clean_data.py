from datetime import datetime
import pandas as pd

tra = pd.read_csv('files/fact_transactions.csv', dtype=str).drop_duplicates()
sup = pd.read_csv('files/dim_supplier.csv')
whs = pd.read_csv('files/dim_warehouse.csv', dtype=str)
prd = pd.read_csv('files/dim_product.csv', dtype=str)

# Dates
def fix_date(value):
    for fmt in ('%Y-%m-%d', '%d-%m-%Y', '%d/%m/%Y', '%d %b %Y'):
        try:
            return datetime.strptime(str(value).strip(), fmt)
        except ValueError:
            pass
    return pd.NaT

tra['txn_date'] = pd.to_datetime(tra['txn_date'].apply(fix_date), errors='coerce')

# IDs
for col in ['product_id', 'supplier_id', 'warehouse_id']:
    tra[col] = tra[col].str.replace(r'[^a-zA-Z0-9]+', '', regex=True).str.upper()

# Transaction type
tra['txn_type'] = (tra['txn_type']
    .str.replace(r'[^a-zA-Z0-9]+', '', regex=True)
    .str.lower()
    .replace({'sl3': 'sale', 'sold': 'sale',
              'po': 'purchase', 'purchs3': 'purchase',
              'rtn': 'return', 'r3turn': 'return'}))

# Numbers: keeps minus signs and decimals
for col in ['quantity', 'unit_price', 'total_amount', 'stock_on_hand']:
    text = tra[col].astype(str).str.replace(',', '', regex=False)
    tra[col] = pd.to_numeric(text.str.extract(r'(-?\d+(?:\.\d+)?)')[0], errors='coerce')

# Flag negatives, then treat negative quantity as a sign error
tra['quantity'] = tra['quantity'].abs()

# Fill quantity only where it is missing or zero
mask = ((tra['quantity'].isna() | (tra['quantity'] == 0))
        & (tra['total_amount'] > 0) & (tra['unit_price'] > 0))
tra.loc[mask, 'quantity'] = (tra.loc[mask, 'total_amount'] / tra.loc[mask, 'unit_price']).round()

tra['quantity'] = tra['quantity'].astype('Int64')   # allows missing values


for i in ['supplier_name','city','state']:
    sup[i] = sup[i].str.replace(r"[^A-Za-z ]+", "", regex=True).str.strip().str.title()

city_change={'Mumbi':'Mumbai','Pun':'Pune','Punee':'Pune'}
sup['city'] = sup['city'].replace(city_change)

state_change = {'Gj':'Gujarat','Tn':'Tamil Nadu','Dl':'Delhi','Ka':'Karnataka'}
sup['state'] = sup['state'].replace(state_change)

sup['rating'] = pd.to_numeric(sup['rating'],errors='coerce')

sup['phone'] = sup['phone'].str.replace(r'[^0-9]+', '', regex=True)

sup.loc[sup['phone'].str.len() < 10,'phone'] = None

dup = prd.duplicated(subset=['product_id'],keep=False)
dup_rec =prd[dup].sort_values(by='product_id',ascending=True)

prd.drop_duplicates(subset=['product_id'],keep='last',inplace=True)


prd['product_name'] = prd['product_name'].str.replace(r'[^A-Za-z0-9]+','',regex=True).str.title().str.strip()
prd['category'] = prd['category'].str.replace(r'[^A-Za-z]+','',regex=True).str.title().str.strip()

category_map = {
    'Personalcare': 'Personal Care',
    'Prsonlcr': 'Personal Care',
    'Grocery': 'Grocery',
    'Hardware': 'Hardware',
    'Hrdwr': 'Hardware',
    'Electronics': 'Electronics',
    'Elctronics': 'Electronics',
    'Stationery': 'Stationery'
}

prd['category'] = prd['category'].map(category_map)

prd['unit_cost' ] = pd.to_numeric(prd['unit_cost'],errors='coerce').astype(float)

prd['selling_price'] = prd['selling_price'].str.replace(r'[^0-9.]+', '', regex=True).str.strip().astype(float)


prd['reorder_level'] = pd.to_numeric(prd['reorder_level'],errors='coerce')

tra = tra.merge(
    prd[['product_id','selling_price','unit_cost']],
    on = 'product_id',
    how = 'left'
)

purchase = (
    (tra['txn_type'] == 'purchase') & 
    (tra['unit_price'].isna()))

tra.loc[purchase,'unit_price'] = (tra.loc[purchase,'unit_price'].fillna(tra.loc[purchase, 'unit_cost']))

sale = (
    (tra['txn_type'] == 'sale') & (tra['unit_price'].isna())
)
tra.loc[sale, 'unit_price'] = (tra.loc[sale, 'unit_price'].fillna(tra['selling_price']))

return_transaction = (
 (tra['txn_type'] == 'return') &  
 (tra['unit_price'].isna())
)

tra.loc[return_transaction,'unit_price'] = (tra.loc[return_transaction,'unit_price'].fillna(tra['selling_price']))

not_match = (
    (tra['txn_type'] == 'return') &
    (tra['unit_price'].notna()) &
    (tra['selling_price'].notna()) &
    (tra['unit_price'] != tra['selling_price'])
)
tra.loc[not_match,'unit_price'] = tra.loc[not_match,'selling_price']


total_amount = (
    (tra['quantity'].notna())  &
    (tra['unit_price'].notna()) &
    (tra['total_amount'].isna())
)

tra.loc[total_amount, 'total_amount'] = (
    tra.loc[total_amount, 'quantity'] *
    tra.loc[total_amount, 'unit_price']
)

tra.to_csv('clean fiels/transactions.csv', index=False)
whs.to_csv('clean fiels/warehouse.csv', index=False)
prd.to_csv('clean fiels/product.csv', index=False)
sup.to_csv('clean fiels/supplier.csv', index=False)