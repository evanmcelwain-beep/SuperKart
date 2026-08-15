# SuperKart Sales Prediction

Machine learning project for predicting product-store sales revenue for SuperKart.

## Project Structure

- `backend_files/` - Flask REST API and serialized machine learning model
- `frontend_files/` - Streamlit user interface
- `docker-compose.yml` - Docker configuration for backend and frontend

## Machine Learning Models

Two ensemble regression models were developed:

1. Random Forest Regressor
2. XGBoost Regressor

Hyperparameter tuning was performed and the tuned Random Forest was selected as the final model.

## Backend

The Flask API runs on port 7860.

### Single Prediction

`POST /v1/predict`

### Batch Prediction

`POST /v1/predictbatch`

## Frontend

The Streamlit application runs on port 8501.

## Deployment

The backend and frontend are containerized using Docker.
