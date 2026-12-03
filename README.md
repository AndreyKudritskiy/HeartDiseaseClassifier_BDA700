# HeartDiseaseClassifier_BDA700

This is a repository for a simple webapp deployed through streamlit


### Access deployed online classsification app:

https://heartdiseaseclassifierbda700.streamlit.app/ 

The app uses the UCI heart disease dataset:<br>
Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). Heart Disease [Dataset]. UCI Machine Learning Repository. 
https://doi.org/10.24432/C52P4X.

It's goal is to use the following datapoints to predict the odds someone has heart disease through Logistic regression on the following target variables:

- **sex**: 1 = male, 0 = female
- **cp**: chest pain type
  - 1 = typical angina
  - 2 = atypical angina
  - 3 = non-anginal pain
  - 4 = asymptomatic
- **trestbps**: resting blood pressure (in mm Hg on admission to the hospital)
- **thalach**: maximum heart rate achieved
- **exang**: exercise induced angina (1 = yes, 0 = no)
- **oldpeak**: ST depression induced by exercise relative to rest
- **slope**: the slope of the peak exercise ST segment
  - 1 = upsloping
  - 2 = flat
  - 3 = downsloping
- **ca**: number of major vessels (0-3) colored by fluoroscopy
- **thal**:
  - 3 = normal
  - 6 = fixed defect
  - 7 = reversible defect

The model was trained on the 303 patients in the Cleveland database. `age`, `chol`, `fbs` and `restecg` were dropped because they added little to the model's predictions.

Source: Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). *Heart Disease* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C52P4X

It is also possible to run `classification_app.py` locally

## Running Locally

```
python -m venv .venv/
.venv/Scripts/activate.ps1
#source .venv/bin/activate on bash or zsh terminal
pip install -r requirements.txt
streamlit run classification_app.py
```

Fill in the fields to get a prediction on the chance a given patient has heart disease.