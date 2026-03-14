import sys 
import pandas as pd 


state =sys.argv[1:]

df = pd.DataFrame({"zip": [1, 2], "city": ["chicago", "New York"],"state": state})
print(df.head())
df.to_parquet(f"output_{state[0]}.parquet")