import sys
import pandas as pd
print ('arguments' ,sys.argv)

month = int(sys.argv[1])

print (f'hello pipeline,month =  {month}')


df = pd.DataFrame({"day":[1,2],"num_pasengeres":[30,80]})
df['month']=month
print(df.head())

df.to_parquet(f'output_{month}.parquet')