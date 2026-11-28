from kedro.pipeline import Pipeline, node

from .nodes import select_features, scale_features


def create_pipeline(**kwargs) -> Pipeline:
    return Pipeline(
        [
            node(
                func=select_features,
                inputs="model_input_table",
                outputs="selected_features",
                name="select_features_node",
            ),
            node(
                func=scale_features,
                inputs="selected_features",
                outputs="scaled_features",
                name="scale_features_node",
            ),
        ],
        tags="fe",
    )