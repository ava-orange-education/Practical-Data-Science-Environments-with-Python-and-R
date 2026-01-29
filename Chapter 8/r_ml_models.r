# Required libraries
library(tidyverse)
library(caret)
library(GGally)
library(car)
library(corrplot)
library(data.table)
library(randomForest)
library(gbm)
library(MASS)
library(glmnet)
library(e1071)

# Load dataset
data_url <- "https://archive.ics.uci.edu/ml/machine-learning-databases/autos/imports-85.data"
column_names <- c(
  "symboling", "normalized_losses", "make", "fuel_type", "aspiration", "num_doors",
  "body_style", "drive_wheels", "engine_location", "wheel_base", "length", "width",
  "height", "curb_weight", "engine_type", "num_cylinders", "engine_size", "fuel_system",
  "bore", "stroke", "compression_ratio", "horsepower", "peak_rpm", "city_mpg",
  "highway_mpg", "price"
)

df <- fread(data_url, na.strings = "?", col.names = column_names)

# Exploratory Data Analysis
cat("\nDataset shape:\n")
print(dim(df))
cat("\nData types and non-null values:\n")
print(str(df))

cat("\nSummary statistics:\n")
print(summary(df))

cat("\nMissing values per column:\n")
print(colSums(is.na(df)))

cat("\nUnique values in categorical columns:\n")
categorical_cols <- names(df)[sapply(df, is.character)]
sapply(df[, ..categorical_cols], function(x) length(unique(x)))

# Frequency tables
cat("\nFuel type distribution:\n")
print(table(df$fuel_type))

cat("\nBody style distribution:\n")
print(table(df$body_style))

# Correlation plot
numeric_df <- df %>% select_if(is.numeric)
corr <- cor(na.omit(numeric_df), use = "pairwise.complete.obs")
corrplot(corr, method = "color", type = "upper", tl.cex = 0.7, number.cex = 0.7)

# Histograms
df %>% filter(!is.na(price)) %>%
  ggplot(aes(as.numeric(price))) +
  geom_histogram(bins = 30, fill = "skyblue") +
  labs(title = "Price Distribution", x = "Price", y = "Frequency")

df %>% filter(!is.na(horsepower)) %>%
  ggplot(aes(as.numeric(horsepower))) +
  geom_histogram(bins = 30, fill = "lightgreen") +
  labs(title = "Horsepower Distribution", x = "Horsepower", y = "Frequency")

# Boxplot: Price by Fuel Type
df %>% filter(!is.na(price)) %>%
  ggplot(aes(fuel_type, as.numeric(price))) +
  geom_boxplot(fill = "lightcoral") +
  labs(title = "Price by Fuel Type", x = "Fuel Type", y = "Price")

# ========================
# Regression Preparation
# ========================

selected_features <- c(
  'curb_weight', 'engine_size', 'horsepower', 'compression_ratio', 'peak_rpm',
  'wheel_base', 'length', 'width', 'fuel_type', 'aspiration', 'engine_location',
  'drive_wheels', 'num_cylinders', 'body_style'
)
target <- 'city_mpg'

df_model <- df[, c(selected_features, target), with = FALSE] %>% na.omit()

# Convert categorical variables to dummy variables
df_model <- dummyVars(~ ., data = df_model, fullRank = TRUE) %>%
  predict(newdata = df_model) %>%
  as.data.frame()

# Split data
set.seed(42)
trainIndex <- createDataPartition(df_model[, target], p = 0.8, list = FALSE)
train <- df_model[trainIndex, ]
test <- df_model[-trainIndex, ]

X_train <- train[, !names(train) %in% target]
y_train <- train[, target]
X_test <- test[, !names(test) %in% target]
y_test <- test[, target]

# VIF Calculation
vif_model <- lm(city_mpg ~ ., data = train)
vif_vals <- vif(vif_model)
vif_df <- data.frame(Feature = names(vif_vals), VIF = vif_vals)
print(vif_df[order(-vif_df$VIF), ])

# ========================
# Model Training & Testing
# ========================

models <- list(
  LinearRegression = train,
  Ridge = function(...) train(..., method = "ridge"),
  Lasso = function(...) train(..., method = "lasso"),
  DecisionTree = function(...) train(..., method = "rpart"),
  RandomForest = function(...) train(..., method = "rf"),
  GradientBoosting = function(...) train(..., method = "gbm", verbose = FALSE),
  KNN = function(...) train(..., method = "knn")
)

results <- data.frame(Model = character(), R2 = numeric(), MSE = numeric(), stringsAsFactors = FALSE)

for (name in names(models)) {
  model <- models[[name]](X_train, y_train, trControl = trainControl(method = "none"))
  pred <- predict(model, X_test)
  r2 <- R2(pred, y_test)
  mse <- mean((y_test - pred)^2)
  results <- rbind(results, data.frame(Model = name, R2 = r2, MSE = mse))
}

print(results[order(-results$R2), ])

# ========================
# Visualizations
# ========================

results %>%
  ggplot(aes(reorder(Model, R2), R2)) +
  geom_col(fill = "steelblue") +
  coord_flip() +
  labs(title = "Model Comparison: R² Score", x = "Model", y = "R² Score")

results %>%
  ggplot(aes(reorder(Model, -MSE), MSE)) +
  geom_col(fill = "darkorange") +
  coord_flip() +
  labs(title = "Model Comparison: Mean Squared Error", x = "Model", y = "MSE")

# ========================
# Linear Coefficients Plot
# ========================

linear_model <- lm(city_mpg ~ ., data = train)
coeff_df <- data.frame(
  Feature = names(coef(linear_model))[-1],
  Coefficient = coef(linear_model)[-1]
)

ggplot(coeff_df, aes(x = reorder(Feature, Coefficient), y = Coefficient)) +
  geom_bar(stat = "identity", fill = "skyblue") +
  coord_flip() +
  labs(title = "Feature Importance (Linear Regression)", x = "Feature", y = "Coefficient")

### CLASSIFICATION ###

library(tidyverse)
library(caret)
library(randomForest)
library(e1071)
library(pROC)
library(factoextra)
library(cluster)
library(reshape2)
library(GGally)
library(NbClust)
library(glmnet)

# Load Data
data_url <- "https://archive.ics.uci.edu/ml/machine-learning-databases/autos/imports-85.data"
column_names <- c("symboling", "normalized_losses", "make", "fuel_type", "aspiration", "num_doors",
                  "body_style", "drive_wheels", "engine_location", "wheel_base", "length", "width",
                  "height", "curb_weight", "engine_type", "num_cylinders", "engine_size", "fuel_system",
                  "bore", "stroke", "compression_ratio", "horsepower", "peak_rpm", "city_mpg",
                  "highway_mpg", "price")
df <- read.csv(data_url, header = FALSE, na.strings = "?", col.names = column_names, stringsAsFactors = TRUE)

# Preprocessing
df <- df[complete.cases(df$price), ]
df$price <- as.numeric(as.character(df$price))

# Create price_range based on quantiles
quantiles <- quantile(df$price, probs = c(0, 0.33, 0.66, 1))
df$price_range <- cut(df$price, breaks = quantiles, labels = c("Economy", "Mid-range", "Luxury"), include.lowest = TRUE)

# Feature Selection
features <- c("curb_weight", "engine_size", "horsepower", "compression_ratio", "peak_rpm",
              "wheel_base", "length", "width", "fuel_type", "aspiration", "engine_location",
              "drive_wheels", "num_cylinders", "body_style")
df_model <- df[, c(features, "price_range")]
df_model <- df_model[complete.cases(df_model), ]

# Convert categorical variables
df_model <- dummyVars(price_range ~ ., data = df_model, fullRank = TRUE) %>%
  predict(newdata = df_model) %>%
  as.data.frame() %>%
  cbind(price_range = df$price_range[complete.cases(df_model)])

# Standardization
scaler <- preProcess(df_model[, -ncol(df_model)], method = c("center", "scale"))
X_scaled <- predict(scaler, df_model[, -ncol(df_model)])
y <- df_model$price_range

# Feature selection using ANOVA F-test
anova_scores <- apply(X_scaled, 2, function(x) summary(aov(x ~ y))[[1]][["F value"]][1])
top_features <- names(sort(anova_scores, decreasing = TRUE)[1:10])
X_selected <- X_scaled[, top_features]

# Train-test split
set.seed(42)
train_index <- createDataPartition(y, p = 0.8, list = FALSE)
X_train <- X_selected[train_index, ]
X_test <- X_selected[-train_index, ]
y_train <- y[train_index]
y_test <- y[-train_index]

# Models
models <- list(
  Logistic = train(x = X_train, y = y_train, method = "multinom", trace = FALSE),
  RandomForest = train(x = X_train, y = y_train, method = "rf"),
  KNN = train(x = X_train, y = y_train, method = "knn"),
  GradientBoosting = train(x = X_train, y = y_train, method = "gbm", verbose = FALSE),
  DecisionTree = train(x = X_train, y = y_train, method = "rpart")
)

# Evaluation
results <- data.frame(Model = character(), Accuracy = numeric(), F1 = numeric())

for (name in names(models)) {
  pred <- predict(models[[name]], X_test)
  acc <- mean(pred == y_test)
  f1 <- F_meas(data = pred, reference = y_test, relevant = levels(y_test))
  results <- rbind(results, data.frame(Model = name, Accuracy = acc, F1 = f1))
  cat("\n", name, "Classification Report\n")
  print(confusionMatrix(pred, y_test))
}

# Accuracy & F1 Plot
results_long <- melt(results, id.vars = "Model")
ggplot(results_long, aes(x = reorder(Model, -value), y = value, fill = variable)) +
  geom_bar(stat = "identity", position = position_dodge()) +
  labs(title = "Model Accuracy & F1 Score Comparison", y = "", x = "Model") +
  theme_minimal()

# ROC Curve for Random Forest
rf_model <- models$RandomForest
rf_probs <- predict(rf_model, X_test, type = "prob")
y_test_bin <- model.matrix(~ y_test - 1)

par(mfrow = c(1, 1))
for (i in 1:ncol(rf_probs)) {
  roc_obj <- roc(y_test_bin[, i], rf_probs[, i])
  plot(roc_obj, col = i + 1, main = "ROC Curves", add = i != 1)
}
legend("bottomright", legend = colnames(rf_probs), col = 2:(ncol(rf_probs) + 1), lwd = 2)

### CLUSTERING ###

# Use full X_scaled for clustering
set.seed(42)
fviz_nbclust(X_scaled, kmeans, method = "wss") + labs(title = "Elbow Method")
fviz_nbclust(X_scaled, kmeans, method = "silhouette") + labs(title = "Silhouette Method")

# KMeans with k = 3
kmeans_model <- kmeans(X_scaled, centers = 3, nstart = 25)
df_model$cluster <- factor(kmeans_model$cluster)

# PCA for visualization
pca_res <- prcomp(X_scaled, center = TRUE, scale. = TRUE)
pca_df <- data.frame(pca_res$x[, 1:2], Cluster = df_model$cluster)

ggplot(pca_df, aes(x = PC1, y = PC2, color = Cluster)) +
  geom_point(alpha = 0.7) +
  labs(title = "PCA Cluster Visualization") +
  theme_minimal()
