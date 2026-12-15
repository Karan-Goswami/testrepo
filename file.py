import numpy as np

# def linreg_gd(X, y, lr=0.1, steps=1000):
#     n, d = X.shape
#     w = np.zeros(d)
#     b = 0.0
#     for _ in range(steps):
#         err = X @ w + b - y          # (n,)
#         w -= lr * (X.T @ err) / n    # (d,)
#         b -= lr * err.mean()
#     return w, b

# def fit_ols_multi(X, y):
#     Xb = np.c_[np.ones(len(X)), X]                # add a column of 1s for b
#     theta = np.linalg.solve(Xb.T @ Xb, Xb.T @ y)  # [b, w1, w2, ...]
#     return theta[0], theta[1:]                    # b, w

# def predict_multi(X, b, w):
#     return X @ w + b