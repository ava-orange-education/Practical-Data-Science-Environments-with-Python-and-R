### REGRESSION ###

# importing relevant packages 
import pandas as pd
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.model_selection import train_test_split
# URL to the Automobile dataset (data folder)
data_url = "https://archive.ics.uci.edu/ml/machine-learning-databases/autos/imports-85.data"

# Column names from the dataset's documentation

column_names = 
["symboling", "normalized_losses", "make", "fuel_type", "aspiration", "num_doors", "body_style", "drive_wheels", "engine_location", "wheel_base", "length", "width", "height", "curb_weight", "engine_type", "num_cylinders", "engine_size", "fuel_system","bore", "stroke", "compression_ratio", "horsepower", "peak_rpm", "city_mpg","highway_mpg","price"
]

# Load the dataset into a pandas DataFrame
df = pd.read_csv(data_url, names=column_names, na_values="?")
# Display the first few rows
df.head()

# Check missing values in horsepower
print("Missing values in horsepower:", df['horsepower'].isnull().sum())


plt.figure(figsize=(8, 5))
df['horsepower'].dropna().astype(float).hist(bins=30)
plt.title('Horsepower Distribution')
plt.xlabel('Horsepower')
plt.ylabel('Frequency')
plt.tight_layout()
plt.show()

#  Correlation matrix for numeric features
numeric_df = df.select_dtypes(include=['int64', 'float64'])
corr = numeric_df.corr()

# Set diagonal to NaN for better readability
mask = np.eye(len(corr), dtype=bool)
corr_masked = corr.mask(mask)

# Plot larger heatmap for better readability
plt.figure(figsize=(12, 10))
sns.heatmap(corr_masked, annot=True, cmap='coolwarm', fmt='.2f', square=True, mask=mask)
plt.title('Correlation Matrix of Numeric Features (Diagonal Hidden)')
plt.tight_layout()
plt.show()

# Select recommended features and the target
selected_features = [
    'curb_weight', 'engine_size', 'horsepower', 'compression_ratio', 'peak_rpm',
    'wheel_base', 'length', 'width', 'fuel_type', 'aspiration', 'engine_location',
    'drive_wheels', 'num_cylinders', 'body_style'
]
target = 'city_mpg'

# Create a new DataFrame
df_model = df[selected_features + [target]].dropna()

# Convert categorical columns to dummy variables
categorical_features = ['fuel_type', 'aspiration', 'engine_location', 'drive_wheels', 'num_cylinders', 'body_style']
df_model = pd.get_dummies(df_model, columns=categorical_features, drop_first=True)

# Split into features (X) and target (y)
X = df_model.drop(columns=[target])
y = df_model[target]

# Ensure numeric and clean input for VIF
X = X.apply(lambda col: pd.to_numeric(col, errors='coerce')).astype(float)
X = X.replace([np.inf, -np.inf], np.nan)
X = X.dropna()

# Compute VIF for each feature
vif_data = pd.DataFrame()
vif_data['Feature'] = X.columns
vif_data['VIF'] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]

print("\nVariance Inflation Factor (VIF):")
print(vif_data.sort_values(by='VIF', ascending=False))

# Create simple model with limited features
selected_features = [
    'horsepower',
    'curb_weight',
    'peak_rpm',
    'aspiration'
]

target = 'city_mpg'

# Create a new DataFrame
df_model = df[selected_features + [target]].dropna()

# Convert categorical columns to dummy variables

categorical_features = [
    'aspiration'
    ]
df_model = pd.get_dummies(df_model, columns=categorical_features, drop_first=True)

# Split into features (X) and target (y)
X = df_model.drop(columns=[target])
y = df_model[target]

# Dictionary to hold models
models = {
    'LinearRegression': LinearRegression(),
    'Ridge': Ridge(),
    'Lasso': Lasso(),
    'DecisionTree': DecisionTreeRegressor(),
    'RandomForest': RandomForestRegressor(),
    'GradientBoosting': GradientBoostingRegressor(),
    'KNN': KNeighborsRegressor()
}

# DataFrame to store results
results = pd.DataFrame(columns=['Model', 'R2 Score', 'MSE'])

# Train and evaluate each model
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    r2 = r2_score(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    results = pd.concat([results, pd.DataFrame([[name, r2, mse]], columns=['Model', 'R2 Score', 'MSE'])], ignore_index=True)

# Regression coefficients
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

coeff_df = pd.DataFrame({
    'Feature': X.columns,
    'Coefficient': lr_model.coef_
}).sort_values(by='Coefficient', ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(data=coeff_df, x='Coefficient', y='Feature', palette='coolwarm')
plt.title('Feature Importance (Linear Regression Coefficients)')
plt.axvline(0, color='gray', linestyle='--')
plt.tight_layout()
plt.show()

### CLASSIFICATION ###
from sklearn.feature_selection import SelectKBest, f_classif
from sklearn.metrics import ConfusionMatrixDisplay

# Let's make a copy of the dataframe df to modify it for classification 
df_copy = df.copy()

# Data-driven price range binning using quantiles

quantile_edges = df_class['price'].quantile([0, 0.33, 0.66, 1.0]).values
price_labels = ['Economy', 'Mid-range', 'Luxury']
df_class['price_range'] = pd.cut(df_class['price'], bins=quantile_edges, labels=price_labels, include_lowest=True)

# Features to use for classification
features_class = [
    'curb_weight', 'engine_size', 'horsepower', 'compression_ratio', 'peak_rpm',
    'wheel_base', 'length', 'width', 'fuel_type', 'aspiration', 'engine_location',
    'drive_wheels', 'num_cylinders', 'body_style'
]
df_class = df_class[features_class + ['price_range']].dropna()

# Convert categorical to dummy variables
cat_features_class = ['fuel_type', 'aspiration', 'engine_location', 'drive_wheels', 'num_cylinders', 'body_style']
df_class = pd.get_dummies(df_class, columns=cat_features_class, drop_first=True)

# Split into X and y
X_class = df_class.drop(columns='price_range')
y_class = df_class['price_range']

selector = SelectKBest(score_func=f_classif, k=10)
X_selected = selector.fit_transform(X_class, y_class)
selected_features = X_class.columns[selector.get_support()].tolist()
X_selected_df = pd.DataFrame(X_selected, columns=selected_features)

# Multiple Models with Hyperparameter Tuning and Evaluation
models = {
    'Logistic Regression': LogisticRegression(multi_class='multinomial', solver='lbfgs', max_iter=5000),
    'Random Forest': RandomForestClassifier(random_state=42),
    'K-Nearest Neighbors': KNeighborsClassifier(),
    'Gradient Boosting': GradientBoostingClassifier(random_state=42),
    'Decision Tree': DecisionTreeClassifier(random_state=42)
}

results = []

for name, model in models.items():
    model.fit(X_train_class, y_train_class)
    y_pred = model.predict(X_test_class)
    acc = accuracy_score(y_test_class, y_pred)
    f1 = f1_score(y_test_class, y_pred, average='weighted')
    results.append((name, acc, f1))
    print(f"\n{name} Classification Report:")
    print(classification_report(y_test_class, y_pred))

cm = confusion_matrix(y_test_class, y_pred, labels=price_labels)
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=price_labels)
disp.plot(cmap='Blues')
plt.title(f'Confusion Matrix - {name}')
plt.show()

# Plot ROC Curve
plt.figure(figsize=(8, 6))
for i in range(y_test_bin.shape[1]):
    fpr, tpr, _ = roc_curve(y_test_bin[:, i], y_proba[:, i])
    plt.plot(fpr, tpr, label=f"Class {price_labels[i]}")
plt.plot([0, 1], [0, 1], 'k--')
plt.title('ROC Curve (Random Forest)')
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate')
plt.legend()
plt.tight_layout()
plt.show()

### CLUSTERING ###
df_cluster = df_class.drop(columns=['price_range'])
X_cluster_scaled = scaler.fit_transform(df_cluster)

# Elbow and Silhouette Method
inertia = []
silhouette = []
K = range(2, 10)
for k in K:
    model = KMeans(n_clusters=k, random_state=42)
    model.fit(X_cluster_scaled)
    inertia.append(model.inertia_)
    silhouette.append(silhouette_score(X_cluster_scaled, model.labels_))

plt.figure(figsize=(10, 4))
plt.subplot(1, 2, 1)
plt.plot(K, inertia, marker='o')
plt.title('Elbow Method (Inertia)')
plt.xlabel('Number of clusters')
plt.ylabel('Inertia')

plt.subplot(1, 2, 2)
plt.plot(K, silhouette, marker='o')
plt.title('Silhouette Score')
plt.xlabel('Number of clusters')
plt.ylabel('Score')
plt.tight_layout()
plt.show()

# Join with classification labels to interpret
df_viz = df_class.copy()
df_viz['cluster'] = df_cluster['cluster']

# Select only numeric columns for aggregation
numeric_cols = df_viz.select_dtypes(include=[np.number]).columns
grouped_stats = df_viz.groupby('cluster')[numeric_cols].mean()

styled_output = grouped_stats.style\
    .background_gradient(cmap='YlGnBu')\
    .format(precision=0)\
    .set_caption("Mean Values of Numeric Features per Cluster")

styled_output

# Apply KMeans with chosen k (e.g., k=3)
kmeans = KMeans(n_clusters=4, random_state=42)
df_cluster['cluster'] = kmeans.fit_predict(X_cluster_scaled)
# Pairplot of selected features by cluster
sns.pairplot(df_viz[['curb_weight', 'engine_size', 'horsepower', 'cluster']], hue='cluster', palette='Set2')
plt.suptitle("Feature Distributions by Cluster", y=1.02)
plt.show()

