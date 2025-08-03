import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import warnings


warnings.filterwarnings("ignore", category=DeprecationWarning)
warnings.filterwarnings("ignore", category=UserWarning)


data = {
    'Hours_Studied': [2.0, 3.5, 5.0, 1.0, 4.0, 6.0, 1.5, 3.0, 2.5, 4.5],
    'Hours_Slept': [7.0, 6.0, 8.0, 5.0, 6.5, 8.5, 6.0, 7.0, 5.0, 7.5],
    'Prior_Grade': [70, 65, 80, 50, 78, 85, 60, 75, 55, 82],
    'Result': ['fail', 'fail', 'pass', 'fail', 'pass', 'pass', 'fail', 'pass', 'fail', 'pass']
}


df = pd.DataFrame(data)


df['Result'] = df['Result'].map({'fail': 0, 'pass': 1})
X = df[['Hours_Studied', 'Hours_Slept', 'Prior_Grade']]
y = df['Result']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)


X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.3, random_state=42)


k = 3
knn = KNeighborsClassifier(n_neighbors=k)
knn.fit(X_train, y_train)


y_pred = knn.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("\nAccuracy:", accuracy)
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))


try:
    hours_studied = float(input("\nEnter hours studied per day: "))
    hours_slept = float(input("Enter hours slept per day: "))
    prior_grade = float(input("Enter prior average grade (0-100): "))
except ValueError:
    print("Invalid input. Please enter numerical values.")
else:
    user_input = pd.DataFrame([[hours_studied, hours_slept, prior_grade]],
                              columns=['Hours_Studied', 'Hours_Slept', 'Prior_Grade'])
    user_input_scaled = scaler.transform(user_input)
    prediction = knn.predict(user_input_scaled)
    result = 'pass' if prediction[0] == 1 else 'fail'
    print(f"\nPrediction for input {user_input.values.tolist()}: {result}")