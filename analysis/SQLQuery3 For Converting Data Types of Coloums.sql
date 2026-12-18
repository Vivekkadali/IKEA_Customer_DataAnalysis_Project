SELECT
     Invoice, Stockcode, Description, Quantity,

     COALESCE(
         TRY_CONVERT(datetime2, InvoiceDate, 120),
         TRY_CONVERT(datetime2, InvoiceDate, 105)
     ) AS InvoiceDate,

     TRY_CONVERT(decimal(10,2), price) AS price,
     Customer_ID, country, '2009-2010' AS SourceSheet
INTO dbo.RetailCombined
FROM dbo.[year 2009-2010]

UNION ALL

SELECT
    Invoice, Stockcode, Description, Quantity,

    COALESCE(
         TRY_CONVERT(datetime2, InvoiceDate, 120),
         TRY_CONVERT(datetime2, InvoiceDate, 105)
     ) AS InvoiceDate,

     TRY_CONVERT(decimal(10,2), price) AS price,
     Customer_ID, country, '2010-2011' AS SourceSheet
FROM dbo.[year 2010-2011];