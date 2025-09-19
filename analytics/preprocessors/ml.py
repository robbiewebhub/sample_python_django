import re
import warnings
import numpy as np

warnings.filterwarnings('ignore')

# In[104]:

# In[115]:
cols_to_keep = ['Student Name', 'Local ID', 'Special Ed Indicator', 'Economic Disadvantage',
                'Ethnicity', 'DOB', 'Grade Level',
                'Emergent Bilingual', 'Bilingual', 'At Risk', 'ESL', 'Migrant Status',
                'Homeless Status', 'RTI', 'Section 504', 'Gifted Talented', 'AveScore']

# Sample Prediction for Louise and LPS


def prep_assessments(df, subject, district):

    df = df.loc[~df['Student Name'].isnull()]

    df = df.replace('-', np.nan)

    percent_score = [re.findall(r'Percent Score.*', x)[0]
                     for x in df.columns if len(re.findall(r'Percent Score.*', x)) > 0]

    df[percent_score] = df[percent_score].replace(
        '%', '', regex=True).astype(float)

    df['AveScore'] = df[percent_score].mean(axis=1)

    df_fin = df[cols_to_keep]
    df_fin['Subject'] = subject
    df_fin['District'] = int(district)

    return df_fin.swapaxes('index', 'columns')
