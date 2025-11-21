import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("Superstore.csv",encoding="latin1")
print(df)

print(df.head())
print(df.info())
print(df.describe())

df['Order Date']=pd.to_datetime(df['Order Date'])
df['Ship Date']=pd.to_datetime(df['Ship Date'])
print(df)

df['Year']=df['Order Date'].dt.year
df['Month']=df['Order Date'].dt.month
df['Day']=df['Order Date'].dt.day
print(df)

df['Profit_Margin']=df['Profit']/df['Sales']
print(df)

df['Order Date']=pd.to_datetime(df['Order Date'])
df['Year']=df['Order Date'].dt.year
b=df.groupby('Year')['Sales'].sum().reset_index()
x=np.array(b['Year'])
y=np.array(b['Sales'])
fig,ax=plt.subplots()
ax.plot(x,y,marker='o')
ax.set_title('Total sales By Year')
ax.set_xlabel('Year')
ax.set_ylabel('Sales')
plt.grid(True)
plt.show()

b=df.groupby('Region')['Sales'].sum().reset_index()
x=np.array(b['Region'])
y=np.array(b['Sales'])
plt.bar(x,y)
plt.title('Sales By region')
plt.xlabel('SALES')
plt.ylabel('REGION')
plt.show()

product_profit=df.groupby('Product Name')['Profit'].sum().sort_values(ascending=False).head(10)
plt.figure(figsize=(10,6))
product_profit.plot(kind='barh')
plt.title("Top 10 Products By Profit")
plt.xlabel('Product Name')
plt.ylabel('Profit')
plt.xticks(rotation=45,ha='right')
plt.tight_layout()
plt.show()

df['Order Date']=pd.to_datetime(df['Order Date'])
monthly_sales=df.set_index('Order Date').resample('M')['Sales'].sum()
print(monthly_sales)
plt.figure(figsize=(10,6))
plt.plot(monthly_sales.index,monthly_sales.values)
plt.title('Monthly Sales trend')
plt.xlabel('Order Month')
plt.ylabel('Sales')
plt.grid(True)
plt.show()

numeric_cols=['Sales','Profit','Quantity','Discount']
corr=df[numeric_cols].corr()
plt.figure(figsize=(6,5))
plt.matshow(corr,fignum=1)
plt.xticks(range(len(numeric_cols)),numeric_cols,rotation=45)
plt.yticks(range(len(numeric_cols)),numeric_cols)
for(i,j),val in np.ndenumerate(corr):
    plt.text(j,i,f"{val:2f}",ha='center',color='red'if abs (val)>0.5 else'white')
plt.title('Correlation Matrix',pad=20)
plt.show()

a=df.groupby('Segment')['Profit'].sum().reset_index()
x=np.array(a['Segment'])
y=np.array(a['Profit'])
plt.bar(x,y,color='brown')
plt.title('Profit by Customer Segment')
plt.xlabel('Segment')
plt.ylabel('Profit')
plt.show()

df['Order Date']=pd.to_datetime(df['Order Date'])
monthly_sales=df.set_index('Order Date').resample('ME')['Sales'].sum()
print(monthly_sales,"GO")
monthly=monthly_sales.reset_index()
monthly['Date_ordinal']=monthly['Order Date'].map(pd.Timestamp.toordinal)
print(monthly)
X=monthly['Date_ordinal'].values
y=monthly['Sales'].values
print(X,y)
m,c=np.polyfit(X,y,1)
future_ord=np.array([pd.Timestamp.toordinal(monthly['Order Date'].max()+pd.DateOffset(months=i))for i in range(1,13)])
print(future_ord)
future_sales=m*future_ord+c
print(future_sales)

plt.figure(figsize=(10,6))
plt.plot(monthly['Order Date'],y,label='Historical Sales')
plt.plot([pd.Timestamp.fromordinal(int(x))for x in future_ord],future_sales,label="Forecast (Next 12 months)",linestyle='--')
plt.legend()
plt.title('Sales Forecast(Linear)')
plt.xlabel('Date')
plt.ylabel('Sales')
plt.show()















































