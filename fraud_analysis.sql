-- Credit Card Fraud Detection Project
-- SQL Analysis

CREATE DATABASE FraudDetection;

USE FraudDetection;

CREATE TABLE transactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    transaction_time DOUBLE,
    amount DECIMAL(12,2),
    actual_class INT,
    predicted_class INT,
    fraud_probability DOUBLE
);

-- 1. Total transactions
SELECT COUNT(*) AS total_transactions
FROM transactions;

-- 2. Actual fraud transactions
SELECT COUNT(*) AS actual_fraud
FROM transactions
WHERE actual_class = 1;

-- 3. Predicted fraud transactions
SELECT COUNT(*) AS predicted_fraud
FROM transactions
WHERE predicted_class = 1;

-- 4. Total predicted fraud amount
SELECT SUM(amount) AS fraud_amount
FROM transactions
WHERE predicted_class = 1;

-- 5. Compare actual and predicted results
SELECT actual_class, predicted_class,
COUNT(*) AS transaction_count
FROM transactions
GROUP BY actual_class, predicted_class;

-- 6. High probability fraud transactions
SELECT *
FROM transactions
WHERE fraud_probability >= 0.80
ORDER BY fraud_probability DESC;
