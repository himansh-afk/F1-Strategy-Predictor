# F1 Strategy Predictor

A machine learning project that predicts the next lap time of a Formula 1 driver using race conditions, tyre information, and driver data.

The project uses historical Formula 1 telemetry to train a regression model and provides an interactive interface built with Streamlit for making predictions. :contentReference[oaicite:0]{index=0}

---

## Tech Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- FastF1

---

## Features

- Predict next lap time
- Interactive Streamlit interface
- Driver, team and tyre selection
- Race condition inputs
- Feature engineering for tyre wear and race progression
- Pre-trained machine learning model :contentReference[oaicite:1]{index=1}

---

## Running Locally

Clone the repository

```bash
git clone https://github.com/himansh-afk/F1-Strategy-Predictor.git
cd F1-Strategy-Predictor
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Project Structure

```
├── app.py
├── training.ipynb
├── models/
├── dataset/
└── requirements.txt
```

---

## Future Improvements

- Deploy the Streamlit application
- Predict pit-stop strategy
- Support multiple race sessions
- Improve model accuracy with additional telemetry features

---

## Author

Himanshu Shastrakar

- GitHub: https://github.com/himansh-afk
- LinkedIn: https://www.linkedin.com/in/himanshushastrakarit/
- Email: himanshushastrakar05@gmail.com
