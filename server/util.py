import pickle
import json
import numpy as np
import pandas as pd

__location = None
__model = None
__data_columns = None


def load_saved_artifacts():
    global __location
    global __data_columns
    global __model

    with open("./artifacts/columns.json", "r") as f:
        __data_columns = json.load(f)['data_columns']
        __location = __data_columns[3:]

    with open("./artifacts/house_price_model.pkl", "rb") as f:
        __model = pickle.load(f)
    print("loading of artifacts done")


def get_locations():
    return __location


def get_estimated_price(location, size, total, bath):
    try:
        loc_index = __data_columns.index(location.lower())
    except:
        loc_index = -1

    x = np.zeros(len(__data_columns))
    x[0] = size
    x[1] = total
    x[2] = bath

    if loc_index >= 0:
        x[loc_index] = 1

    x_df = pd.DataFrame([x], columns=__data_columns)
    return round(__model.predict(x_df)[0], 2)
    #return round(__model.predict([x])[0], 2)


if __name__ == '__main__':
    load_saved_artifacts()
    print(get_locations())
    print(get_estimated_price('1st Phase JP Nagar', 3, 1500, 3))
    print(get_estimated_price('1st Phase JP Nagar', 2, 1000, 2))
    print(get_estimated_price('Kalhalli', 2, 1000, 2))  # other location
    print(get_estimated_price('Ejipura', 2, 1000, 2))  # other location
