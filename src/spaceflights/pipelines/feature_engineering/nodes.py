import pandas as pd
from sklearn.preprocessing import StandardScaler


def select_features(data: pd.DataFrame) -> pd.DataFrame:
    """Select the features we want to use."""

    selected_columns = [
        "shuttle_id",
        "engines",
        "passenger_capacity",
        "crew",
        "company_rating",
        "review_scores_rating",
        "review_scores_comfort",
        "review_scores_amenities",
        "review_scores_price",
    ]

    return data[selected_columns]


def scale_features(data: pd.DataFrame) -> pd.DataFrame:
    """Standardize numerical features while keeping the shuttle ID unchanged."""

    scaled_data = data.copy()

    features_to_scale = [
        "engines",
        "passenger_capacity",
        "crew",
        "company_rating",
        "review_scores_rating",
        "review_scores_comfort",
        "review_scores_amenities",
        "review_scores_price",
    ]

    scaler = StandardScaler()
    scaled_data[features_to_scale] = scaler.fit_transform(
        scaled_data[features_to_scale]
    )

    return scaled_data