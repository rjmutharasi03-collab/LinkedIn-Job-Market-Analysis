import pandas as pd
job_data = pd.read_csv("C:\\Users\\MUTHARASI\\Downloads\\linkdin_Job_data.csv.zip")
job_data

job_data.shape

job_data.isnull().sum()

job_data.describe(include= "all")

job_data["job"].unique()

job_data.groupby(by = "job")["location"].sum().sort_values(ascending=False).head(10)

job_data[["job","location","company_name","work_type","Hiring_person","no_of_employ"]]

filter_job_data = job_data[["job","location","company_name","work_type","Hiring_person","no_of_application","no_of_employ"]]

filter_job_data

filter_job_data.drop_duplicates()

filter_job_data.isnull().sum()

job_data_set = filter_job_data.dropna()

job_data_set

job_data_set.isnull().sum()

job_data_set.to_csv("job_data_set.csv", index=False.)

from matplotlib import pyplot as plt
job_data_set['job'].value_counts().head(10).plot(kind='bar')
plt.xlabel("Job Role")
plt.ylabel("no_of_application")
plt.title("Top Job Roles")
plt.show()