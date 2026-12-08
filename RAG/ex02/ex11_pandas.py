import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).parents[1] / "sample_data/csv"

sample_csv = BASE_DIR / "sample_1.csv"
df = pd.read_csv( sample_csv, encoding="utf-8-sig")
print( df.head(1) )

sample_csv_2 = BASE_DIR / "sample_2.csv"
df_2 = pd.read_csv( sample_csv_2, encoding="utf-8-sig")
print( df_2.head(1) )
print(len(df), len(df_2))

df_3 = pd.concat([df, df_2], ignore_index=True)
print( len(df_3) )
print( df_3.loc[0] )

csv_file = sorted( BASE_DIR.glob("*.csv"))
print( csv_file )

print( sample_csv.name )
print( df.columns )

df = pd.read_csv( sample_csv, encoding="utf-8-sig") \
                        .assign(source=sample_csv.name)
print( df.columns )
print( df.head(1) )
print( df["source"] )

df['test'] = 1234
print( df.columns )
print( df['test'] )
