import matplotlib.pyplot as plt
from analysis1 import load_dataset
def generate_bar_chart(df,save_path ='charts/category.sales.png' ):
    fig,ax = plt.subplots(figsize = (6,5))
    category_sales = df.groupby('category')['sales'].sum().sort_values(ascending = False)
    category_sales.plot(kind = 'bar',ax = ax , color = 'skyblue' , edgecolor = 'black')
    ax.set_title("Highest sales categories")
    ax.set_xlabel("Category")
    ax.set_ylabel("Sales")
    plt.tight_layout()
    plt.savefig(save_path)
    return fig

def generate_pie_chart(df):
    fig,ax = plt.subplots(figsize = (6,5))
    category_sales = df.groupby('category')['sales'].sum().sort_values(ascending = False)
    category_sales.plot(kind = 'pie',ax = ax, autopct='%1.1f%%')
    ax.set_title(f"Top  Category Sales")
    ax.set_ylabel("")
    plt.tight_layout()
    plt.savefig('charts/pie_chart.png')
    return fig
    
    

# df = load_dataset()
# generate_charts(df)