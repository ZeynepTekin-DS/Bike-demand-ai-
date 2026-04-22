PROJECT: Capital Bikeshare: Time Series-Oriented Smart Bike Rental Prediction System

APPLICATION LINK (Hugging Face / GitHub): 

 https://huggingface.co/spaces/zeynepptkn/Bike-demand-ai    ----       https://github.com/ZeynepTekin-DS/Bike-demand-ai-

PROJECT SUMMARY: 📖 This study was developed to predict future bike rental demand by analyzing historical data from the "Capital Bikeshare" program operating in Washington D.C. The project offers a data-driven forecasting tool aimed at optimizing urban mobility management by blending weather conditions, seasonal cycles, and hourly usage patterns.

METHODOLOGY:

Advanced Regression Analysis (XGBoost & LightGBM): 🧠 Gradient Boosting architectures were utilized to capture complex and non-linear relationships. Specifically, XGBoost and LightGBM models were trained to filter out noise and produce high-performance predictions.

Performance Balance: ⚖️ The model achieved outstanding success on training data with an R2 score of 0.99 and an MAE (Mean Absolute Error) of 9.37. These values prove that the model makes predictions very close to actual values and successfully explains the variance.

DATA PREPROCESSING:

Time Series Feature Engineering: 🖇️ The raw datetime column was decomposed to create new features such as hour, day, month, and season, providing the model with temporal awareness. By distinguishing between holidays and workdays, "peak hours" of demand were identified.

Weather and Environmental Analysis: 🧹 Temperature, "feels like" temperature (atemp), humidity, and windspeed data were normalized and integrated. Highly correlated variables were optimized to prevent multicollinearity.

Logarithmic Transformation: 🛠️ To balance skewness in the target variable (count) and align with the RMSLE metric, a logarithmic transformation was applied to increase the model's prediction consistency.

KEY RESULTS:

Model Success: 🏆 The developed model outperformed baseline linear regression models, demonstrating high generalization capacity in complex data structures. The low error margin provides a reliable foundation for operational planning.

Critical Insights: 📊 Analysis revealed that bike rental demand is most influenced by hourly cycles and temperature. Specifically, demand surges during commuting hours (08:00 and 17:00) were identified as the system's most critical prediction points.

NOTES:

Interactive Interface: 🎨 Thanks to the interface designed with Streamlit, users can manually enter weather, time, and season to see the potential bike demand as a numerical value within seconds.

Production & Deployment: ☁️ The trained model was packaged in bike_model.pkl (joblib) format and deployed live on Hugging Face Spaces, transforming it into an end-to-end AI product from raw data to prediction.

Prepared by: Zeynep Tekin

Date: April 5, 2026
