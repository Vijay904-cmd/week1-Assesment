#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment: Employee & Department Analysis

# ## 1. Data Loading & %timeit Benchmark

# In[1]:


import pandas as pd
df = pd.read_csv("../data/employees.csv")
departments = pd.read_csv("../data/departments.csv")
get_ipython().run_line_magic('timeit', 'df[df["salary"] > 50000]')
df.head()


# ## 2. Department GroupBy & Outer Merge

# In[2]:


summary = df.groupby("department").agg(headcount=("id", "count"), avg_salary=("salary", "mean"), max_salary=("salary", "max"))
print(summary)
outer_df = pd.merge(df, departments, on="department", how="outer")
print("Department with no employees:", outer_df[outer_df["id"].isna()]["department"].tolist())

