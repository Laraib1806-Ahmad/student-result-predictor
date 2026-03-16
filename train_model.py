import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import pickle

np.random.seed(42)
n = 1000

study_hours      = np.random.uniform(0, 10, n)
attendance       = np.random.uniform(40, 100, n)
previous_marks   = np.random.uniform(30, 100, n)
assignment_score = np.random.uniform(0, 100, n)
sleep_hours      = np.random.uniform(3, 10, n)

marks = (
    study_hours     * 3.5  +
    attendance      * 0.25 +
    previous_marks  * 0.30 +
    assignment_score* 0.15 +
    sleep_hours     * 1.5  +
    np.random.normal(0, 5, n)
)
marks = np.clip(marks, 0, 100)

df = pd.DataFrame({
    "study_hours": study_hours,
    "attendance": attendance,
    "previous_marks": previous_marks,
    "assignment_score": assignment_score,
    "sleep_hours": sleep_hours,
    "final_marks": marks
})
df.to_csv("model/student_data.csv", index=False)

X = df[["study_hours","attendance","previous_marks","assignment_score","sleep_hours"]]
y = df["final_marks"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(f"R2 Score: {r2_score(y_test, y_pred):.4f}")
print(f"MSE: {mean_squared_error(y_test, y_pred):.2f}")

pickle.dump(model, open("model/model.pkl","wb"))
print("model.pkl saved!")
