#!/usr/bin/env python
# coding: utf-8

# In[14]:


import pandas as pd
from pathlib import Path
from datetime import datetime


# In[15]:


# Project Path


BASE_DIR = Path.cwd()

RAW_FOLDER = BASE_DIR / "data" / "raw"
CLEAN_FOLDER = BASE_DIR / "data" / "cleaned"
COMBINED_FOLDER = BASE_DIR / "data" / "combined"
LOG_FOLDER = BASE_DIR / "data" / "logs"

# Create folder if they dont exist
RAW_FOLDER.mkdir(parents = True, exist_ok = True)
CLEAN_FOLDER.mkdir(parents = True, exist_ok = True)
COMBINED_FOLDER.mkdir(parents = True, exist_ok = True)
LOG_FOLDER.mkdir(parents = True, exist_ok = True)


# In[16]:


#create files
MASTER_FILE = COMBINED_FOLDER/"master_data.csv"
PROCESSED_FILE = BASE_DIR/"processed_files.txt"


# In[17]:


#  Create the log function to keep track of changes
today = datetime.today().strftime("%Y-%m-%d")
LOG_FILE = LOG_FOLDER/f'pipeline_{today}.log'
# print(LOG_FILE)
def log(message):
    time = datetime.today().strftime("%Y-%m-%d %H:%M:%S")
    msg= f"{time} {message}" 
    print(msg)
    with open(LOG_FILE,"a",encoding = "utf-8") as file:
        file.write(msg + "\n")


# In[18]:


# Load unprocessed files

if PROCESSED_FILE.exists():
    with open(PROCESSED_FILE, "r", encoding = "utf-8") as file:
        processed_files = set(file.read().splitlines())
else:
     processed_files = set()



# In[20]:


# Read Files
all_files = list(RAW_FOLDER.glob('*.csv'))
new_files = [file for file in all_files if file.name not in processed_files]

if not (new_files):
    log('No new files found')
    exit()
log(f'found {len(new_files)} new file(s)')
# new_files


# In[21]:


# Cleaning Our Data
cleaned_data = []
for file in new_files:
    try:
        data = pd.read_csv(file)
        log(f'loaded data {file.name}')
    # Standardize column names
        data.columns = data.columns.str.lower().str.strip().str.replace(" ", "_")
        log(f'standardies the data')
    #  data.columns = [col.replace('_','').lower()
    # for col in data]

# Handling Missing Values
        before = len(data)
        data = data.dropna()
        after = len(data)
        log(f'Rows before removing missing values {before} and Rows after {after}')

    # Changing the Text in the Ware_Housing Region to Title case, sku_code to UpperCase, Product name & category as Title case
        data['warehouse_region'] = data['warehouse_region'].str.title()
        data['sku_code'] = data['sku_code'].str.upper()
        data['product_name'] = data['product_name'].str.title()
        data['category'] = data['category'].str.title()
        log(f"fixed the text on Ware_Housing Region , sku_code , Product name & category")

    # Cleaning sku_code
        def fix_sku(d):
            part1 = d [0:3]
            part2 = d [-3:]
            final = part1 + '_'+ part2
            return final

        data.loc[:,'sku_code'] = data['sku_code'].apply(func=fix_sku)
        log(f"fixed sku_code")
        #fix the date 
        #data.loc[:; 'date'] = pd to determine(arg-data['date'], errors = 'raise', dayfirst = True, formart ='mixed)'
        data.loc [:, 'data_fixed']=pd.to_datetime(arg=data['date'], errors = 'coerce', dayfirst = True, format ='mixed')
        log(f'added date_fixed')
        data.drop(columns = ['date'], inplace = True)
        log(f'remove date')
        data.rename(columns ={'date_fixed': 'date'}, inplace= True)
        log(f'rename date_fixed to date')

        cleaned_data.append(data)
    except Exception as error:
            log(f'error processing{file.name} {error}')


# In[22]:


cleaned_data[3]


# In[23]:


# Combine all data
new_data = pd.concat(cleaned_data, ignore_index = True)
# Saving the cleaned data
today = datetime.today()
today = today.strftime('%Y-%m-%d')
daily_files = CLEAN_FOLDER/f'Cleaned_Data_{today}.csv'
new_data.to_csv(daily_files, index=False)

log('Cleaned Data has been saved')

new_data.info()


# In[24]:


# Create and save the master data
if MASTER_FILE.exists():
    master_data = pd.read_csv(MASTER_FILE)
    log(f'master file already exists, it contains {len(master_data)} rows')
else:
    master_data = new_data.copy()
    log('Master dataset does not exists. Creating it')

if not master_data.empty:
    master_data = pd.concat([master_data, new_data], ignore_index = True)
else:
    master_data = new_data

# Remove duplicates
before = len(master_data)
master_data = master_data.drop_duplicates()
after = len(master_data)

log(f'We removed {before - after} duplicate rows')

# Save master_data to combined folder
master_data.to_csv(MASTER_FILE, index=False)
log(f'Master data saved')


# In[25]:


# Mark files as processed
with open(PROCESSED_FILE, 'a', encoding='utf-8') as file:
    for processed in new_files:
        file.write(processed.name + '\n')
log(f'Clean Pipe completed successfully')
log(f'Total master records: {len(master_data)}')       

