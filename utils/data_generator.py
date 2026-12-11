import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import PolynomialFeatures


def generate_dataset(n_samples=35, noise_level=0.25, seed=42):
    """Generate a deterministic nonlinear dataset and an 70/30 train-test split."""
    rng = np.random.default_rng(seed)
    x = np.linspace(-2, 2, n_samples)
    y_true = 0.5 * x**3 - 2 * x**2 + x + 3
    y_observed = y_true + rng.normal(0, noise_level, n_samples)

    split_index = int(n_samples * 0.70)
    x_train = x[:split_index]
    y_train = y_observed[:split_index]
    x_test = x[split_index:]
    y_test = y_observed[split_index:]

    return (
        x[:, None],
        y_observed,
        y_true,
        x_train[:, None],
        y_train,
        x_test[:, None],
        y_test,
    )


def fit_polynomial(x_train, y_train, x_test, y_test, degree):
    """Fit a polynomial pipeline and return predictions and train/test MSE."""
    model = make_pipeline(PolynomialFeatures(degree=degree), LinearRegression())
    model.fit(x_train, y_train)

    train_predictions = model.predict(x_train)
    test_predictions = model.predict(x_test)
    train_mse = mean_squared_error(y_train, train_predictions)
    test_mse = mean_squared_error(y_test, test_predictions)

    return model, train_predictions, test_predictions, train_mse, test_mse


def evaluate_degree_curve(n_samples=35, noise_level=0.25, seed=42):
    """Calculate train and test MSE for polynomial degrees 1 through 15."""
    _, _, _, x_train, y_train, x_test, y_test = generate_dataset(
        n_samples=n_samples, noise_level=noise_level, seed=seed
    )
    train_errors = []
    test_errors = []

    for degree in range(1, 16):
        _, _, _, train_mse, test_mse = fit_polynomial(
            x_train, y_train, x_test, y_test, degree
        )
        train_errors.append(train_mse)
        test_errors.append(test_mse)

    return train_errors, test_errors
