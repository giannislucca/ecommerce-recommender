# Olist Review Score Predictor

Machine learning service that predicts customer review scores for delivered orders using the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). MySQL supplies a reusable feature view, scikit-learn trains the regression pipeline and FastAPI serves predictions and supports retraining on current database records.

## Architecture

```mermaid
flowchart LR
    A[Olist CSV files] --> B[MySQL staging tables]
    B --> C[Aggregated SQL views]
    C --> D[order_item_review_ml]
    D --> E[scikit-learn pipeline]
    E --> F[Versioned model and metadata]
    F --> G[FastAPI /predict]
    H[FastAPI /retrain] --> D
```

- Aggregated order payments and review views, joined with order items, product attributes and delivery information.
- Target encoding for high-cardinality seller IDs, ordinal encoding for other categorical features and histogram gradient boosting regression.
- Versioned model snapshots and JSON metadata with evaluation metrics and the input feature contract.

## Recorded baseline

| Metric | Value |
| --- | ---: |
| MAE | 0.900 |
| RMSE | 1.160 |
| Exact rounded-score accuracy | 27.2% |
| Error greater than one star | 13.0% |

From the recovered January 2026 model metadata. The target is a 1–5 review score. Features include observed delivery outcomes, so the prediction is intended for **post-delivery** review estimation. The original split is random at item level; an order-grouped or chronological validation would be needed for deployment-level generalization estimates.

## Run the API

Python 3.12. In an activated virtual environment:

```bash
pip install -r requirements.txt
python -m uvicorn src.api.main:app
```

Open [Swagger UI](http://127.0.0.1:8000/docs). The recovered model and metadata are included for an offline prediction demo.

```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" --data-binary @examples/predict.json
```

## Recreate the database and retrain

1. Download and extract the [Olist dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).
2. In a fresh local MySQL database, run `sql/01_server_staging.sql`, replacing `/RUTA/A/TU/DATA` with the extracted CSV directory. Enable LOCAL INFILE in the MySQL client/server for imports.
3. Run `sql/02_views_creation.sql` to create the aggregated views and feature view.
4. Copy `.env.example` to `.env` and set your local connection values.
5. Start the API and send POST `/retrain` with JSON `{"limit": null}` (or a positive row limit). The model and metadata are saved under `models/`.

The original staging SQL is available for setting up MySQL. The included prediction demo can be explored without the database.

To reproduce the EDA notebook, export the feature view to `data/external/order_item_review_ml.parquet` (for example with `src.data_load.load_order_item_review_ml().to_parquet(...)`), then open the notebook from its folder.

## Repository

- `sql/` — schema, staging and feature views.
- `notebooks/` — exploratory analysis.
- `src/` — database access, feature contract, training and inference.
- `examples/` — example request.
- `models/` — recovered baseline model and metadata.

**Author:** Gian Lucca Sanza

