SegmentIQ — Customer Segmentation Dashboard

SegmentIQ is a machine learning-powered customer segmentation system built with Python. It analyzes customer information and groups customers into different segments based on their income, spending behaviour, purchase frequency, and other characteristics.

The project uses K-Means Clustering to identify customer groups and presents the results through an interactive analytics dashboard.

🚀 Features

- Synthetic Dataset Generation: Generates 1,000 customer records for analysis.
- Data Preprocessing: Cleans and prepares customer data for machine learning.
- K-Means Clustering: Groups customers into four distinct segments.
- Customer Segmentation: Identifies Premium Customers, High-Income Savers, Enthusiastic Spenders, and Budget-Conscious Customers.
- Interactive Dashboard: Displays customer statistics and visual analytics.
- Customer Distribution: Visualizes the distribution of different customer segments.
- Income vs Spending Analysis: Explores relationships between customer income and spending behaviour.
- Age Distribution: Analyzes customer demographics.
- Business Insights: Generates useful insights from customer data.
- Individual Predictions: Allows users to enter customer information and identify their customer segment.
- Model Evaluation: Uses Silhouette Score and Inertia to evaluate clustering performance.

🛠️ Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- K-Means Clustering
- Plotly
- Joblib
- HTML
- CSS
- JavaScript

📁 Project Structure

segmentiq-customer-segmentation/
│
├── app.py
├── generate_data.py
├── preprocessing.py
├── train_model.py
├── analysis.py
├── requirements.txt
│
├── data/
│   └── customers.csv
│
├── models/
│   ├── segment_model.pkl
│   └── metrics.json
│
├── templates/
│   ├── index.html
│   └── dashboard.html
│
└── static/
    ├── style.css
    └── script.js

⚙️ Installation and Setup

1. Clone the repository

git clone https://github.com/YOUR-USERNAME/segmentiq-customer-segmentation.git

2. Navigate to the project folder

cd segmentiq-customer-segmentation

3. Install dependencies

pip install -r requirements.txt

4. Generate the customer dataset

python generate_data.py

This generates a dataset containing 1,000 synthetic customer records inside the "data/" directory.

5. Train the machine learning model

python train_model.py

This trains the K-Means clustering model, identifies four customer segments, and saves the trained model and evaluation metrics inside the "models/" directory.

6. Run the application

python app.py

Open your browser and visit:

http://127.0.0.1:5000

📊 Customer Segments

SegmentIQ identifies four customer groups:

Customer Segment| Description
Premium Customers| High-income customers with high spending scores.
High-Income Savers| Customers with high income but lower spending scores.
Enthusiastic Spenders| Customers with lower income but higher spending scores.
Budget-Conscious Customers| Customers with lower income and lower spending scores.

📈 Machine Learning Approach

This project uses K-Means Clustering, an unsupervised machine learning algorithm that groups similar data points into clusters.

The model uses the following customer features:

- Age
- Annual Income
- Spending Score
- Purchase Frequency
- Average Order Value

StandardScaler is used to normalize the numerical features before applying K-Means clustering.

Model performance is evaluated using:

- Silhouette Score
- Inertia

🎯 Project Objective

The main objective of SegmentIQ is to demonstrate how machine learning and customer analytics can help businesses understand customer behaviour, identify different customer groups, and make more informed marketing and business decisions.

⚠️ Dataset Disclaimer

This project uses a synthetically generated dataset containing 1,000 customer records. It is designed for educational and demonstration purposes and does not contain real customer information.

👨‍💻 Author

Developed as part of my Python, Data Analytics, and Machine Learning portfolio.

SegmentIQ — Turning Customer Data into Smarter Business Decisions.
