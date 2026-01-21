# House Price Prediction System

## Project Overview
This project predicts house prices using a Random Forest Regressor model based on the "House Prices: Advanced Regression Techniques" dataset.

## Setup Instructions

### 1. File Structure
Ensure the project structure is as follows:
```
/HousePrice_Project_Omeike_22CG031930/
├── app.py
├── requirements.txt
├── HousePrice_hosted_webGUI_link.txt
├── README.md
├── model/
│   ├── model_development.py
│   └── (house_price_model.pkl will be generated here)
├── static/
│   └── style.css
└── templates/
    └── index.html
```

### 2. Install Dependencies
Run the following command in your terminal to install necessary libraries:

```bash
pip install -r requirements.txt
```

### 3. Train the Model (CRITICAL STEP)
Before running the app, you MUST train the model to generate the `.pkl` file. Check if `train.csv` is in the `model/` folder. If not, the script will generate synthetic data for demonstration.

```bash
python3 model/model_development.py
```
**Success:** You should see `model/house_price_model.pkl` created.

### 4. Run the Application
Start the Flask web server:

```bash
python3 app.py
```
Open your browser and visit: `http://127.0.0.1:5000`

## Deployment (Render.com)
1. Push this project to GitHub.
2. Sign up/Login to Render.com.
3. Click "New" -> "Web Service".
4. Connect your GitHub repository.
5. Settings:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app` (You may need to install gunicorn: `pip install gunicorn`)
6. Deploy and copy the URL to `HousePrice_hosted_webGUI_link.txt`.
