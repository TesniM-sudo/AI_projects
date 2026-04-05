# Grade Predictor 📚

A simple machine learning application that predicts student grades based on study hours using linear regression.

## Features
- Predicts grades based on hours studied
- Visual representation of data and predictions
- Interactive GUI for easy use
- Real-time plotting of regression analysis

## Technologies Used
- **Python 3.x**
- **pandas** - Data manipulation
- **scikit-learn** - Machine learning (Linear Regression)
- **matplotlib** - Data visualization
- **tkinter** - GUI framework

## Installation

1. Clone or download this repository

2. Install required dependencies:
```bash
pip install pandas scikit-learn matplotlib
```

Note: tkinter comes pre-installed with Python

## Dataset Format

Create a `grades.csv` file in the same directory with the following structure:

```csv
Hours Studied,Grade
1,50
2,55
3,60
4,65
5,70
6,75
7,80
8,85
9,90
10,95
```

## Usage

1. Make sure `grades.csv` is in the same folder as the script

2. Run the program:
```bash
python grades_predictor.py
```

3. Enter the number of hours studied in the input field

4. Click "Predict Grade" to see:
   - Predicted grade displayed in the window
   - Graph showing data points, regression line, and your prediction

## How It Works

1. **Data Loading**: Reads historical grade data from CSV
2. **Model Training**: Trains a linear regression model on the dataset
3. **Prediction**: Takes user input and predicts the grade
4. **Visualization**: Displays scatter plot with regression line and prediction point

## Example

Input: `7.5` hours studied  
Output: Predicted grade based on the trained model (e.g., 82.5)

## Project Structure
```
grade-predictor/
│
├── grades_predictor.py    # Main application file
├── grades.csv             # Dataset
└── README.md              # This file
```

## Future Improvements
- Add multiple features (attendance, previous grades, etc.)
- Save predictions to a file
- Support for other ML algorithms
- Improved error handling

## Author
Tess - IT Student at UIT

## License
Free to use for educational purposes
