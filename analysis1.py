import pandas as pd


def load_dataset():
    df = pd.read_csv('Sample - Superstore.csv',encoding = 'latin1')
    df.columns = df.columns.str.strip().str.lower()
    # df['shape'] = df.shape
    return df

def analyze_dataset(df):
    summary = {}
    summary['shape'] = df.shape
    summary['max_sales'] = df['sales'].max()
    summary['min_sales'] = df['sales'].min()
    summary['total_records'] = len(df)
    summary['sales_record'] = df['sales'].value_counts()
    summary['avg_sales'] = df['sales'].mean()
    summary['avg_quantity'] = df['quantity'].mean()
    summary['Top_sales_category'] = df.groupby('category')['sales'].sum().sort_values(ascending = False).index[0]
    if 'city' in df.columns:
        summary['top_city'] = df['city'].value_counts().index[0]
    else:
        summary['top_city'] = "Not Available"
    
    return summary

def answer_question(question,summary):
    question = question.lower()
    if 'sales' in question or 'average' in question:
        return summary['avg_sales']
    if 'category' in question and 'highest' in question:
        return summary['Top_sales_category']
    if 'records' in question and 'total' in question:
        return summary['total_records']
    if 'city' in question and ('max' or 'maximum' or 'top' in question):
        return summary['top_city']
    else:
        print('Sorry i cant answer this question')
    
# df = load_dataset()
# summary = analyze_dataset(df)
# print(summary)

# print(answer_question("What is the average sales?", summary))
# print(answer_question("Which category has highest sales?", summary))