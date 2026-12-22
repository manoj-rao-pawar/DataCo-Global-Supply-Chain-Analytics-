use Dataco;
SELECT * FROM dataco.datacosupplychaindataset;

CREATE VIEW Customer_Details AS
SELECT
    `Customer Id` AS Customer_Id,
    CONCAT(`Customer Fname`, ' ', `Customer Lname`) AS Customer_Name,
    `Customer City`,
    `Customer Country`,
    `Customer State`,
    `Customer Street`,
    `Customer Zipcode`
FROM dataco.dataco_supplychain;

SHOW FULL TABLES
WHERE Table_type = 'VIEW';

CREATE VIEW Order_Details AS
SELECT 
`Order Customer Id`,
`Category Id`,
`Order City`,
`Order Country`,
`order date (DateOrders)`,
`Order Id`,
`Order Item Cardprod Id`,
`Order Item Discount`,
`Order Item Discount Rate`,
`Order Item Id`,
`Order Item Product Price`,
`Order Item Profit Ratio`,
`Order Item Quantity`,
`Sales`,
`Order Item Total`,
`Order Region`,
`Order State`,
`Order Status`,
`Order Zipcode`
FROM dataco.dataco_supplychain;

SHOW FULL TABLES
WHERE Table_type = 'VIEW';

CREATE VIEW Shipping_Details AS
SELECT 
`Type`,
`Days for shipping (real)`,
`Days for shipment (scheduled)`,
`Benefit per order`,
`order date (DateOrders)`,
`Order Id`,
`Customer Id`,
`Category Id`,
`Sales per customer`,
`Delivery Status`,
`Order Item Id`,
`Late_delivery_risk`,
`shipping date (DateOrders)`,
`Shipping Mode`
FROM dataco.dataco_supplychain;

CREATE VIEW Product_Details AS
SELECT 
`Order Id`,
`Customer Id`,
`Category Id`,
`Department Id`,
`Department Name`,
`Market`,
`Order Item Quantity`,
`Product Card Id`,
`Product Category Id`
`Product Description`,
`Product Name`,
`Product Price`,
`Product Status`,
`order date (DateOrders)`
FROM dataco.dataco_supplychain;

use Dataco;
SELECT * FROM dataco.dataco_supplychain;


#Count distinct orders
SELECT COUNT(DISTINCT `Order Id`) AS Total_Orders
FROM dataco.dataco_supplychain;

SELECT COUNT(`Order Item Id`) AS Total_Order_Items
FROM dataco.dataco_supplychain;

SELECT COUNT(DISTINCT `Order Item Id`) AS Total_Unique_Order_Items
FROM dataco.dataco_supplychain;

#Count order items. 
SELECT COUNT(`Product Name`) AS Total_Order_Items
FROM dataco.dataco_supplychain;

SELECT COUNT(DISTINCT `Product Name`) AS Total_Unique_Order_Items
FROM dataco.dataco_supplychain;

SELECT DISTINCT `Product Name` AS Total_Unique_Order_Items
FROM dataco.dataco_supplychain;

#Sum total units. 
SELECT SUM(`Order Item Quantity`) AS Total_Units_Sold
FROM dataco.dataco_supplychain;

#Find highest and lowest item/order sales.
SELECT *
FROM dataco.dataco_supplychain
ORDER BY `Order Item Total` DESC
LIMIT 1;

SELECT *
FROM dataco.dataco_supplychain
ORDER BY `Order Item Total` Asc
LIMIT 1;

#Count orders by shipping mode. 

SELECT
    `Shipping Mode`,
    COUNT(DISTINCT `Order Id`) AS Total_Orders
FROM dataco.dataco_supplychain
GROUP BY `Shipping Mode`
ORDER BY Total_Orders DESC;

#Count orders by region
SELECT
    `Order Region`,
    COUNT(DISTINCT `Order Id`) AS Total_Orders
FROM dataco.dataco_supplychain
GROUP BY `Order Region`
ORDER BY Total_Orders DESC;

#Calculate sales by product category
SELECT
    `Category Name`,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM dataco.dataco_supplychain
GROUP BY `Category Name`
ORDER BY Total_Sales DESC;

#Calculate monthly order volume.
SELECT
    YEAR(`Order Date (DateOrders)`) AS Order_Year,
    MONTH(`Order Date (DateOrders)`) AS Order_Month,
    COUNT(DISTINCT `Order Id`) AS Order_Volume
FROM dataco.dataco_supplychain
GROUP BY
    YEAR(`Order Date (DateOrders)`),
    MONTH(`Order Date (DateOrders)`)
ORDER BY
    Order_Year,
    Order_Month;
    
#Calculate late-order count by shipping mode.
SELECT 
    `Shipping Mode`,
    COUNT(DISTINCT `Order Id`) AS Late_Order_Count
FROM dataco.dataco_supplychain
WHERE
    Late_delivery_risk = 1
GROUP BY `Shipping Mode`
ORDER BY Late_Order_Count DESC;

#Find top ten products by units.
SELECT
    `Product Name`,
    SUM(`Order Item Quantity`) AS Units_Sold
FROM dataco.dataco_supplychain
GROUP BY `Product Name`
ORDER BY Units_Sold DESC
LIMIT 10;

#Find top ten regions by sales.
SELECT
    `Order Region`,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM dataco.dataco_supplychain
GROUP BY `Order Region`
ORDER BY Total_Sales DESC
LIMIT 10;

#Compare actual and scheduled shipping days by mode
SELECT
    `Shipping Mode`,
    ROUND(AVG(`Days for shipping (real)`), 0) AS Avg_Actual_Shipping_Days,
    ROUND(AVG(`Days for shipment (scheduled)`), 0) AS Avg_Scheduled_Shipping_Days,
    ROUND(
        AVG(`Days for shipping (real)`) -
        AVG(`Days for shipment (scheduled)`),
        0
    ) AS Avg_Delay_Days
FROM dataco.dataco_supplychain
GROUP BY `Shipping Mode`
ORDER BY Avg_Delay_Days DESC;

#Rank regions by late rate.
SELECT
    `Order Region`,
    COUNT(DISTINCT `Order Id`) AS Total_Orders,
    SUM(Late_delivery_risk) AS Late_Orders,
    ROUND(
        SUM(Late_delivery_risk) * 100.0 /
        COUNT(DISTINCT `Order Id`),
        2
    ) AS Late_Rate_Percentage
FROM dataco.dataco_supplychain
GROUP BY `Order Region`
ORDER BY Late_Rate_Percentage DESC;

#Calculate month-over-month growth.
WITH MonthlySales AS (
    SELECT
        DATE_FORMAT(`Order Date (DateOrders)`, '%Y-%m') AS Month,
        SUM(Sales) AS Total_Sales
	FROM dataco.dataco_supplychain
    GROUP BY DATE_FORMAT(`Order Date (DateOrders)`, '%Y-%m')
)
SELECT
    Month,
    Total_Sales,
    LAG(Total_Sales) OVER (ORDER BY Month) AS Previous_Month_Sales,
    ROUND(
        (
            Total_Sales -
            LAG(Total_Sales) OVER (ORDER BY Month)
        ) * 100.0 /
        LAG(Total_Sales) OVER (ORDER BY Month),
        2
    ) AS MoM_Growth_Percentage
FROM MonthlySales;

#Find the top five products per region.
WITH ProductSales AS (
    SELECT
        `Order Region`,
        `Product Name`,
        SUM(Sales) AS Total_Sales,
        DENSE_RANK() OVER (
            PARTITION BY `Order Region`
            ORDER BY SUM(Sales) DESC
        ) AS Product_Rank
	FROM dataco.dataco_supplychain
    GROUP BY `Order Region`, `Product Name`
)
SELECT
    `Order Region`,
    `Product Name`,
    Total_Sales,
    Product_Rank
FROM ProductSales
WHERE Product_Rank <= 5
ORDER BY `Order Region`, Product_Rank;

#Find customers who have placed more orders than the average customer.
SELECT
    `Customer Id`,
    CONCAT(`Customer Fname`, ' ', `Customer Lname`) AS customer_name,
    COUNT(DISTINCT `Order Id`) AS total_orders
FROM dataco.dataco_supplychain
GROUP BY
    `Customer Id`,
   `Customer Fname`,
    `Customer Lname`
HAVING COUNT(DISTINCT `Order Id`) >
(
    SELECT AVG(order_count)
    FROM (
        SELECT COUNT(DISTINCT `Order Id`) AS order_count
        FROM dataco.dataco_supplychain
        GROUP BY `Customer Id`
    ) t
)
ORDER BY total_orders DESC;

# Identify the top 10 customers contributing the highest sales.
SELECT
    `Customer Id` AS Customer_ID,
    CONCAT(`Customer Fname`, ' ', `Customer Lname`) AS Customer_Name,
    `Customer City` AS City,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM dataco.dataco_supplychain
GROUP BY
    `Customer Id`,
    `Customer Fname`,
    `Customer Lname`,
    `Customer City`
ORDER BY Total_Sales DESC
LIMIT 10;

#Calculate each region's percentage contribution to total late deliveries.
SELECT
    `Order Region`,
    COUNT(*) AS Late_Delivery_Count,
    ROUND(
        COUNT(*) * 100.0 /
        (
            SELECT COUNT(*)
            FROM dataco.dataco_supplychain
            WHERE Late_delivery_risk = 1
        ),
        2
    ) AS Late_Delivery_Contribution_Percentage
FROM dataco.dataco_supplychain
WHERE Late_delivery_risk = 1
GROUP BY `Order Region`
ORDER BY Late_Delivery_Contribution_Percentage DESC;

#Find the difference between each month's sales and the previous month's sales.
SELECT
    DATE_FORMAT(
        STR_TO_DATE(`Order Date (DateOrders)`, '%m/%d/%Y'),
        '%Y-%m'
    ) AS Month
FROM dataco.dataco_supplychain;
WITH MonthlySales AS (
    SELECT
        DATE_FORMAT(`Order Date (DateOrders)`, '%Y-%m') AS Month,
        ROUND(SUM(Sales), 2) AS Total_Sales
    FROM dataco.dataco_supplychain
    GROUP BY DATE_FORMAT(`Order Date (DateOrders)`, '%Y-%m')
)
SELECT
    Month,
    Total_Sales,
    LAG(Total_Sales) OVER (ORDER BY Month) AS Previous_Month_Sales,
    ROUND(
        Total_Sales -
        LAG(Total_Sales) OVER (ORDER BY Month),
        2
    ) AS Sales_Difference
FROM MonthlySales
ORDER BY Month;

#Calculate month-over-month sales growth percentage.
SELECT
    DATE_FORMAT(
        STR_TO_DATE(`Order Date (DateOrders)`, '%m/%d/%Y'),
        '%Y-%m'
    ) AS Month
FROM dataco.dataco_supplychain;

WITH MonthlySales AS (
    SELECT
        DATE_FORMAT(`Order Date (DateOrders)`, '%Y-%m') AS Month,
        SUM(Sales) AS Total_Sales
    FROM dataco.dataco_supplychain
    GROUP BY DATE_FORMAT(`Order Date (DateOrders)`, '%Y-%m')
)
SELECT
    Month,
    ROUND(Total_Sales, 2) AS Total_Sales,
    ROUND(
        LAG(Total_Sales) OVER (ORDER BY Month),
        2
    ) AS Previous_Month_Sales,
    ROUND(
        (
            Total_Sales -
            LAG(Total_Sales) OVER (ORDER BY Month)
        ) * 100.0 /
        LAG(Total_Sales) OVER (ORDER BY Month),
        2
    ) AS MoM_Growth_Percentage
FROM MonthlySales
ORDER BY Month;

SELECT
    DATE_FORMAT(`Order Date (DateOrders)`, '%Y-%m') AS Month,
    COUNT(*) AS Records
FROM dataco.dataco_supplychain
GROUP BY Month;