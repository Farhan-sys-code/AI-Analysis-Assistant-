from analysis1 import load_dataset,analyze_dataset,answer_question
from ai_helper import get_ai_explanation
from visualization import generate_charts

df = load_dataset()
print("Dataset Load Succesfully")
print('Shape',df.shape)


summary = analyze_dataset(df)
print("Summary of dataset \n",summary) 

explanation = get_ai_explanation(summary)
print(explanation)


while True:
    question  = input("Ask question ?(or exit) :")
    if question == 'exit':
        break
    answer  = answer_question(question,summary)
    print(answer)