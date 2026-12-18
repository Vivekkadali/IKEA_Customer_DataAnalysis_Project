select count(*) AS Total_Rows FROM dbo.RetailCombined;
select count(*) AS Failed_Dates FROM dbo.RetailCombined WHERE InvoiceDate is NULL;
select count(*) AS Failed_Prices FROM dbo.RetailCombined WHERE Price is NULL;

--check 1 missing cust ID
Select count(*) As Customer_ID_Missing From dbo.RetailCombined Where Customer_ID is NULL;

--Check 2 Missing DESC 
Select count(*) As Missing_Desc From dbo.RetailCombined Where Description is NULL;

--Check 3 Negative or Zero Quantity
Select COUNT(*) As Negative_Quantity From dbo.RetailCombined Where Quantity is NULL;

--Check 4 Exact Dulpicate Row 
Select Invoice, Stockcode, Description, Quantity, InvoiceDate, Price, Customer_ID, Country,
	COUNT(*) AS ExactDuplCount
	FROM dbo.RetailCombined
	GROUP BY Invoice, Stockcode, Description, Quantity, InvoiceDate, Price, Customer_ID, Country
	HAVING COUNT(*) > 1;
