# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "altair",
#     "marimo",
#     "numpy",
#     "pandas",
#     "scikit-learn",
#     "scipy",
#     "statsmodels",
# ]
# ///

import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import numpy as np
    import altair as alt
    import statsmodels.api as sm
    from statsmodels.stats.outliers_influence import variance_inflation_factor

    return alt, mo, np, pd, sm, variance_inflation_factor


@app.cell
def _(pd):
    housing_url = "https://docs.google.com/spreadsheets/d/1ukb1SaK9dXMIxZcMAMDv3yNkVZU_yW6duEvxJCgGPs8/export?format=csv&gid=564092862"
    names_url = "https://docs.google.com/spreadsheets/d/166CSEyf-4VMhnh-7zUbxA1gt7oIegydKIBZEJf2qqBs/export?format=csv&gid=768682941"

    house_raw = pd.read_csv(housing_url)

    # readable column names: original -> new
    column_names = pd.read_csv(names_url)
    house_raw = house_raw.rename(columns=dict(zip(column_names["original"], column_names["new"])))
    # house_raw
    return (house_raw,)


@app.cell
def _():
    # Check the number of rows and columns
    # house_raw.shape
    return


@app.cell
def _():
    # house_raw.columns
    return


@app.cell
def _(house_raw):
    # Count missing values in each column
    missing_values = house_raw.isnull().sum()

    # Display only columns that contain missing values
    # missing_values[missing_values > 0].sort_values(ascending=False)


@app.cell
def _():
    # Check data types of columns containing missing values
    # house_raw[missing_values[missing_values > 0].index].dtypes
    return


@app.cell
def _(house_raw):
    # Create a separate copy for data cleaning
    house_clean = house_raw.copy()

    # Categorical columns where missing means the feature does not exist
    none_columns = [
        "alley", "masonry_type",
        "basement_quality", "basement_condition",
        "basement_exposure", "basement_finish_type_1",
        "basement_finish_type_2", "fireplace_quality",
        "garage_type", "garage_finish",
        "garage_quality", "garage_condition",
        "pool_quality", "fence", "misc_feature"
    ]

    house_clean[none_columns] = house_clean[none_columns].fillna("None")

    # Numerical missing values
    house_clean["lot_frontage"] = house_clean["lot_frontage"].fillna(
        house_clean["lot_frontage"].median()
    )

    house_clean["masonry_area"] = house_clean["masonry_area"].fillna(0)

    # Garage year: use 0 to represent houses without a garage
    house_clean["garage_year_built"] = house_clean["garage_year_built"].fillna(0)

    # Fill the one missing electrical value with the most common category
    house_clean["electrical"] = house_clean["electrical"].fillna(
        house_clean["electrical"].mode()[0]
    )

    # house_clean
    return (house_clean,)


@app.cell
def _():
    # Check whether any missing values remain
    # house_clean.isnull().sum()[house_clean.isnull().sum() > 0]
    return


@app.cell
def _():
    # house_clean.shape
    return


@app.cell
def _():
    # Summary statistics of house sale prices
    # house_clean["sale_price"].describe()
    return


@app.cell
def _(house_clean):
    # Separate numerical and categorical columns
    numerical_columns = house_clean.select_dtypes(include=["int64", "float64"]).columns.tolist()

    categorical_columns = house_clean.select_dtypes(include=["object", "str"]).columns.tolist()

    # Display the number of columns in each group
    # len(numerical_columns), len(categorical_columns)
    return categorical_columns, numerical_columns


@app.cell
def _():
    # numerical_columns
    return


@app.cell
def _(categorical_columns, numerical_columns):
    # Numerical columns that should not be used as numerical predictors
    exclude_numeric = [
        "id",
        "sale_price",
        "dwelling_class",
        "first_floor_area",
        "second_floor_area",
        "low_quality_area",
        "basement_finished_area_1",
        "basement_finished_area_2",
        "basement_unfinished_area"
    ]

    # Prepare numerical predictors
    numeric_predictors = [
        col for col in numerical_columns
        if col not in exclude_numeric
    ]

    # Treat dwelling_class as a categorical variable
    categorical_predictors = categorical_columns + ["dwelling_class"]

    # numeric_predictors
    return categorical_predictors, numeric_predictors


@app.cell
def _():
    # Display all categorical predictors
    # categorical_predictors
    return


@app.cell
def _(categorical_predictors, house_clean, pd):
    # Summarise categorical variables
    categorical_summary = pd.DataFrame({
        "unique_categories": house_clean[categorical_predictors].nunique(),
        "most_common_category": house_clean[categorical_predictors].mode().iloc[0],
        "most_common_percentage": (
            house_clean[categorical_predictors]
            .apply(lambda col: col.value_counts(normalize=True).iloc[0] * 100)
        )
    })

    # categorical_summary.sort_values(
    #     by="unique_categories",
    #     ascending=False
    # )
    return (categorical_summary,)


@app.cell
def _(categorical_summary):
    # Identify categorical variables where one category represents at least 95%
    highly_imbalanced = categorical_summary[
        categorical_summary["most_common_percentage"] >= 95
    ].sort_values(
        by="most_common_percentage",
        ascending=False
    )

    # highly_imbalanced


@app.cell
def _(categorical_predictors):
    # Categorical variables excluded due to very low variation
    exclude_categorical = [
        "utilities",
        "street",
        "pool_quality",
        "condition_2",
        "roof_material",
        "heating",
        "misc_feature"
    ]

    # Prepare selected categorical predictors
    selected_categorical = [
        col for col in categorical_predictors
        if col not in exclude_categorical
    ]

    # Check the number of selected categorical predictors
    # len(selected_categorical), selected_categorical
    return (selected_categorical,)


@app.cell
def _():
    # Candidate ordinal variables
    ordinal_candidates = [
        "lot_shape",
        "land_slope",
        "exterior_quality",
        "exterior_condition",
        "basement_quality",
        "basement_condition",
        "basement_exposure",
        "basement_finish_type_1",
        "basement_finish_type_2",
        "heating_quality",
        "kitchen_quality",
        "functional",
        "fireplace_quality",
        "garage_finish",
        "garage_quality",
        "garage_condition",
        "paved_drive"
    ]

    # Display the available categories for each variable
    # {
    #     col: sorted(house_clean[col].dropna().unique().tolist())
    #     for col in ordinal_candidates
    # }


@app.cell
def _(house_clean):
    ## Partially written by AI

    # Define ordinal category mappings
    ordinal_maps = {
        "lot_shape": {
            "IR3": 1, "IR2": 2, "IR1": 3, "Reg": 4
        },
        "land_slope": {
            "Gtl": 1, "Mod": 2, "Sev": 3
        },
        "exterior_quality": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "exterior_condition": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "basement_quality": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "basement_condition": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "basement_exposure": {
            "None": 0, "No": 1, "Mn": 2, "Av": 3, "Gd": 4
        },
        "basement_finish_type_1": {
            "None": 0, "Unf": 1, "LwQ": 2, "Rec": 3,
            "BLQ": 4, "ALQ": 5, "GLQ": 6
        },
        "basement_finish_type_2": {
            "None": 0, "Unf": 1, "LwQ": 2, "Rec": 3,
            "BLQ": 4, "ALQ": 5, "GLQ": 6
        },
        "heating_quality": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "kitchen_quality": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "functional": {
            "Sev": 0, "Maj2": 1, "Maj1": 2, "Mod": 3,
            "Min2": 4, "Min1": 5, "Typ": 6
        },
        "fireplace_quality": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "garage_finish": {
            "None": 0, "Unf": 1, "RFn": 2, "Fin": 3
        },
        "garage_quality": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "garage_condition": {
            "None": 0, "Po": 1, "Fa": 2, "TA": 3, "Gd": 4, "Ex": 5
        },
        "paved_drive": {
            "N": 1, "P": 2, "Y": 3
        }
    }

    # Create a separate dataset for encoding
    house_encoded = house_clean.copy()

    # Apply ordinal encoding
    for col, mapping in ordinal_maps.items():
        house_encoded[col] = house_encoded[col].map(mapping)

    # house_encoded[list(ordinal_maps.keys())]
    return house_encoded, ordinal_maps


@app.cell
def _():
    # Check whether ordinal columns were converted successfully
    # house_encoded[list(ordinal_maps.keys())].dtypes
    return


@app.cell
def _():
    # Display a small sample of encoded values
    # house_encoded[
    #     ["kitchen_quality", "exterior_quality", "basement_quality",
    #      "garage_quality", "paved_drive"]
    # ].head(10)
    return


@app.cell
def _(ordinal_maps, selected_categorical):
    # Identify nominal variables
    nominal_predictors = [
        col for col in selected_categorical
        if col not in ordinal_maps
    ]

    # Check the number of nominal variables
    # len(nominal_predictors), nominal_predictors
    return (nominal_predictors,)


@app.cell
def _(house_encoded, nominal_predictors, pd):
    # Convert nominal categorical variables into dummy variables
    nominal_encoded = pd.get_dummies(
        house_encoded[nominal_predictors],
        drop_first=True,
        dtype=int
    )

    # Check the resulting dummy variables
    # nominal_encoded.shape
    return (nominal_encoded,)


@app.cell
def _(
    house_clean,
    house_encoded,
    house_raw,
    nominal_encoded,
    numeric_predictors,
    ordinal_maps,
    pd,
):
    ## Partially written by AI

    # Replace zero garage years with the median actual garage year
    median_garage_year = house_raw["garage_year_built"].median()

    house_encoded["garage_year_built"] = (
        house_raw["garage_year_built"].fillna(median_garage_year)
    )

    # Combine numerical, ordinal and nominal predictors
    X = pd.concat(
        [
            house_encoded[numeric_predictors],
            house_encoded[list(ordinal_maps.keys())],
            nominal_encoded
        ],
        axis=1
    )

    # Define the target variable
    y = house_clean["sale_price"]

    # Check dimensions
    # X.shape, y.shape
    return X, y


@app.cell
def _():
    # Check data types
    # X.dtypes.value_counts()
    return


@app.cell
def _():
    # Check for missing values
    # X.isnull().sum().sum(), y.isnull().sum()
    return


@app.cell
def _(house_encoded, np, numeric_predictors):
    ## Partially written by AI

    # Calculate correlations between numerical predictors
    numeric_corr = house_encoded[numeric_predictors].corr()

    # Identify pairs with absolute correlation above 0.80
    high_corr_pairs = (
        numeric_corr.where(
            np.triu(np.ones(numeric_corr.shape), k=1).astype(bool)
        )
        .stack()
        .reset_index()
    )

    high_corr_pairs.columns = ["Variable_1", "Variable_2", "Correlation"]

    high_corr_pairs = high_corr_pairs[
        high_corr_pairs["Correlation"].abs() > 0.80
    ].sort_values(
        by="Correlation",
        key=abs,
        ascending=False
    )

    # high_corr_pairs


@app.cell
def _(X):
    # Remove one variable from each highly correlated pair
    X_vif = X.drop(
        columns=["garage_cars", "rooms"]
    )

    # Check the updated dimensions
    # X_vif.shape
    return (X_vif,)


@app.cell
def _(X_vif, pd, sm, variance_inflation_factor):
    ## Partially written by AI

    # Add an intercept for VIF calculation
    X_vif_constant = sm.add_constant(X_vif)

    # Calculate VIF for each predictor
    vif_results = pd.DataFrame({
        "Variable": X_vif_constant.columns,
        "VIF": [
            variance_inflation_factor(X_vif_constant.values, i)
            for i in range(X_vif_constant.shape[1])
        ]
    })

    # Exclude the intercept and sort by VIF
    vif_results = (
        vif_results[vif_results["Variable"] != "const"]
        .sort_values("VIF", ascending=False)
    )

    # vif_results.head(20)


@app.cell
def _(X_vif, pd):
    #Investigate the two extremely high VIF values

    # Compare the two CBlock dummy variables
    cblock_comparison = pd.DataFrame({
        "exterior_1_CBlock": X_vif["exterior_1_CBlock"],
        "exterior_2_CBlock": X_vif["exterior_2_CBlock"]
    })

    # Check whether the columns are identical
    # cblock_comparison.equals(
    #     cblock_comparison[["exterior_2_CBlock", "exterior_1_CBlock"]]
    #     [["exterior_1_CBlock", "exterior_2_CBlock"]]
    # ), cblock_comparison.sum(), pd.crosstab(
    #     cblock_comparison["exterior_1_CBlock"],
    #     cblock_comparison["exterior_2_CBlock"]
    # )


@app.cell
def _(X_vif):
    # Remove the duplicate CBlock dummy variable
    X_vif_reduced = X_vif.drop(
        columns=["exterior_2_CBlock"]
    )

    # Check updated dimensions
    # X_vif_reduced.shape
    return (X_vif_reduced,)


@app.cell
def _(X_vif_reduced, pd, sm, variance_inflation_factor):
    ## Partially written by AI

    # Add intercept
    X_vif_constant_2 = sm.add_constant(X_vif_reduced)

    # Calculate updated VIF values
    vif_results_2 = pd.DataFrame({
        "Variable": X_vif_constant_2.columns,
        "VIF": [
            variance_inflation_factor(
                X_vif_constant_2.values, i
            )
            for i in range(X_vif_constant_2.shape[1])
        ]
    })

    # Exclude intercept and display highest VIF values
    vif_results_2 = (
        vif_results_2[vif_results_2["Variable"] != "const"]
        .sort_values("VIF", ascending=False)
    )

    # vif_results_2.head(20)


@app.cell
def _(house_clean, pd):
    # Compare the first and second exterior materials
    exterior_comparison = pd.crosstab(
        house_clean["exterior_1"],
        house_clean["exterior_2"]
    )

    # exterior_comparison


@app.cell
def _():
    # Compare garage type with garage capacity
    # pd.crosstab(
    #     house_clean["garage_type"],
    #     house_clean["garage_cars"]
    # )
    return


@app.cell
def _():
    # Compare sale type and sale condition
    # pd.crosstab(
    #     house_clean["sale_type"],
    #     house_clean["sale_condition"]
    # )
    return


@app.cell
def _(X_vif_reduced):
    # Remove sale_type dummy variables to reduce overlap
    X_vif_final = X_vif_reduced.drop(
        columns=[
            col for col in X_vif_reduced.columns
            if col.startswith("sale_type_")
        ]
    )

    # Check the updated dimensions
    # X_vif_final.shape
    return (X_vif_final,)


@app.cell
def _(X_vif_final, pd, sm, variance_inflation_factor):
    ## Partially written by AI

    # Add intercept
    X_vif_constant_3 = sm.add_constant(X_vif_final)

    # Calculate VIF for all remaining predictors
    vif_results_3 = pd.DataFrame({
        "Variable": X_vif_constant_3.columns,
        "VIF": [
            variance_inflation_factor(
                X_vif_constant_3.values, i
            )
            for i in range(X_vif_constant_3.shape[1])
        ]
    })

    # Exclude intercept and sort by VIF
    vif_results_3 = (
        vif_results_3[vif_results_3["Variable"] != "const"]
        .sort_values("VIF", ascending=False)
    )

    # vif_results_3.head(20)


@app.cell
def _(X_vif_final, sm, y):
    ## Partially written by AI

    # Fit the initial Gamma GLM with a log link
    gamma_family = sm.families.Gamma(
        link=sm.families.links.Log()
    )

    initial_model = sm.GLM(
        y,
        sm.add_constant(X_vif_final),
        family=gamma_family
    ).fit()

    # Display model summary
    # initial_model.summary()
    return (initial_model,)


@app.cell
def _(X_vif_final, initial_model, np, pd, sm, y):
    ## Partially written by AI

    # Calculate predictions from the initial model
    initial_predictions = initial_model.predict(
        sm.add_constant(X_vif_final)
    )

    # Calculate baseline AIC and MAE
    initial_aic = initial_model.aic

    initial_mae = np.mean(
        np.abs(y - initial_predictions)
    )

    # Display baseline performance
    baseline_results = pd.DataFrame({
        "Model": ["Initial Gamma GLM"],
        "Number of Predictors": [X_vif_final.shape[1]],
        "AIC": [initial_aic],
        "MAE (€)": [initial_mae]
    })

    # baseline_results
    return (initial_mae,)


@app.cell
def _(initial_model):
    ## Partially written by AI

    # Extract p-values from the initial model
    p_values = initial_model.pvalues.drop("const")

    # Display the 20 least significant predictors
    least_significant = (
        p_values.sort_values(ascending=False)
        .head(20)
        .reset_index()
    )

    least_significant.columns = ["Variable", "P_Value"]

    # least_significant


@app.cell
def _():
    # X_vif_final["dwelling_class"].dtype, sorted(
    #     X_vif_final["dwelling_class"].unique()
    # )
    return


@app.cell
def _(X_vif_final, house_clean, pd):
    ## Partially written by AI

    # Convert dwelling class codes into categorical dummy variables
    dwelling_class_dummies = pd.get_dummies(
        house_clean["dwelling_class"].astype(str),
        prefix="dwelling_class",
        drop_first=True,
        dtype=int
    )

    # Remove the incorrectly treated numerical variable
    # and replace it with categorical dummy variables
    X_model = pd.concat(
        [
            X_vif_final.drop(columns=["dwelling_class"]),
            dwelling_class_dummies
        ],
        axis=1
    )

    # Check the corrected design matrix
    # X_model.shape, dwelling_class_dummies.columns.tolist()
    return (X_model,)


@app.cell
def _(X_model, sm, y):
    ## Partially written by AI

    # Fit corrected Gamma GLM with a log link
    gamma_family_corrected = sm.families.Gamma(
        link=sm.families.links.Log()
    )

    corrected_model = sm.GLM(
        y,
        sm.add_constant(X_model, has_constant="add"),
        family=gamma_family_corrected
    ).fit()

    # Display model summary
    # corrected_model.summary()
    return (corrected_model,)


@app.cell
def _(
    X_model,
    X_vif_final,
    corrected_model,
    initial_mae,
    initial_model,
    np,
    pd,
    sm,
    y,
):
    ## Partially written by AI

    # Calculate predictions from the corrected model
    corrected_predictions = corrected_model.predict(
        sm.add_constant(X_model, has_constant="add")
    )

    # Calculate corrected AIC and MAE
    corrected_aic = corrected_model.aic

    corrected_mae = np.mean(
        np.abs(y - corrected_predictions)
    )

    # Compare original and corrected baselines
    baseline_comparison = pd.DataFrame({
        "Model": [
            "Original Gamma GLM",
            "Corrected Gamma GLM"
        ],
        "Number of Predictors": [
            X_vif_final.shape[1],
            X_model.shape[1]
        ],
        "AIC": [
            initial_model.aic,
            corrected_aic
        ],
        "MAE (€)": [
            initial_mae,
            corrected_mae
        ]
    })

    # baseline_comparison


@app.cell
def _(corrected_model, numeric_predictors, ordinal_maps):
    ## Partially written by AI

    # List numerical and ordinal predictors
    numeric_ordinal_columns = (
        numeric_predictors
        + list(ordinal_maps.keys())
    )

    # Extract their p-values from the corrected model
    numeric_ordinal_pvalues = (
        corrected_model.pvalues
        .reindex(numeric_ordinal_columns)
        .dropna()
        .sort_values(ascending=False)
    )

    # Display predictors with p-values above 0.05
    insignificant_numeric_ordinal = (
        numeric_ordinal_pvalues[
            numeric_ordinal_pvalues > 0.05
        ]
        .reset_index()
    )

    insignificant_numeric_ordinal.columns = [
        "Variable",
        "P_Value"
    ]

    # insignificant_numeric_ordinal
    return (numeric_ordinal_columns,)


@app.cell
def _(X_model, np, pd, sm, y):
    ## Partially written by AI

    # Remove the least significant predictor
    X_reduced_1 = X_model.drop(
        columns=["basement_finish_type_2"]
    )

    # Fit the reduced Gamma GLM
    model_reduced_1 = sm.GLM(
        y,
        sm.add_constant(X_reduced_1, has_constant="add"),
        family=sm.families.Gamma(
            link=sm.families.links.Log()
        )
    ).fit()

    # Calculate predictions and performance
    predictions_reduced_1 = model_reduced_1.predict(
        sm.add_constant(X_reduced_1, has_constant="add")
    )

    reduced_1_results = pd.DataFrame({
        "Model": ["Reduced Model 1"],
        "Number of Predictors": [X_reduced_1.shape[1]],
        "AIC": [model_reduced_1.aic],
        "MAE (€)": [
            np.mean(np.abs(y - predictions_reduced_1))
        ]
    })

    # reduced_1_results
    return X_reduced_1, model_reduced_1, predictions_reduced_1


@app.cell
def _(model_reduced_1, numeric_ordinal_columns):
    ## Partially written by AI

    # Recalculate p-values after the first reduction
    reduced_1_pvalues = (
        model_reduced_1.pvalues
        .drop("const")
    )

    # Keep only numerical and ordinal predictors
    reduced_1_numeric_pvalues = (
        reduced_1_pvalues
        .reindex(numeric_ordinal_columns)
        .dropna()
        .sort_values(ascending=False)
    )

    # Display the 10 least significant predictors
    # reduced_1_numeric_pvalues.head(10).reset_index().rename(
    #     columns={
    #         "index": "Variable",
    #         0: "P_Value"
    #     }
    # )


@app.cell
def _(X_reduced_1, np, pd, sm, y):
    ## Partially written by AI

    # Remove exterior_quality
    X_reduced_2 = X_reduced_1.drop(
        columns=["exterior_quality"]
    )

    # Fit the new Gamma GLM
    model_reduced_2 = sm.GLM(
        y,
        sm.add_constant(X_reduced_2, has_constant="add"),
        family=sm.families.Gamma(
            link=sm.families.links.Log()
        )
    ).fit()

    # Calculate predictions
    predictions_reduced_2 = model_reduced_2.predict(
        sm.add_constant(X_reduced_2, has_constant="add")
    )

    # Compare model performance
    reduced_2_results = pd.DataFrame({
        "Model": ["Reduced Model 2"],
        "Number of Predictors": [X_reduced_2.shape[1]],
        "AIC": [model_reduced_2.aic],
        "MAE (€)": [
            np.mean(np.abs(y - predictions_reduced_2))
        ]
    })

    # reduced_2_results
    return X_reduced_2, model_reduced_2, predictions_reduced_2


@app.cell
def _(model_reduced_2, numeric_ordinal_columns):
    ## Partially written by AI

    # Recalculate p-values after the second reduction
    reduced_2_pvalues = model_reduced_2.pvalues.drop("const")

    # Select numerical and ordinal predictors
    reduced_2_numeric_pvalues = (
        reduced_2_pvalues
        .reindex(numeric_ordinal_columns)
        .dropna()
        .sort_values(ascending=False)
    )

    # Display the 10 least significant predictors
    # reduced_2_numeric_pvalues.head(10).reset_index().rename(
    #     columns={
    #         "index": "Variable",
    #         0: "P_Value"
    #     }
    # )


@app.cell
def _(X_reduced_2, np, pd, sm, y):
    ## Partially written by AI

    # Remove masonry_area
    X_reduced_3 = X_reduced_2.drop(
        columns=["masonry_area"]
    )

    # Fit the reduced Gamma GLM
    model_reduced_3 = sm.GLM(
        y,
        sm.add_constant(X_reduced_3, has_constant="add"),
        family=sm.families.Gamma(
            link=sm.families.links.Log()
        )
    ).fit()

    # Calculate predictions
    predictions_reduced_3 = model_reduced_3.predict(
        sm.add_constant(X_reduced_3, has_constant="add")
    )

    # Evaluate model performance
    reduced_3_results = pd.DataFrame({
        "Model": ["Reduced Model 3"],
        "Number of Predictors": [X_reduced_3.shape[1]],
        "AIC": [model_reduced_3.aic],
        "MAE (€)": [
            np.mean(np.abs(y - predictions_reduced_3))
        ]
    })

    # reduced_3_results
    return X_reduced_3, model_reduced_3, predictions_reduced_3


@app.cell
def _(
    X_model,
    X_reduced_1,
    X_reduced_2,
    X_reduced_3,
    corrected_model,
    model_reduced_1,
    model_reduced_2,
    model_reduced_3,
    np,
    pd,
    predictions_reduced_1,
    predictions_reduced_2,
    predictions_reduced_3,
    sm,
    y,
):
    ## Partially written by AI

    # Compare all models fitted so far
    model_comparison = pd.DataFrame({
        "Model": [
            "Corrected Baseline",
            "Reduced Model 1",
            "Reduced Model 2",
            "Reduced Model 3"
        ],
        "Predictors": [
            X_model.shape[1],
            X_reduced_1.shape[1],
            X_reduced_2.shape[1],
            X_reduced_3.shape[1]
        ],
        "AIC": [
            corrected_model.aic,
            model_reduced_1.aic,
            model_reduced_2.aic,
            model_reduced_3.aic
        ],
        "MAE (€)": [
            np.mean(np.abs(y - corrected_model.predict(
                sm.add_constant(X_model, has_constant="add")
            ))),
            np.mean(np.abs(y - predictions_reduced_1)),
            np.mean(np.abs(y - predictions_reduced_2)),
            np.mean(np.abs(y - predictions_reduced_3))
        ]
    })

    # model_comparison


@app.cell
def _(X_reduced_3):
    ## Partially written by AI

    # Identify all garage-related predictors in our current model
    garage_columns = [
        col for col in X_reduced_3.columns
        if "garage" in col.lower()
    ]

    # garage_columns
    return (garage_columns,)


@app.cell
def _(garage_columns, model_reduced_3):
    ## Partially written by AI

    garage_pvalues = (
        model_reduced_3.pvalues
        .reindex(garage_columns)
        .sort_values(ascending=False)
        .reset_index()
    )

    garage_pvalues.columns = ["Garage Predictor", "P_Value"]

    # garage_pvalues


@app.cell
def _(X_reduced_3, model_reduced_3, np, numeric_ordinal_columns, pd, sm, y):

    ## Partially written by AI

    # Start from our best model so far
    X_auto = X_reduced_3.copy()
    auto_model = model_reduced_3
    auto_history = []

    # Candidate numerical and ordinal predictors
    candidate_columns = [
        col for col in numeric_ordinal_columns
        if col in X_auto.columns
    ]

    # Automatic backward elimination using AIC
    while candidate_columns:

        pvalues = auto_model.pvalues.drop("const")
        candidate_pvalues = pvalues.reindex(candidate_columns).dropna()

        if candidate_pvalues.empty:
            break

        # Find the predictor with the highest p-value
        candidate = candidate_pvalues.idxmax()
        highest_pvalue = candidate_pvalues.max()

        # Stop when no candidate has sufficiently weak evidence
        if highest_pvalue <= 0.157:
            break

        # Test a model without this predictor
        X_trial = X_auto.drop(columns=[candidate])

        trial_model = sm.GLM(
            y,
            sm.add_constant(X_trial, has_constant="add"),
            family=sm.families.Gamma(
                link=sm.families.links.Log()
            )
        ).fit()

        # Keep the removal only if AIC improves
        if trial_model.aic < auto_model.aic:
            X_auto = X_trial
            auto_model = trial_model
            candidate_columns.remove(candidate)

            auto_history.append({
                "Removed Predictor": candidate,
                "P-value Before Removal": highest_pvalue,
                "AIC After Removal": auto_model.aic,
                "Predictors Remaining": X_auto.shape[1]
            })
        else:
            break

    # Calculate final training MAE
    auto_predictions = auto_model.predict(
        sm.add_constant(X_auto, has_constant="add")
    )

    auto_mae = np.mean(np.abs(y - auto_predictions))

    # Display reduction history and final performance
    auto_reduction_history = pd.DataFrame(auto_history)

    auto_final_results = pd.DataFrame({
        "Model": ["Automated Reduced Model"],
        "Predictors": [X_auto.shape[1]],
        "AIC": [auto_model.aic],
        "MAE (€)": [auto_mae]
    })

    # auto_reduction_history, auto_final_results
    return X_auto, auto_model


@app.cell
def _(X_auto, sm, y):
    ## Partially written by AI

    from sklearn.model_selection import train_test_split
    from sklearn.metrics import mean_absolute_error

    # Split the selected predictors into training and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        X_auto,
        y,
        test_size=0.20,
        random_state=42
    )

    # Fit the Gamma GLM on training data only
    validation_model = sm.GLM(
        y_train,
        sm.add_constant(X_train, has_constant="add"),
        family=sm.families.Gamma(
            link=sm.families.links.Log()
        )
    ).fit()

    # Predict prices for unseen test houses
    test_predictions = validation_model.predict(
        sm.add_constant(X_test, has_constant="add")
    )

    # Calculate test MAE
    test_mae = mean_absolute_error(
        y_test,
        test_predictions
    )

    # pd.DataFrame({
    #     "Evaluation": ["Training MAE", "Test MAE"],
    #     "Error (€)": [
    #         auto_mae,
    #         test_mae
    #     ]
    # })
    return (train_test_split,)


@app.cell
def _(auto_model, np):
    ## Partially written by AI

    # Calculate percentage effects from the automated model
    percentage_effects = (
        (np.exp(auto_model.params.drop("const")) - 1) * 100
    )

    # Create a table of the 15 largest effects by absolute magnitude
    important_effects = (
        percentage_effects
        .to_frame(name="Percentage Effect")
    )

    important_effects["Absolute Effect"] = (
        important_effects["Percentage Effect"].abs()
    )

    important_effects = (
        important_effects
        .sort_values("Absolute Effect", ascending=False)
        .head(15)
        .drop(columns="Absolute Effect")
        .reset_index()
    )

    important_effects.columns = [
        "Predictor",
        "Percentage Effect"
    ]

    # important_effects
    return (important_effects,)


@app.cell
def _(auto_model, np, numeric_ordinal_columns, pd):
    ## Partially written by AI

    # Extract numerical and ordinal effects
    numeric_effects = pd.DataFrame({
        "Predictor": [
            col for col in numeric_ordinal_columns
            if col in auto_model.params.index
        ]
    })

    numeric_effects["Coefficient"] = numeric_effects[
        "Predictor"
    ].map(auto_model.params)

    numeric_effects["P_Value"] = numeric_effects[
        "Predictor"
    ].map(auto_model.pvalues)

    numeric_effects["Percentage Effect"] = (
        (np.exp(numeric_effects["Coefficient"]) - 1) * 100
    )

    # numeric_effects.sort_values(
    #     "P_Value"
    # ).head(15)


@app.cell
def _(auto_model, np, pd):
    ## Partially written by AI

    # Calculate effects for an additional 100 square feet
    area_variables = [
        "living_area",
        "garage_area",
        "lot_area",
        "screen_porch_area",
        "wood_deck_area"
    ]

    area_effects = pd.DataFrame({
        "Predictor": area_variables,
        "Effect per 100 sq ft (%)": [
            (
                np.exp(
                    auto_model.params[col] * 100
                ) - 1
            ) * 100
            for col in area_variables
            if col in auto_model.params.index
        ]
    })

    # area_effects


@app.cell
def _(X_auto, auto_model, pd):
    ## Partially written by AI

    # Save the final model's predictor list
    final_predictor_list = X_auto.columns.tolist()

    # Save coefficients and p-values
    final_model_coefficients = pd.DataFrame({
        "Predictor": auto_model.params.index,
        "Coefficient": auto_model.params.values,
        "P_Value": auto_model.pvalues.values
    })

    # Remove the intercept from the predictor table
    final_model_coefficients = (
        final_model_coefficients[
            final_model_coefficients["Predictor"] != "const"
        ]
    )

    # Display final model information
    # final_predictor_list[:10], final_model_coefficients.head()


@app.cell
def _(
    X_auto,
    X_model,
    X_reduced_1,
    X_reduced_2,
    X_reduced_3,
    auto_model,
    corrected_model,
    model_reduced_1,
    model_reduced_2,
    model_reduced_3,
    pd,
):

    model_summary = pd.DataFrame({
        "Model": [
            "Corrected Baseline",
            "Reduced Model 1",
            "Reduced Model 2",
            "Reduced Model 3",
            "Final Automated Model"
        ],
        "Predictors": [
            X_model.shape[1],
            X_reduced_1.shape[1],
            X_reduced_2.shape[1],
            X_reduced_3.shape[1],
            X_auto.shape[1]
        ],
        "AIC": [
            corrected_model.aic,
            model_reduced_1.aic,
            model_reduced_2.aic,
            model_reduced_3.aic,
            auto_model.aic
        ]
    })
    return (model_summary,)


@app.cell
def _(alt, model_summary):

    aic_chart = (
        alt.Chart(model_summary)
        .mark_line(point=True)
        .encode(
            x=alt.X("Predictors:Q", title="Number of Predictors"),
            y=alt.Y("AIC:Q"),
            tooltip=["Model", "Predictors", "AIC"]
        )
        .properties(
            title="Reducing Predictors vs AIC"
        )
    )


@app.cell
def _(alt, important_effects):

    effect_chart = (
        alt.Chart(important_effects)
        .mark_bar()
        .encode(
            y=alt.Y(
                "Predictor:N",
                sort="-x"
            ),
            x=alt.X("Percentage Effect:Q"),
            tooltip=["Predictor", "Percentage Effect"]
        )
        .properties(
            title="Largest Effects on House Price"
        )
    )


@app.cell
def _():
    # mo.md(
    #     """
    # # Ames Housing Assessment Dashboard

    # ## Key Findings

    # - We started with many numerical and categorical variables.
    # - Several predictors were removed through correlation checks, VIF analysis and backward elimination.
    # - The final model uses far fewer characteristics while maintaining similar prediction accuracy.
    # - This reduces inspection effort for the assessor's office.

    # ### Recommendation
    # Use the Final Automated Model because it provides the best balance between:
    # - Accuracy
    # - Simplicity
    # - Lower data collection effort
    # """
    # )
    return


@app.cell
def _():
    # model_summary
    return


@app.cell
def _():
    # mo.vstack([
    #     mo.md("# Group 6 - Ames Housing Dashboard"),

    #     mo.md("## Model Reduction Journey"),

    #     aic_chart,

    #     model_summary,

    #     mo.md("## What Drives House Prices?"),

    #     effect_chart
    # ])
    return


@app.cell
def _():
    ## Partially written by AI
    import gc
    from scipy import stats

    return gc, stats


@app.cell
def _(house_clean):
    ## Partially written by AI
    # readable names of the characteristics (others: column name in words)
    _names = {
        "overall_quality": "Overall quality (1–10)",
        "overall_condition": "Overall condition (1–10)",
        "living_area": "Living area (sq ft)",
        "basement_area": "Basement area (sq ft)",
        "garage_area": "Garage area (sq ft)",
        "lot_area": "Lot area (sq ft)",
        "year_built": "Year built",
        "year_remodeled": "Year remodeled",
        "basement_full_baths": "Full baths in the basement",
        "neighborhood": "Neighborhood",
        "dwelling_class": "Dwelling class",
        "zoning": "Zoning",
        "sale_condition": "Sale condition",
    }
    characteristic_names = {
        _column: _names.get(_column, _column.replace("_", " ").capitalize())
        for _column in house_clean.columns
    }

    # steps for the percent effects: (step, label)
    effect_steps = {
        "overall_quality": (1, "+1 quality point"),
        "overall_condition": (1, "+1 condition point"),
        "living_area": (100, "+100 sq ft living area"),
        "basement_area": (100, "+100 sq ft basement"),
        "garage_area": (100, "+100 sq ft garage"),
        "lot_area": (1000, "+1,000 sq ft lot"),
        "year_built": (10, "Built 10 years later"),
        "year_remodeled": (10, "Remodeled 10 years later"),
        "basement_full_baths": (1, "+1 full bath in the basement"),
        "fireplaces": (1, "+1 fireplace"),
    }

    # levels of the text characteristics, from data_description.txt
    level_names = {
        "neighborhood": {
            "Blmngtn": "Bloomington Heights", "Blueste": "Bluestem", "BrDale": "Briardale",
            "BrkSide": "Brookside", "ClearCr": "Clear Creek", "CollgCr": "College Creek",
            "Crawfor": "Crawford", "Edwards": "Edwards", "Gilbert": "Gilbert",
            "IDOTRR": "Iowa DOT and Rail Road", "MeadowV": "Meadow Village", "Mitchel": "Mitchell",
            "NAmes": "North Ames", "NoRidge": "Northridge", "NPkVill": "Northpark Villa",
            "NridgHt": "Northridge Heights", "NWAmes": "Northwest Ames", "OldTown": "Old Town",
            "SWISU": "South & West of Iowa State University", "Sawyer": "Sawyer",
            "SawyerW": "Sawyer West", "Somerst": "Somerset", "StoneBr": "Stone Brook",
            "Timber": "Timberland", "Veenker": "Veenker",
        },
        "dwelling_class": {
            "20": "1-story, 1946 and newer", "30": "1-story, 1945 and older",
            "40": "1-story with finished attic", "45": "1½-story, unfinished",
            "50": "1½-story, finished", "60": "2-story, 1946 and newer",
            "70": "2-story, 1945 and older", "75": "2½-story", "80": "Split or multi-level",
            "85": "Split foyer", "90": "Duplex", "120": "1-story PUD, 1946 and newer",
            "160": "2-story PUD, 1946 and newer", "180": "PUD multilevel",
            "190": "2-family conversion",
        },
        "sale_condition": {
            "Normal": "Normal sale", "Abnorml": "Abnormal (trade, foreclosure, short sale)",
            "AdjLand": "Adjoining land", "Alloca": "Allocation (linked properties)",
            "Family": "Sale between family members", "Partial": "New house, not finished when sold",
        },
    }
    reference_levels = {"neighborhood": "NAmes", "dwelling_class": "20"}
    return characteristic_names, effect_steps, level_names, reference_levels


@app.cell
def _(
    X_model,
    house_clean,
    nominal_predictors,
    numeric_predictors,
    ordinal_maps,
    pd,
    reference_levels,
):
    ## Partially written by AI
    # start from all characteristics after the correlation and VIF checks,
    # with North Ames and 1-story houses as reference levels
    _dummies = [
        pd.get_dummies(house_clean[_name].astype(str), prefix=_name, dtype=int).drop(
            columns=f"{_name}_{_level}"
        )
        for _name, _level in reference_levels.items()
    ]
    X_start = pd.concat(
        [
            X_model.drop(
                columns=[c for c in X_model.columns if c.startswith(("neighborhood_", "dwelling_class_"))]
                # identical to dwelling_class_90 (duplex)
                + ["building_type_Duplex"]
            ),
            *_dummies,
        ],
        axis=1,
    )

    # which characteristic each column belongs to (a text characteristic has several dummies)
    _single = set(numeric_predictors) | set(ordinal_maps)
    _text = sorted(nominal_predictors, key=len, reverse=True)
    characteristic_of = {
        column: column if column in _single else next(name for name in _text if column.startswith(name + "_"))
        for column in X_start.columns
    }
    return X_start, characteristic_of


@app.cell
def _(X_start, characteristic_of, gc, np, pd, sm, stats, train_test_split, y):
    ## Partially written by AI
    def reduce_characteristics(keep, stop=8):
        """Backward elimination per characteristic on the houses in `keep`."""
        gamma = sm.families.Gamma(link=sm.families.links.Log())
        X_keep, y_keep = X_start[keep], y[keep]

        # plain arrays inside the loop (much faster than DataFrames)
        names = ["const", *X_keep.columns]
        design = sm.add_constant(X_keep, has_constant="add").to_numpy(float)
        price = y_keep.to_numpy(float)
        train, test = train_test_split(np.arange(len(price)), test_size=0.20, random_state=42)

        def fit(positions, rows, start):
            glm = sm.GLM(price[rows], design[np.ix_(rows, positions)], family=gamma)
            # the previous fit as a start is faster; without it if that fails
            try:
                return glm.fit(start_params=start, wls_method="lstsq", tol=1e-6)
            except ValueError:
                return glm.fit(wls_method="lstsq", tol=1e-6)

        characteristics = list(dict.fromkeys(characteristic_of.values()))
        steps, model, train_model, previous = [], None, None, None
        while characteristics:
            columns = [c for c in X_keep.columns if characteristic_of[c] in characteristics]
            positions = [0] + [names.index(c) for c in columns]
            # start from the previous fit, without the removed columns
            keep_previous = None if previous is None else [previous.index(p) for p in positions]
            model = fit(positions, np.arange(len(price)), None if model is None else model.params[keep_previous])
            train_model = fit(positions, train, None if train_model is None else train_model.params[keep_previous])
            previous = positions

            # error on the 20 % of houses the model has not seen (inf if a prediction overflows)
            with np.errstate(over="ignore", invalid="ignore"):
                test_prediction = np.exp(design[np.ix_(test, positions)] @ train_model.params)
                test_mae = float(np.mean(np.abs(price[test] - test_prediction)))
            step = {
                "characteristics": len(characteristics),
                "columns": len(columns),
                "aic": model.aic,
                "mae": float(np.mean(np.abs(price - model.fittedvalues))),
                "test_mae": test_mae if np.isfinite(test_mae) else np.nan,
            }
            if len(characteristics) == stop:
                final_columns, final_characteristics = columns, list(characteristics)

            # largest p-value first: joint Wald test of all columns of a characteristic
            cov = model.cov_params()
            pvalues = {}
            for name in characteristics:
                group = [i + 1 for i, c in enumerate(columns) if characteristic_of[c] == name]
                b = model.params[group]
                wald = float(b @ np.linalg.pinv(cov[np.ix_(group, group)]) @ b)
                pvalues[name] = stats.chi2.sf(wald, len(group))
            removed = max(pvalues, key=pvalues.get)
            steps.append({**step, "removed": removed, "p_value": pvalues[removed]})
            characteristics.remove(removed)

            # free the old fits right away: in the browser memory is limited
            gc.collect()

        steps = pd.DataFrame(steps)
        # final model again with column names; order of importance: last standing first
        final_model = sm.GLM(y_keep, sm.add_constant(X_keep[final_columns], has_constant="add"), family=gamma).fit()
        return {
            "keep": keep,
            "steps": steps,
            "stop": stop,
            "model": final_model,
            "columns": final_columns,
            "characteristics": [c for c in steps["removed"][::-1] if c in final_characteristics],
        }

    return (reduce_characteristics,)


@app.cell
def _(house_clean, reduce_characteristics):
    ## Partially written by AI
    # A: houses up to 4,000 sq ft (as De Cock recommends), B: all houses
    versions = {
        "A": reduce_characteristics(house_clean["living_area"] <= 4000),
        "B": reduce_characteristics(house_clean["living_area"] > 0),
    }
    version_titles = {
        "A": f"A · Houses up to 4,000 sq ft ({(house_clean['living_area'] > 4000).sum()} larger houses left out)",
        "B": f"B · All {len(house_clean):,} houses",
    }
    return version_titles, versions


@app.cell
def _(
    characteristic_names,
    characteristic_of,
    effect_steps,
    house_clean,
    level_names,
    nominal_predictors,
    np,
    pd,
    reference_levels,
    y,
):
    ## Partially written by AI
    def reference_of(name):
        """Reference level of a text characteristic (the dropped dummy)."""
        level = reference_levels.get(name, sorted(house_clean[name].astype(str).unique())[0])
        return level_names.get(name, {}).get(level, level)


    def effect_table(result):
        """Percent change in price per step, with 95% interval, for the final model."""
        model = result["model"]
        interval = model.conf_int()
        rows = []
        for column in result["columns"]:
            name = characteristic_of[column]
            if name in nominal_predictors:
                level = column[len(name) + 1:]
                group, label, step = characteristic_names[name], level_names.get(name, {}).get(level, level), 1
            else:
                group = "House characteristics"
                step, label = effect_steps.get(name, (1, f"+1 {characteristic_names[name].lower()}"))
            rows.append({
                "group": group,
                "label": label,
                "percent": (np.exp(model.params[column] * step) - 1) * 100,
                "lower": (np.exp(interval.loc[column, 0] * step) - 1) * 100,
                "upper": (np.exp(interval.loc[column, 1] * step) - 1) * 100,
            })
        return pd.DataFrame(rows)


    def miss_table(result):
        """Every house with its price, the model's estimate and how far off it is."""
        model, keep = result["model"], result["keep"]
        data = house_clean[keep]
        return pd.DataFrame({
            "id": data["id"],
            "Neighborhood": data["neighborhood"].map(level_names["neighborhood"]),
            "Sale condition": data["sale_condition"].map(level_names["sale_condition"]),
            "Price range": pd.cut(
                y[keep],
                [0, 100_000, 150_000, 200_000, 300_000, np.inf],
                labels=["under $100k", "$100–150k", "$150–200k", "$200–300k", "over $300k"],
            ).astype(str),
            "living_area": data["living_area"],
            "price": y[keep],
            "estimate": model.fittedvalues,
            "deviance": model.resid_deviance,
            # positive: the model's estimate is too high
            "error": (model.fittedvalues / y[keep] - 1) * 100,
        })


    def miss_groups(misses, group):
        """Typical error (median absolute % error) per group."""
        return (
            misses.groupby(group)
            .agg(
                typical=("error", lambda error: error.abs().median()),
                bias=("error", "median"),
                houses=("error", "size"),
            )
            .reset_index()
            .rename(columns={group: "group"})
        )

    return effect_table, miss_groups, miss_table, reference_of


@app.cell
def _(
    characteristic_names,
    house_clean,
    level_names,
    mo,
    nominal_predictors,
    ordinal_maps,
    reference_levels,
    versions,
):
    ## Partially written by AI
    def _make_controls(result):
        data = house_clean[result["keep"]]
        text_groups = [characteristic_names[n] for n in result["characteristics"] if n in nominal_predictors]
        elements = {
            "effects": mo.ui.dropdown(
                options=["House characteristics", *text_groups], value="House characteristics", label="Show effects of"
            ),
            "misses": mo.ui.dropdown(
                options=["Price range", "Sale condition", "Neighborhood"], value="Price range", label="Group the houses by"
            ),
        }

        # valuation tool: one input per characteristic of the final model
        for name in result["characteristics"]:
            label = characteristic_names[name]
            if name in nominal_predictors:
                levels = sorted(data[name].astype(str).unique())
                options = {level_names.get(name, {}).get(level, level): level for level in levels}
                default = reference_levels.get(name, data[name].astype(str).mode()[0])
                elements[f"tool:{name}"] = mo.ui.dropdown(
                    options=options, value=level_names.get(name, {}).get(default, default), label=label
                )
            elif name in ("overall_quality", "overall_condition"):
                elements[f"tool:{name}"] = mo.ui.slider(1, 10, value=int(data[name].median()), label=label, show_value=True)
            elif name.startswith("year_"):
                # dropdown, so the year shows without a thousands separator
                years = {str(year): year for year in range(int(data[name].max()), int(data[name].min()) - 1, -1)}
                elements[f"tool:{name}"] = mo.ui.dropdown(options=years, value=str(int(data[name].median())), label=label)
            elif name in ordinal_maps:
                options = {level: code for level, code in ordinal_maps[name].items()}
                elements[f"tool:{name}"] = mo.ui.dropdown(options=options, value=list(options)[-2], label=label)
            else:
                step = 10 if "area" in name else 1
                elements[f"tool:{name}"] = mo.ui.number(
                    start=int(data[name].min()),
                    stop=int(data[name].max()),
                    step=step,
                    value=int(round(data[name].median() / step) * step),
                    label=label,
                )
        return mo.ui.dictionary(elements)


    controls_a = _make_controls(versions["A"])
    controls_b = _make_controls(versions["B"])
    return controls_a, controls_b


@app.cell
def _(
    alt,
    characteristic_names,
    effect_steps,
    effect_table,
    house_clean,
    miss_groups,
    miss_table,
    mo,
    nominal_predictors,
    np,
    pd,
    reference_of,
    sm,
    stats,
    version_titles,
    versions,
):
    ## Partially written by AI
    def dashboard(key, controls):
        """One complete dashboard (tabs and verdict) for version A or B."""
        result = versions[key]
        steps, model, stop = result["steps"], result["model"], result["stop"]
        # names without units for the lists
        names = [characteristic_names[n].split(" (")[0] for n in result["characteristics"]]
        purple, orange = "#5e3c99", "#e66101"
        md = lambda text: mo.md(text.replace("$", "\\$"))
        zero = alt.Chart(pd.DataFrame({"zero": [0]})).mark_rule(color="gray").encode(x="zero:Q")

        # ---- 1 · how many characteristics
        test_mae = steps.set_index("characteristics")["test_mae"]
        full, at_stop = steps.iloc[0], steps.set_index("characteristics").loc[stop]
        best = steps.loc[steps["test_mae"].idxmin()]
        cost_below = (test_mae[stop - 3] - test_mae[stop]) / 3
        gain_above = (test_mae[stop] - best["test_mae"]) / max(best["characteristics"] - stop, 1)
        curve = steps.assign(removed=steps["removed"].map(characteristic_names)).melt(
            id_vars=["characteristics", "aic", "removed"],
            value_vars=["mae", "test_mae"],
            var_name="kind",
            value_name="error",
        )
        curve["kind"] = curve["kind"].map({"mae": "Houses the model learned from", "test_mae": "Unseen houses (20 % held back)"})
        x = alt.X("characteristics:Q", title="Number of characteristics", scale=alt.Scale(reverse=True))
        tooltip = [
            alt.Tooltip("characteristics:Q", title="Characteristics"),
            alt.Tooltip("kind:N", title="Error on"),
            alt.Tooltip("error:Q", title="Average error", format="$,.0f"),
            alt.Tooltip("aic:Q", title="AIC", format=",.0f"),
            alt.Tooltip("removed:N", title="Removed next"),
        ]
        stop_rule = alt.Chart(pd.DataFrame({"stop": [stop]})).mark_rule(color="gray", strokeDash=[4, 4]).encode(x="stop:Q")
        error_chart = (
            alt.Chart(curve)
            .mark_line(point=alt.OverlayMarkDef(size=18))
            .encode(
                x=x,
                y=alt.Y("error:Q", title="Average error per house ($)", axis=alt.Axis(format="$,.0f")),
                color=alt.Color("kind:N", scale=alt.Scale(range=[purple, orange]), title=None, legend=alt.Legend(orient="top")),
                tooltip=tooltip,
            )
            + stop_rule
        ).properties(title=alt.Title("Error against number of characteristics", subtitle=f"Dashed line: stop at {stop}"), width=430, height=240)
        aic_chart_steps = (
            alt.Chart(curve[curve["kind"] == curve["kind"].iloc[0]])
            .mark_line(color="gray", point=alt.OverlayMarkDef(size=18, color="gray"))
            .encode(x=x, y=alt.Y("aic:Q", title="AIC", scale=alt.Scale(zero=False)), tooltip=tooltip)
            + stop_rule
        ).properties(title=alt.Title("AIC", subtitle="Lower is better (same houses)"), width=330, height=240)
        full_text = (
            f"with all {full['characteristics']} it is **${full['test_mae']:,.0f}**"
            if np.isfinite(full["test_mae"])
            else f"with all {full['characteristics']} the model breaks on unseen houses (some estimates overflow)"
        )
        how_many = mo.vstack([
            md(
                f"""
                We started with all **{full['characteristics']} characteristics** ({full['columns']} model columns after encoding) and removed one at a time: always the one with the largest p-value, tested jointly over all its columns. At each step: the average error per house on the houses the model learned from, and on 20 % of the houses held back (the honest number).

                - With **{stop} characteristics** a house is off by **${at_stop['test_mae']:,.0f}** on average (unseen houses); {full_text}. The smallest error is **${best['test_mae']:,.0f}** with {best['characteristics']} characteristics.
                - Below {stop}, each removed characteristic adds about **${cost_below:,.0f}**. Above {stop}, each extra one saves only about **${gain_above:,.0f}**.
                - **We stop at {stop}:** {", ".join(n.lower() for n in names)}.
                """
            ),
            mo.hstack([error_chart, aic_chart_steps], justify="start", gap=2, align="start"),
        ])

        # ---- 2 · what drives the price
        effects = effect_table(result)
        group = controls.value["effects"]
        shown = effects[effects["group"] == group].sort_values("percent", ascending=False)
        text_name = next((n for n in result["characteristics"] if characteristic_names[n] == group), None)
        reference = "per step, everything else unchanged" if text_name is None else f"compared with {reference_of(text_name)}"
        base = alt.Chart(shown).encode(y=alt.Y("label:N", sort=shown["label"].tolist(), title=None, axis=alt.Axis(labelLimit=260)))
        effect_chart_final = (
            zero
            + base.mark_rule(color=purple, strokeWidth=2).encode(x=alt.X("lower:Q", title="Change in price in %"), x2="upper:Q")
            + base.mark_circle(color=purple, size=70, opacity=1).encode(
                x="percent:Q",
                tooltip=[
                    alt.Tooltip("label:N", title="Effect"),
                    alt.Tooltip("percent:Q", title="Change in %", format="+.1f"),
                    alt.Tooltip("lower:Q", title="95% interval from", format="+.1f"),
                    alt.Tooltip("upper:Q", title="to", format="+.1f"),
                ],
            )
        ).properties(
            title=alt.Title(f"Effect on the price · {group}", subtitle=f"Dot: estimate · line: 95% interval · {reference}"),
            width=460,
            height=max(120, 20 * len(shown)),
        )
        drivers = []
        for name in result["characteristics"]:
            if name in nominal_predictors:
                levels = effects[effects["group"] == characteristic_names[name]].set_index("label")["percent"]
                drivers.append(
                    f"**{characteristic_names[name]}**: from **{levels.min():+.0f}%** ({levels.idxmin()}) to **{levels.max():+.0f}%** ({levels.idxmax()}) compared with {reference_of(name)}"
                )
            else:
                step, label = effect_steps.get(name, (1, f"+1 {characteristic_names[name].lower()}"))
                value = effects.set_index("label").loc[label, "percent"]
                drivers.append(f"**{label}**: **{value:+.1f}%**")
        driver_view = mo.vstack([
            md("Change in price for one step of each characteristic, everything else unchanged (final model, most important first):\n\n" + "\n".join(f"- {d}" for d in drivers)),
            controls["effects"],
            effect_chart_final,
        ])

        # ---- 3 · where not to trust it
        misses = miss_table(result)
        by = controls.value["misses"]
        groups = miss_groups(misses, by)
        order = (
            ["under $100k", "$100–150k", "$150–200k", "$200–300k", "over $300k"]
            if by == "Price range"
            else groups.sort_values("typical", ascending=False)["group"].tolist()
        )
        miss_chart = (
            alt.Chart(groups)
            .mark_bar(color=purple)
            .encode(
                y=alt.Y("group:N", sort=order, title=None, axis=alt.Axis(labelLimit=260)),
                x=alt.X("typical:Q", title="Typical error in % (median)"),
                tooltip=[
                    alt.Tooltip("group:N", title=by),
                    alt.Tooltip("typical:Q", title="Typical error in %", format=".1f"),
                    alt.Tooltip("bias:Q", title="Estimate vs price in % (median)", format="+.1f"),
                    alt.Tooltip("houses:Q", title="Houses"),
                ],
            )
            + alt.Chart(pd.DataFrame({"all": [misses["error"].abs().median()]}))
            .mark_rule(color=orange, strokeDash=[4, 4])
            .encode(x="all:Q")
        ).properties(
            title=alt.Title(f"Where the model is off most · {by}", subtitle="Orange line: all houses"),
            width=380,
            height=max(100, 20 * len(groups)),
        )
        largest = misses.reindex(misses["deviance"].abs().sort_values(ascending=False).index).head(8)
        largest_view = mo.ui.table(
            pd.DataFrame({
                "ID": largest["id"],
                "Neighborhood": largest["Neighborhood"],
                "Sale condition": largest["Sale condition"],
                "Living area": largest["living_area"].map("{:,.0f} sq ft".format),
                "Sold for": largest["price"].map("${:,.0f}".format),
                "Model estimate": largest["estimate"].map("${:,.0f}".format),
                "Off by": largest["error"].map("{:+.0f}%".format),
            }).reset_index(drop=True),
            selection=None,
            pagination=False,
            show_column_summaries=False,
        )

        # worst groups with enough houses for the text
        def worst(group, minimum=20):
            table = miss_groups(misses, group)
            return table[table["houses"] >= minimum].sort_values("typical", ascending=False).iloc[0]

        price, sale, area = worst("Price range"), worst("Sale condition"), worst("Neighborhood")
        big = house_clean.loc[house_clean["living_area"] > 4000, "id"]
        if key == "A":
            scope = f"**Houses over 4,000 sq ft** are left out: only {len(big)} sales, two of them partial sales of unfinished houses at a fraction of their size. Do not value such houses with this model."
        else:
            partial = misses[misses["id"].isin([1299, 524])]
            scope = "**Very large houses:** the two partial sales in Edwards over 4,000 sq ft are estimated at " + " and ".join(
                f"${e:,.0f} (sold for ${p:,.0f})" for e, p in zip(partial["estimate"], partial["price"])
            ) + "."
        direction = lambda bias: "too high" if bias > 0 else "too low"
        trust_view = mo.vstack([
            md(
                f"""
                **Typical error:** half of the houses are off by less than this (median of |estimate − price| / price). For half of all houses the estimate is within **{misses['error'].abs().median():.0f}%** of the sale price.

                - **Houses {price['group']}:** typical error **{price['typical']:.0f}%**, the estimate is usually {direction(price['bias'])}.
                - **{sale['group']}:** typical error **{sale['typical']:.0f}%** ({sale['houses']} houses).
                - **Neighborhood {area['group']}:** typical error **{area['typical']:.0f}%** ({area['houses']} houses).
                - {scope}
                """
            ),
            controls["misses"],
            miss_chart,
            md("**The 8 houses the model gets most wrong** (largest deviance residuals):"),
            largest_view,
        ])

        # ---- 4 · valuation tool
        row = pd.DataFrame(0.0, index=[0], columns=result["columns"])
        for name in result["characteristics"]:
            value = controls.value[f"tool:{name}"]
            if name in nominal_predictors:
                if f"{name}_{value}" in row.columns:
                    row[f"{name}_{value}"] = 1
            else:
                row[name] = value
        estimate = float(model.predict(sm.add_constant(row, has_constant="add")).iloc[0])
        shape = 1 / model.scale
        low, high = stats.gamma.ppf([0.05, 0.95], a=shape, scale=estimate / shape)
        note = (
            "Only for houses up to 4,000 sq ft."
            if key == "A"
            else "The model also learned from the 4 houses over 4,000 sq ft, two of them partial sales."
        )
        tool_view = mo.vstack([
            md(f"Enter the {stop} characteristics of a house. {note}"),
            mo.hstack([controls[f"tool:{name}"] for name in result["characteristics"]], wrap=True, justify="start", gap=1.5),
            md(
                f"""
                ### Estimated price: ${estimate:,.0f}
                9 of 10 houses with these characteristics sell between **${low:,.0f}** and **${high:,.0f}** (from the spread of the Gamma model).
                """
            ),
        ])

        # ---- 5 · method and data, with checks of the final model
        # only the columns the charts need, rounded: keeps the page small
        check = (
            misses.assign(z=misses["deviance"] / np.sqrt(model.scale))
            .sort_values("z")[["id", "Neighborhood", "price", "estimate", "z"]]
            .round({"estimate": 0, "z": 2})
        )
        check["normal"] = stats.norm.ppf((np.arange(len(check)) + 0.5) / len(check)).round(3)
        counts, edges = np.histogram(check["z"], bins=40)
        bins = pd.DataFrame({"start": edges[:-1].round(2), "end": edges[1:].round(2), "houses": counts})
        dollars = alt.Axis(format="$,.0s", values=[50_000, 100_000, 200_000, 400_000, 800_000])
        log_scale = alt.Scale(type="log", domain=[30_000, max(800_000, 1.1 * misses[["price", "estimate"]].max().max())])
        check_tooltip = [
            alt.Tooltip("id:Q", title="ID"),
            alt.Tooltip("Neighborhood:N"),
            alt.Tooltip("price:Q", title="Sold for", format="$,.0f"),
            alt.Tooltip("estimate:Q", title="Model estimate", format="$,.0f"),
            alt.Tooltip("z:Q", title="Error (scaled)", format="+.2f"),
        ]
        histogram = (
            alt.Chart(bins)
            .mark_rect(color=purple, stroke="white", strokeWidth=0.5)
            .encode(
                x=alt.X("start:Q", title="Error (scaled deviance residual)"),
                x2="end:Q",
                y=alt.Y("houses:Q", title="Houses"),
                y2=alt.datum(0),
                tooltip=[alt.Tooltip("start:Q", title="From"), alt.Tooltip("end:Q", title="To"), alt.Tooltip("houses:Q", title="Houses")],
            )
            + alt.Chart(pd.DataFrame({"zero": [0]})).mark_rule(color=orange).encode(x="zero:Q")
        ).properties(title=alt.Title("Distribution of the errors", subtitle="Centered on 0 and symmetric = good"), width=360, height=220)
        line = pd.DataFrame({"a": [check["normal"].min(), check["normal"].max()]})
        qq = (
            alt.Chart(check)
            .mark_circle(color=purple, size=14, opacity=0.6)
            .encode(x=alt.X("normal:Q", title="Expected for a normal distribution"), y=alt.Y("z:Q", title="Error (scaled)"), tooltip=check_tooltip)
            + alt.Chart(line).mark_line(color=orange).encode(x="a:Q", y="a:Q")
        ).properties(title=alt.Title("Q-Q plot", subtitle="On the orange line = normal shape"), width=360, height=220)
        against_estimate = (
            alt.Chart(check)
            .mark_circle(color=purple, size=14, opacity=0.5)
            .encode(
                x=alt.X("estimate:Q", title="Model estimate ($)", scale=log_scale, axis=dollars),
                y=alt.Y("z:Q", title="Error (scaled)"),
                tooltip=check_tooltip,
            )
            + alt.Chart(check).transform_loess("estimate", "z").mark_line(color=orange, strokeWidth=2).encode(x="estimate:Q", y="z:Q")
            + alt.Chart(pd.DataFrame({"zero": [0]})).mark_rule(color="gray", strokeDash=[4, 4]).encode(y="zero:Q")
        ).properties(title=alt.Title("Errors against the estimate", subtitle="Orange: trend · even band around 0 = good"), width=360, height=220)
        diagonal = pd.DataFrame({"a": [check[["price", "estimate"]].min().min(), check[["price", "estimate"]].max().max()]})
        against_price = (
            alt.Chart(check)
            .mark_circle(color=purple, size=14, opacity=0.5)
            .encode(
                x=alt.X("estimate:Q", title="Model estimate ($)", scale=log_scale, axis=dollars),
                y=alt.Y("price:Q", title="Sale price ($)", scale=log_scale, axis=dollars),
                tooltip=check_tooltip,
            )
            + alt.Chart(diagonal).mark_line(color=orange).encode(x="a:Q", y="a:Q")
        ).properties(title=alt.Title("Estimate against sale price", subtitle="On the orange line = exact estimate"), width=360, height=220)

        # numbers for the text
        within = (check["z"].abs() <= 2).mean() * 100
        far_low, far_high = (check["z"] < -3).sum(), (check["z"] > 3).sum()
        fifths = check.groupby(pd.qcut(check["estimate"], 5, labels=False))["z"]
        spread, trend = fifths.std(), fifths.mean()
        tail = (
            "mostly houses that sold far below the estimate (left tail in the histogram and the Q-Q plot)"
            if far_low > far_high
            else "mostly houses that sold far above the estimate (right tail in the histogram and the Q-Q plot)"
        )
        level = (
            "The trend against the estimate stays near 0, so there is no systematic over- or underestimate by price level."
            if trend.abs().max() < 0.2
            else "The trend against the estimate moves away from 0, so some price levels are over- or underestimated systematically."
        )
        method_view = mo.vstack([
            md(
                f"""
                - **Data:** {len(house_clean):,} houses sold in Ames, Iowa, 2006–2010 (De Cock 2011, Kaggle version). This version uses **{result['keep'].sum():,}** of them.
                - **Cleaning:** NA in text columns means "none" (no pool, no garage …). Totals are used instead of their parts. Left out: 7 columns where almost every house has the same level, `garage_cars` and `rooms` (correlated with garage and living area), `sale_type` (overlaps with the sale condition), and `building_type` Duplex (identical to dwelling class 90).
                - **Encoding:** quality and condition grades as numbers (Po = 1 … Ex = 5), other text columns as dummies. References: North Ames for the neighborhood, 1-story houses 1946 and newer for the dwelling class.
                - **Model:** Gamma GLM with log link for the sale price. Effects are read as (exp(coef) − 1) · 100 %.
                - **Reduction:** backward elimination per characteristic: a text characteristic counts once, with all its dummies (no neighborhood is merged with the reference). Largest p-value first (joint Wald test). AIC and error at every step; the error on unseen houses comes from one random 80/20 split.
                - A sale price is not an assessed value, and 2006–2010 includes the housing crisis.

                **Checks of the final model.** Error = deviance residual divided by the model's spread, roughly the relative error in standard units; negative = the estimate is higher than the price.

                - **{within:.0f}%** of the houses lie within ±2. **{far_low}** houses lie below −3 and **{far_high}** above +3: the large misses are {tail}.
                - {level} The spread is largest for the cheapest fifth of the houses ({spread.iloc[0]:.1f} against {spread.iloc[1:4].mean():.1f} in the middle).
                """
            ),
            mo.hstack([histogram, qq], justify="start", gap=2),
            mo.hstack([against_estimate, against_price], justify="start", gap=2),
        ])

        # ---- verdict
        verdict = md(
            f"""
            ### Verdict · {key}

            - **How many characteristics?** **{stop}** of {full['characteristics']}: {", ".join(n.lower() for n in names)}. A house is off by **${at_stop['test_mae']:,.0f}** on average (unseen houses). Fewer characteristics cost much more accuracy, more save little.
            - **What drives the price?** {"; ".join(drivers[:4])}.
            - **Where not to trust it?** Houses {price['group']} (typical error {price['typical']:.0f}%), {sale['group'].lower()} ({sale['typical']:.0f}%), {"houses over 4,000 sq ft (left out)" if key == "A" else "very large houses like the two partial sales in Edwards"}.
            - **Cannot tell:** prices from one city and 2006–2010, including the housing crisis; a sale price is not an assessed value; the error on unseen houses comes from one random split.
            """
        )

        return mo.vstack([
            md(f"## {version_titles[key]}"),
            mo.ui.tabs({
                "How many characteristics?": how_many,
                "What drives the price?": driver_view,
                "Where not to trust it": trust_view,
                "Valuation tool": tool_view,
                "Method & data": method_view,
            }),
            verdict,
        ])

    return (dashboard,)


@app.cell
def _(mo):
    ## Partially written by AI
    # shown first, before the models are fitted
    mo.md("""
    # Group 06 · Ames house prices: how few characteristics do we need?
    **Team:** Anusha Ponna, Rajan Vamja, Niels

    For the City Assessor's Office of Ames, Iowa: a Gamma model estimates the sale price of a house, cut down to the characteristics that matter.
    Two versions of the same dashboard: **A** leaves out the 4 houses larger than 4,000 sq ft, **B** uses all houses.
    *The models are fitted in your browser when the page opens; the dashboards appear below after a few minutes.*
    """)


@app.cell
def _(controls_a, controls_b, dashboard, mo):
    ## Partially written by AI
    # the outputs of the cells above are commented out, so only the dashboard is shown
    mo.vstack([
        dashboard("A", controls_a),
        mo.md("---"),
        dashboard("B", controls_b),
    ])


if __name__ == "__main__":
    app.run()
