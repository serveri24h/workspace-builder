-- Create a sample schema (optional, defaults to "public") 
CREATE SCHEMA IF NOT EXISTS app; 

-- Create a sample table 
CREATE TABLE IF NOT EXISTS 
    app.users ( 
        id SERIAL PRIMARY KEY, 
        username VARCHAR(50) UNIQUE NOT NULL, 
        email VARCHAR(100) UNIQUE NOT NULL, 
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
    ); 
    
-- Insert a test row 
INSERT INTO app.users 
    (username, email) VALUES ('admin', 'admin@example.com') 
    ON CONFLICT (username) DO NOTHING;