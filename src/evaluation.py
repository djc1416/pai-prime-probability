def brier_score(predictions, actuals):
    if len(predictions) != len(actuals):
        raise ValueError("Predictions and actuals must have the same length.")

    if len(predictions) == 0:
        raise ValueError("Predictions and actuals cannot be empty.")

    errors = []

    for prediction, actual in zip(predictions, actuals):
        error = (prediction - actual) ** 2
        errors.append(error)

    return sum(errors) / len(errors)