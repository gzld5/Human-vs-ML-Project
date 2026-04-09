from ucimlrepo import fetch_ucirepo
import pandas as pd

def load_ckd_data():

    ckd = fetch_ucirepo(id=336)

    X = ckd.data.features
    y = ckd.data.targets

    # print(ckd.metadata)

    # print(ckd.variables)

    feature_names = ckd.variables[ckd.variables['role'] == 'Feature']['name'].tolist()
    target_name = ckd.variables[ckd.variables['role'] == 'Target']['name'].values[0]

    df = pd.DataFrame(ckd.data.features, columns = feature_names)
    df[target_name] = ckd.data.targets
    cleaned_df = df.dropna()

    return cleaned_df, target_name

x, y = load_ckd_data()
print(x.head())