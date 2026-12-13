import numpy as np

categorical = ['island', 'sex']
numerical = ['bill_length_mm', 'bill_depth_mm', 'flipper_length_mm', 'body_mass_g']

def predict_single(pingui, dv, sc, model):
    x_cat = dv.transform([{col: pingui[col] for col in categorical}])
    x_num = sc.transform([[pingui[col] for col in numerical]])
    x_std = np.hstack([x_cat, x_num])
    y_pred = model.predict(x_std)
    return int(y_pred[0])