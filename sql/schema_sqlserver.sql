IF OBJECT_ID('dbo.WorkOrders', 'U') IS NOT NULL
    DROP TABLE dbo.WorkOrders;

IF OBJECT_ID('dbo.ScadaAlarms', 'U') IS NOT NULL
    DROP TABLE dbo.ScadaAlarms;

CREATE TABLE dbo.WorkOrders (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    AssetId NVARCHAR(50) NOT NULL,
    OpenedDate DATE NOT NULL,
    ClosedDate DATE NULL,
    Priority NVARCHAR(20) NULL,
    Status NVARCHAR(20) NULL,
    District NVARCHAR(50) NULL,
    Description NVARCHAR(255) NULL
);

CREATE TABLE dbo.ScadaAlarms (
    Id INT IDENTITY(1,1) PRIMARY KEY,
    AssetId NVARCHAR(50) NOT NULL,
    AlarmTime DATETIME2 NOT NULL,
    AlarmType NVARCHAR(100) NULL,
    Severity NVARCHAR(20) NULL,
    ClearedTime DATETIME2 NULL
);
