-- 1. حساب إجمالي المبيعات وعدد العمليات لكل دولة (Geographical Sales Performance)
SELECT 
    c.Country,
    COUNT(t.TransactionID) as Total_Orders,
    SUM(t.Amount) as Total_Revenue
FROM Fact_Transactions t
JOIN Dim_Customers c ON t.CustomerID = c.CustomerID
GROUP BY c.Country
ORDER BY Total_Revenue DESC;

-- 2. تحديد المنتجات الأكثر مبيعاً بناءً على العائد المالي (Top Performing Products)
SELECT 
    Product,
    COUNT(TransactionID) as Units_Sold,
    SUM(Amount) as Product_Revenue
FROM Fact_Transactions
GROUP BY Product
ORDER BY Product_Revenue DESC;
