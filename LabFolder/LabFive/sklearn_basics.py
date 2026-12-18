"""Lab 5 - Scikit-learn: the standard ML workflow."""
from sklearn.datasets import load_iris, make_regression
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import mean_squared_error, r2_score, accuracy_score, classification_report

# ---- Regression ----
X, y = make_regression(n_samples=200, n_features=3, noise=10, random_state=1)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=1)
reg = LinearRegression().fit(X_tr, y_tr)
pred = reg.predict(X_te)
print("Regression  RMSE:", mean_squared_error(y_te, pred) ** 0.5, "| R2:", r2_score(y_te, pred))

# ---- Classification ----
iris = load_iris(as_frame=True)
X_tr, X_te, y_tr, y_te = train_test_split(
    iris.data, iris.target, test_size=0.25, stratify=iris.target, random_state=42)

# Pipeline = preprocessing + model in one object
pipe = Pipeline([("scale", StandardScaler()), ("clf", LogisticRegression(max_iter=200))])
pipe.fit(X_tr, y_tr)
print("LogReg accuracy:", accuracy_score(y_te, pipe.predict(X_te)))

forest = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_tr, y_tr)
print(classification_report(y_te, forest.predict(X_te), target_names=iris.target_names))

# Cross-validation + feature importance
print("5-fold CV:", cross_val_score(forest, iris.data, iris.target, cv=5).round(3))
for name, imp in zip(iris.feature_names, forest.feature_importances_):
    print(f"{name:20s} {imp:.3f}")
