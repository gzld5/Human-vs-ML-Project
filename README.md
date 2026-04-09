# IMPORTANT NOTE!!

If you get the following error: 
"Traceback (most recent call last):
  File "/workspaces/Human-vs-ML-Project/_______/_________.py", line __, in <module>
    from data.fetch_data import _________(load_ckd_data)
ModuleNotFoundError: No module named 'data'"

Run the following command in bash or python: 

export PYTHONPATH=$PYTHONPATH:$(pwd)/..

# Human vs Machine Learning Project

This project challenges you to explore the differences between human-designed algorithms and machine learning models. You will first create a human algorithm (pseudo-code) to classify data based on features, then translate that algorithm into Python. Next, you will train a K-Nearest Neighbors (KNN) classifier on the same dataset and compare your results. Finally, you will record a short screen-share with narration explaining your methods and observations.

You may work alone or with a partner. You may choose to work with the provided Penguins dataset, or select your own pre-cleaned dataset from the links below (I have suggested a few datasets as a guide, but you are welcome to select something different with approval).  The most important detail regarding your data-set is that your data needs to lend itself to classification.  For example, an iris with a sepal length of x and a petal width of y can be classified as ‘Setosa’. I also recommend that you use github codespaces, as you will need access to command-line tools that are unavailable in VS Code for EDU.

[UCI Machine Learning Repository](https://archive.ics.uci.edu/datasets)
 - Iris (classic 3-class classification)
 - Mushroom (binary classification: edible/poisonous)
 - Student Performance (predict grades, numeric features)

[Kaggle Datasets](https://www.kaggle.com/datasets)   *Note: For Kaggle, I will have to download the data for you and post on a shared drive.
 - Titanic survival dataset (binary classification)
 - Heart disease dataset (binary classification)
 - Breast cancer diagnosis (binary)
 - Penguins dataset (same as Kira, already cleaned)

---

**Team Members:**  
- Lennon Farmer  
- Name 2 (if applicable)  

**Dataset Used:**  
(e.g. Penguins, Iris, Titanic, etc.)

**Source:**  
(UCI / Kaggle / Provided dataset)

**Target Variable (What we are predicting):**  
(e.g. species, survival, diagnosis)

**Features Used:**  
- al
- pcv
- bgr


**VIDEO LINK BELOW**
**[Video Review](https://drive.google.com/file/d/14q4E1uJ8A-sojrG5FgFrZcQPCBzE7kea/view?usp=sharing)**

## Human Algorithm

### Pseudo-Code
```text
IF bgr > 150:
CHRONIC KIDNEY DISEASE

ELIF pcv < 40:
CHRONIC KIDNEY DISEASE

ELIF al > 0:
CHRONIC KIDNEY DISEASE

ELSE:
NO chronic kidney disease
```

When examining the data and visualizations, we focused on the features AL and PCV because both are strong indicators of ckd.

The plots/tables suggested a possible threshold for al/pcv, and we considered values above or below this point to see how they might relate to chronic kidney disease.

From the summary tables and visualizations, it appeared that al/pcv could influence classification, which led us to utilize them in our decision rules.

### Confusion Matrix

Accuracy: 95.83%

| Actual \ Predicted|   ckd   | notckd  |
|-------------------|---------|---------|
| **  ckd  **       |    11   |   2     |         
| **notckd **       |    0    |   35    |         

![alt text](human_model_training_results.png)


One example where our algorithm worked well is when the inputs were al = 2, leading to a correct prediction of ckd because al > 0.

An example where the algorithm did not perform as expected is when the inputs were pcv = 57, resulting in a prediction of notckd instead of ckd, which may have happened because if pcv >= 40, return notckd.

These examples of success and failure highlight patterns in the data or limitations in our rules, such as outliers in dataset trends.

<img width="315" height="334" alt="image" src="" />

## Machine Learning Model

We chose a value of k = 43 after comparing model performance across different values of k and observing that 43 results in a 100% accuracy.

When analyzing the outputs and metrics, we noticed that changing k affected its ability to accurately classify ckd, which influenced our final choice.

Based on the results shown in the tables or visualizations, k = 43 best matched our goals for model performance because it showed a high rate of accuracy compared to others.

### Confusion Matrix

Accuracy: 100%

|Actual \ Predicted |   ckd   | notckd  |
|-------------------|---------|---------|
| **ckd**           |    13   |    0    |
| **notckd**        |    0    |    35   |

![alt text](knn_model_test_results.png)

The table/visualization shows a clear pattern where the model predicts ckd when al > 0, indicating a strong relationship between these features.

The confusion matrix reveals that the model most often confuses N/A with N/A, suggesting these classes have similar feature values.

Compared to the human algorithm, the KNN model shows different behavior when pcv > 40, as seen in the human vs ml visualization.

<img width="315" height="334" alt="image" src="" />
