-- Core Financial Transaction Ledger Table
CREATE TABLE public.account_transactions (
    transaction_id UUID PRIMARY KEY,
    account_id VARCHAR(50) NOT NULL,
    customer_name VARCHAR(100) NOT NULL,
    amount NUMERIC(12, 2) NOT NULL,
    transaction_type VARCHAR(20) NOT NULL, -- DEPOSIT, WITHDRAWAL, TRANSFER
    status VARCHAR(20) NOT NULL,           -- SUCCESS, FAILED, PENDING
    created_at TIMESTAMP WITH TIME ZONE DEFAULT TIMEZONE('utc'::text, NOW()) NOT NULL
);

-- Indexing for performance (Hiring managers love to see this!)
-- Since dbt and Kafka will be filtering by time and status, indexes are critical.
CREATE INDEX idx_tx_created_at ON public.account_transactions(created_at DESC);
CREATE INDEX idx_tx_status ON public.account_transactions(status);