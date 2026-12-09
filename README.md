# Diamond Price Predictor
Diamond Price Predictor is a Python desktop application that uses machine learning to estimate diamond prices based on their characteristics, such as carat, cut, color, and clarity. 
The project uses a Random Forest Regressor built with Scikit-learn and a simple graphical interface created with Tkinter.

## Overview
The application predicts the estimated price of a diamond based on four features:

- **Carat** – the weight of the diamond.
- **Cut** – the quality of the diamond's cut.
- **Color** – the diamond's color grade.
- **Clarity** – the diamond's clarity grade.

Diamond Color Scale:
The diamond color scale ranges from D (colorless) to Z (light yellow or brown).

| Grade | Color Category | Description |
|:---:|---|---|
| D | Colorless | Completely colorless |
| E | Colorless | Almost no visible color |
| F | Colorless | Very slight traces of color |
| G | Near Colorless | Slight traces of color |
| H | Near Colorless | Slightly noticeable color |
| I | Near Colorless | Slightly warm appearance |
| J | Near Colorless | Faint color visible |
| K | Faint | Slight yellow tint |
| L | Faint | Noticeable yellow tint |
| M | Faint | Light yellow tint |
| N–R | Very Light | Very light yellow or brown tint |
| S–Z | Light | Light yellow or brown color |

**Note:** D represents the highest color grade, while Z represents the lowest grade on the standard D–Z scale.

Diamond Clarity Scale:
### Diamond Clarity Scale

| Grade | Name | Description |
|---|---|---|
| FL | Flawless | No inclusions or blemishes visible under 10× magnification. |
| IF | Internally Flawless | No internal inclusions visible under 10× magnification. |
| VVS1–VVS2 | Very, Very Slightly Included | Extremely small inclusions, difficult to see under 10× magnification. |
| VS1–VS2 | Very Slightly Included | Minor inclusions, difficult to see under 10× magnification. |
| SI1–SI2 | Slightly Included | Noticeable inclusions under 10× magnification. |
| I1–I3 | Included | Obvious inclusions that may affect transparency and brilliance. |

**Note:** FL represents the highest clarity grade, while I3 represents the lowest.
---
The model predicts prices in USD. Users can also select a preferred currency (USD, PLN, EUR or GBP), and the application converts the predicted price using exchange rates from the [Frankfurter API](https://frankfurter.dev/).

## Technologies

- **Python** – main programming language.
- **Pandas** – data loading and manipulation.
- **NumPy** – numerical operations.
- **Matplotlib** – data visualization.
- **Scikit-learn** – machine learning and model evaluation.
- **Tkinter** – graphical user interface.
- **Requests** – sending HTTP requests to the Frankfurter API.

## Exploratory Data Analysis
The dataset is explored to better understand the relationships between diamond characteristics and their prices.
Before plotting, diamonds with missing values or with a zero length, width or height are removed.

The analysis includes the following plots:
- **Price distribution** – a histogram of diamond prices.
- **Numerical feature distributions** – histograms of carat, depth and table.
- **Category counts** – the number of diamonds for each cut, color and clarity grade.
- **Correlation heatmap** – correlations between the numerical features and price.
- **Price by cut, color and clarity** – for each feature, a boxplot of price per grade shown next to a carat vs price scatter plot colored by grade.

Grades are ordered from lowest to highest quality (Fair → Ideal, J → D, I1 → IF).
The boxplots alone suggest that better grades are often cheaper. This happens because higher-grade diamonds in the dataset tend to be smaller. 
The scatter plots show that, at the same carat weight, better grades do have higher prices, which makes carat the strongest single factor.

## Machine Learning Model
The project uses a **Random Forest Regressor** to predict diamond prices.
Before training, the dataset is prepared using a Scikit-learn preprocessing pipeline:

- One-Hot Encoding is applied to categorical features (`cut`, `color`, `clarity`).
- The numerical feature (`carat`) is passed through without modification.

### Model training
The dataset is divided into:
- 80% training data.
- 20% testing data.

The model is trained on the training set and evaluated on the test set.
### Model evaluation
- R² Score – measures how well the model explains the variation in diamond prices.

## Currency Conversion
The application supports four currencies:

- USD – US Dollar
- PLN – Polish Złoty
- EUR – Euro
- GBP – British Pound

Currency conversion is handled by the Frankfurter API.
The model always predicts the price in USD. The result is then converted into the selected currency using the latest available reference exchange rate.

## Application Interface
The Tkinter interface allows users to:

1. Enter the diamond's carat weight.
2. Select its cut, color and clarity.
3. Choose a preferred currency.
4. Click the **Predict Price** button.
5. View the estimated diamond price.

## Project Structure
```text
Diamond_intelligence/
│
├── data/
│   └── diamonds.csv
│
├── src/
│   ├── app.py
│   ├── train.py
│   ├── eda.py
│   └── currencies.py
│
├── requirements.txt
├── README.md
└── .gitignore
```
## Installation and Setup
### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Diamond_intelligence
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```
### 3. Activate the virtual environment

**macOS / Linux:**

```bash
source .venv/bin/activate
```
**Windows:**
```bash
.venv\Scripts\activate
```
### 4. Install dependencies
```bash
pip install -r requirements.txt
```
### 5. Run the application
```bash
python src/app.py
```

## Project Goals
This project was created to practice and develop skills in:
- Data analysis and visualization.
- Data preprocessing.
- Machine learning and regression.
- Model evaluation.
- Working with external REST APIs.
- Building graphical user interfaces with Tkinter.
- Organizing Python projects into separate modules.
---
**Note:** Currency conversion requires an internet connection. Exchange rates are reference rates and may not reflect real-time market prices.