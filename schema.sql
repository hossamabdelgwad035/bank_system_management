-- ============================================================
--  bank_system — correct schema
--  Run this once before starting the application.
-- ============================================================

CREATE DATABASE IF NOT EXISTS bank_system
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE bank_system;

-- ------------------------------------------------------------
-- customers
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT          NOT NULL AUTO_INCREMENT,
    full_name   VARCHAR(100) NOT NULL,
    phone       VARCHAR(20)  NOT NULL,
    email       VARCHAR(100) NOT NULL UNIQUE,
    password    VARCHAR(255) NOT NULL,
    created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (customer_id)
) ENGINE=InnoDB;

-- ------------------------------------------------------------
-- accounts
-- account_number → AUTO_INCREMENT (never set from Python)
-- customer_id    → FK to customers, never NULL, never 0
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS accounts (
    account_number INT            NOT NULL AUTO_INCREMENT,
    customer_id    INT            NOT NULL,
    balance        DECIMAL(15, 2) NOT NULL DEFAULT 0.00,
    created_at     TIMESTAMP      NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (account_number),
    CONSTRAINT fk_accounts_customer
        FOREIGN KEY (customer_id)
        REFERENCES customers (customer_id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
) ENGINE=InnoDB;
