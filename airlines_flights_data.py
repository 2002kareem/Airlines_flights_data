#!/usr/bin/env python
# coding: utf-8

# In[1]:


# import libraries
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt 
get_ipython().run_line_magic('matplotlib', 'inline')
import seaborn as sns


# In[2]:


import warnings
warnings.filterwarnings("ignore", category=UserWarning)


# In[3]:


data = pd.read_csv("airlines_flights_data.csv")


# In[4]:


data


# In[5]:


data.drop(columns = "index" , inplace = True)


# In[6]:


data


# In[7]:


data.info()


# In[8]:


data.describe()


# In[9]:


#Max Duration
data[data["duration"]== 49.830000]


# In[10]:


# Min Duration
data[data["duration"]== 0.830000]


# In[11]:


# Max Price
data[data["price"] == 123071.000000]


# In[12]:


# Min Pricedata
data[data["price"] == 1105.000000 ]


# In[13]:


data.isnull().sum()


# In[14]:


# Names Of Airline
data["airline"].unique()


# In[15]:


# Number Of Airline
data["airline"].nunique()


# In[16]:


# All the airline with their frequencies
data["airline"].value_counts(ascending=True).plot.bar()


# In[17]:


# All the airline with their frequencies Horizontal 
data["airline"].value_counts(ascending=True).plot.barh(color = ['lightgreen' , 'lightblue'])
plt.title("Airline With Frequence")
plt.xlabel("Number Of Flights")
plt.ylabel("Airlines")
plt.show()


# In[18]:


data.head(1)


# In[19]:


# Show Departure Time 
data["departure_time"].value_counts()


# In[20]:


# Show Arrivàl Time 
data["arrival_time"].value_counts()


# In[21]:


# Show The Departure Time & Arrivàl Time For Flighths With their Counts 
plt.figure(figsize = (16 , 4))
plt.subplot(1,2,1)
plt.bar(data["departure_time"].value_counts().index ,data["departure_time"].value_counts().values , color = ['lightgreen' , 'lightblue'])
plt.title("Departure Time ")
plt.xlabel("Time")
plt.ylabel("Frequency")
plt.subplot(1,2,2)
plt.bar(data["arrival_time"].value_counts().index ,data["arrival_time"].value_counts().values , color = ['g' , 'y'])
plt.title("arrival Time ")
plt.xlabel("Time")
plt.ylabel("Frequency")
plt.show()


# In[22]:


data.head(1)


# In[23]:


# show source city of the flights
data["source_city"].value_counts()


# In[24]:


# show destination city of the flights
data["destination_city"].value_counts()


# In[25]:


# show the source and destination cities
plt.figure(figsize=(16,4))
plt.subplot(1,2,1)
plt.barh(data["source_city"].value_counts().index , data["source_city"].value_counts().values, color = ['m','g'])
plt.title('flights of source city')
plt.xlabel('counts')
plt.ylabel('source city')
plt.subplot(1,2,2)
plt.barh(data["destination_city"].value_counts().index , data["destination_city"].value_counts().values, color = ['y','r'])
plt.title('flights of destination city')
plt.xlabel('counts')
plt.ylabel('destination city')
plt.show()


# In[26]:


data.head(1)


# In[27]:


# grouping the airlines and checking their mean price
data.groupby('airline')['price'].mean()


# In[28]:


# Drawing a categorical plot showing the mean tick price for each airline 
sns.catplot(x='airline' , y= 'price' , kind = 'bar' , palette = 'rocket' , data = data , hue = 'class')
plt.show()


# In[29]:


data.head(1)


# In[30]:


# checking the mean tiket price based on the depparture tiem 
data.groupby('departure_time')['price'].mean()


# In[31]:


# checking the mean tiket price based on the arrival tiem 
data.groupby('arrival_time')['price'].mean()


# In[32]:


sns.catplot(x='departure_time', y = 'price' , kind = 'bar' , data = data)
plt.show()


# In[33]:


sns.catplot(x='arrival_time', y = 'price' , kind = 'bar' , data = data)
plt.show()


# In[34]:


sns.relplot(x = 'arrival_time' , y = 'price' , data = data , col = 'departure_time' , kind = 'line')
plt.show()


# In[35]:


data.head(1)


# In[36]:


# checking the mean tikect price for each source city
data.groupby('source_city')['price'].mean()


# In[37]:


# checking the mean tikect price for each destination city
data.groupby('destination_city')['price'].mean()


# In[38]:


sns.relplot(x = 'destination_city' , y = 'price' , data = data , col = 'source_city' , kind = 'line')
plt.show()


# In[39]:


data.head(1)


# In[40]:


data['days_left'].nunique()


# In[41]:


data['days_left'].unique()


# In[42]:


# checking the mean tiket price for diferent days left 
data.groupby('days_left')['price'].mean()


# In[43]:


sns.relplot(y = 'price' , x = 'days_left' , kind = 'line' , data = data)
plt.show()


# In[44]:


data.head(1)


# In[45]:


data['class'].unique()


# In[46]:


x = data[data['class']=='Economy']
x


# In[47]:


# mean price of economy class
x.price.mean()


# In[48]:


y = data[data['class']=='Business']
y


# In[49]:


# mean price of business class
y.price.mean()


# In[50]:


data.head(1)


# In[51]:


# applying filters based on multiple condations (airline =Vistara , source city =  delhi , destination city = hyderabad and class = business )
z = data[(data['airline']== 'Vistara') & (data['source_city']=='Delhi') & (data['destination_city'] == 'Hyderabad')& (data['class']== 'Business')]
z


# In[52]:


# the mean tiket price based on the multiple condations
z.price.mean()


# In[ ]:





# In[ ]:




