# Uber Fare Prediction

An end-to-end Machine Learning project that predicts Uber ride fares in New York City based on pickup and dropoff locations, passenger count, and pickup date and time.
## 🚀 Live Demo

Try the deployed Uber Price Prediction application here:

**[Click here to view the Working Demo](https://uber-price-prediction-ml-et7tm4j2wnuu47piypcg9m.streamlit.app/)**

## Project Overview

The Uber Fare Prediction application uses a trained Machine Learning regression model to estimate ride fares based on user-provided trip details.

Users can enter their pickup and dropoff addresses, select the number of passengers, and specify the pickup date and time. The application converts the addresses into geographical coordinates, calculates the distance between locations using the Haversine formula, and predicts the estimated fare.

## Features

- Predict Uber fares using a Machine Learning regression model.
- Enter pickup and dropoff addresses in New York City.
- Convert addresses into geographical coordinates using Geopy.
- Calculate trip distance using the Haversine formula.
- Extract date and time features for prediction.
- Select passenger count.
- Display predicted fare in USD.
- Interactive web interface built using Streamlit.

## Technologies Used

- **Programming Language:** Python
- **Data Processing:** Pandas, NumPy
- **Machine Learning:** Scikit-learn
- **Frontend:** Streamlit
- **Geocoding:** Geopy
- **Model Serialization:** Pickle
- **Development Environment:** Jupyter Notebook

## Machine Learning Workflow

1. **Data Collection:** Used the Uber fare dataset containing trip details and actual fare amounts.
2. **Data Preprocessing:** Handled missing values and performed data cleaning.
3. **Exploratory Data Analysis:** Analyzed fare distributions, geographical coordinates, passenger counts, and trip details.
4. **Feature Engineering:** Extracted hour, day, month, year, and day of the week from pickup datetime.
5. **Distance Calculation:** Calculated geographical distance between pickup and dropoff locations using the Haversine formula.
6. **Model Training:** Trained and compared regression models.
7. **Model Evaluation:** Evaluated model performance using MAE, RMSE, and R² score.
8. **Deployment:** Integrated the trained model with a Streamlit application for interactive fare prediction.

## Model Performance

The final Random Forest Regressor was evaluated using the following metrics:

| Evaluation Metric | Score |
|---|---:|
| Mean Absolute Error (MAE) | 1.30 |
| Root Mean Squared Error (RMSE) | 1.88 |
| R² Score | 0.7648 |
| R² Percentage | 76.48% |

The model achieved an R² score of 76.48%, indicating that it explains approximately 76.48% of the variation in fare prices on the test dataset.

## Project Structure

```text
Uber-Price-Prediction-ML/
│
├── uberui.py
├── Uber price prediction.ipynb
├── requirements.txt
├── README.md
└── uber_model.pkl
```

**Note:** The trained model file (`uber_model.pkl`) is not included in this GitHub repository because of its large size. It must be downloaded or placed separately in the project directory before running the application.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/AnanyaNaik13/Uber-Price-Prediction-ML.git
```

### 2. Navigate to the Project Directory

```bash
cd Uber-Price-Prediction-ML
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Add the Trained Model

Place the `uber_model.pkl` file in the project directory, alongside `uberui.py`.

### 6. Run the Streamlit Application

```bash
streamlit run uberui.py
```

The application will open in your browser.

## How to Use

1. Enter the pickup address.
2. Enter the dropoff address.
3. Select the passenger count.
4. Choose the pickup date.
5. Select the pickup time.
6. Click **Predict Fare**.
7. View the estimated Uber fare along with the trip details.

## Limitations

- Distance is calculated using the Haversine formula, which measures straight-line geographical distance rather than actual road distance.
- Predictions are estimates and may differ from actual Uber fares.
- The model is trained on historical fare data and may not reflect current pricing, traffic, or additional surcharges.
- The trained model file must be provided separately to run the application.

## Future Improvements

- Integrate real road distance using a routing API.
- Incorporate traffic and weather information.
- Improve prediction performance through feature engineering and hyperparameter tuning.
- Deploy the application on a cloud platform.

## Author

**Ananya Naik**

GitHub: [AnanyaNaik13](https://github.com/AnanyaNaik13)
