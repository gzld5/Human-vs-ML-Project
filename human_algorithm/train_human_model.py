import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from human_algorithm.human_classifier import human_classify
from data.fetch_data import load_ckd_data
from sklearn.model_selection import train_test_split

df, target_name = load_ckd_data()
train_df, test_df = train_test_split(   
    df,
    test_size=0.3,
    random_state=42,
    stratify=df[target_name]
)

test_df['human_prediction'] = test_df.apply(lambda row: human_classify(row['al'], row['pcv']), axis=1)
test_df['correct'] = test_df['human_prediction'] == test_df[target_name]
accuracy = (test_df['human_prediction'] == test_df[target_name]).mean()
print(f"Human classifier accuracy: {accuracy:.2%}")

conf_matrix = pd.crosstab(
    test_df[target_name],
    test_df['human_prediction'],
    rownames=['Real'],
    colnames=['Predicted']
)
print(conf_matrix)

failure_row = test_df[test_df['human_prediction'] != test_df[target_name]].iloc[0]
print("\n Failure Example")
print(failure_row[['al', 'pcv', target_name, 'human_prediction']])

os.makedirs("ml_model/plots", exist_ok=True)

plt.figure(figsize=(8,6))
sns.scatterplot(
    data=test_df,
    x="al",
    y="pcv",
    hue="correct",
    style="correct",
    s=100,
    palette={False: 'red', True: 'green'}
)

plt.title("Correct v. Incorrect Predictions (Human Alg.)")
plt.xlabel('Amyloid Light-chain')
plt.ylabel('Packed Cell Vol.')
plt.legend(title='Prediction')
plt.grid(True)
plt.savefig('human_algorithm/plots/human_model_training_results.png', dpi=150)