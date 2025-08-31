import numpy as np

def calculate(number):
    if len(number) != 9 :
        raise ValueError("List must contain nine numbers.")
    row1 = number[:3]
    row2 = number[3:6]
    row3 = number[6:9]
    ar = np.array((row1, row2, row3))
    mean_columns = np.mean(ar, axis = 0).tolist()
    mean_rows = np.mean(ar, axis = 1).tolist()
    mean = np.mean(ar).tolist()
    variance_columns = np.var(ar, axis = 0).tolist()
    variance_rows = np.var(ar, axis = 1).tolist()
    variance = np.var(ar).tolist()
    std_columns = np.std(ar, axis = 0).tolist()
    std_rows = np.std(ar, axis = 1).tolist()
    std = np.std(ar).tolist()
    max_columns = np.max(ar, axis = 0).tolist()
    max_rows = np.max(ar, axis = 1).tolist()
    max_ = np.max(ar).tolist()
    min_columns = np.min(ar, axis = 0).tolist()
    min_rows = np.min(ar, axis = 1).tolist()
    min_ = np.min(ar).tolist()
    sum_columns = np.sum(ar, axis = 0).tolist()
    sum_rows = np.sum(ar, axis = 1).tolist()
    sum_ = np.sum(ar).tolist()
    calculations ={
        'mean': [mean_columns, mean_rows, mean],
        'variance': [variance_columns, variance_rows, variance],
        'standard deviation': [std_columns, std_rows, std],
        'max': [max_columns, max_rows, max_],
        'min': [min_columns, min_rows, min_],
        'sum': [sum_columns, sum_rows, sum_]
    }
    return calculations
