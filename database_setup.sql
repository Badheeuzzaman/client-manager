-- Client Manager Database Setup
-- Run this script to create the database and tables for the Client Management System

CREATE DATABASE IF NOT EXISTS clientmanager;
USE clientmanager;

-- Create clients table
CREATE TABLE IF NOT EXISTS clients (
    id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    phone VARCHAR(20),
    company VARCHAR(200),
    position VARCHAR(100),
    industry VARCHAR(100),
    status VARCHAR(50) DEFAULT 'prospect',
    address TEXT,
    city VARCHAR(100),
    state VARCHAR(50),
    country VARCHAR(100),
    postal_code VARCHAR(20),
    website VARCHAR(255),
    deal_value DECIMAL(15, 2) DEFAULT 0.00,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_company (company),
    INDEX idx_status (status),
    INDEX idx_industry (industry)
);

-- Insert sample data
INSERT INTO clients (first_name, last_name, email, phone, company, position, industry, status, city, country, deal_value, notes) VALUES
('Sarah', 'Johnson', 'sarah.johnson@techcorp.com', '+1-555-0101', 'TechCorp Solutions', 'CEO', 'Technology', 'active', 'San Francisco', 'USA', 150000.00, 'Key decision maker, interested in enterprise solutions'),
('Michael', 'Chen', 'michael.chen@innovate.io', '+1-555-0102', 'Innovate Labs', 'CTO', 'Technology', 'active', 'Seattle', 'USA', 250000.00, 'Technical lead, focus on AI/ML products'),
('Emily', 'Rodriguez', 'emily.r@financepro.com', '+1-555-0103', 'Finance Pro Inc', 'CFO', 'Finance', 'prospect', 'New York', 'USA', 75000.00, 'Interested in financial analytics tools'),
('James', 'Anderson', 'j.anderson@healthplus.com', '+1-555-0104', 'HealthPlus Medical', 'Director', 'Healthcare', 'active', 'Boston', 'USA', 180000.00, 'Healthcare software integration project'),
('Lisa', 'Thompson', 'lisa.t@retailking.com', '+1-555-0105', 'Retail King LLC', 'VP Operations', 'Retail', 'prospect', 'Chicago', 'USA', 95000.00, 'Looking for inventory management system'),
('David', 'Martinez', 'david.m@edutech.org', '+1-555-0106', 'EduTech Academy', 'Principal', 'Education', 'inactive', 'Austin', 'USA', 45000.00, 'On hold - budget constraints'),
('Rachel', 'Kim', 'rachel.kim@designstudio.com', '+1-555-0107', 'Design Studio Co', 'Creative Director', 'Marketing', 'active', 'Los Angeles', 'USA', 125000.00, 'Marketing automation platform client'),
('Robert', 'Brown', 'robert.b@manufacturing.com', '+1-555-0108', 'Brown Manufacturing', 'Operations Manager', 'Manufacturing', 'prospect', 'Detroit', 'USA', 200000.00, 'Industrial IoT solutions inquiry'),
('Jennifer', 'Lee', 'jennifer.lee@consulting.com', '+1-555-0109', 'Lee Consulting Group', 'Partner', 'Consulting', 'active', 'Washington DC', 'USA', 175000.00, 'Long-term consulting engagement'),
('Thomas', 'Wilson', 'thomas.w@realestate.com', '+1-555-0110', 'Wilson Realty', 'Broker', 'Real Estate', 'prospect', 'Miami', 'USA', 85000.00, 'Property management software demo scheduled');

-- Display confirmation
SELECT 'Database setup complete!' AS message;
SELECT COUNT(*) AS total_clients FROM clients;
