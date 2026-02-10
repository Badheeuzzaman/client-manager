from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime, date
import mysql.connector
from mysql.connector import Error
import os
from decimal import Decimal

app = FastAPI(
    title="Client Manager API",
    description="Professional Client Management System",
    version="2.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD', 'password'),
    'database': os.getenv('DB_NAME', 'clientmanager')
}

# Pydantic Models
class ClientBase(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    phone: Optional[str] = Field(None, max_length=20)
    company: Optional[str] = Field(None, max_length=200)
    position: Optional[str] = Field(None, max_length=100)
    industry: Optional[str] = Field(None, max_length=100)
    status: str = Field(default="prospect")  # prospect, active, inactive
    address: Optional[str] = None
    city: Optional[str] = Field(None, max_length=100)
    state: Optional[str] = Field(None, max_length=50)
    country: Optional[str] = Field(None, max_length=100)
    postal_code: Optional[str] = Field(None, max_length=20)
    website: Optional[str] = Field(None, max_length=255)
    deal_value: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None

class ClientCreate(ClientBase):
    pass

class ClientUpdate(BaseModel):
    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    company: Optional[str] = Field(None, max_length=200)
    position: Optional[str] = Field(None, max_length=100)
    industry: Optional[str] = Field(None, max_length=100)
    status: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = Field(None, max_length=100)
    state: Optional[str] = Field(None, max_length=50)
    country: Optional[str] = Field(None, max_length=100)
    postal_code: Optional[str] = Field(None, max_length=20)
    website: Optional[str] = Field(None, max_length=255)
    deal_value: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None

class Client(ClientBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# Database helper functions
def get_db_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Database connection failed: {str(e)}")

def init_db():
    connection = get_db_connection()
    cursor = connection.cursor()
    
    cursor.execute("""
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
        )
    """)
    
    connection.commit()
    cursor.close()
    connection.close()

@app.on_event("startup")
async def startup_event():
    init_db()

# API Endpoints
@app.get("/")
async def root():
    return {
        "message": "Client Manager API",
        "version": "2.0.0",
        "endpoints": "/docs"
    }

# CREATE - Add new client
@app.post("/api/clients", response_model=Client, status_code=201)
async def create_client(client: ClientCreate):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    
    # Check if email already exists
    cursor.execute("SELECT id FROM clients WHERE email = %s", (client.email,))
    if cursor.fetchone():
        cursor.close()
        connection.close()
        raise HTTPException(status_code=400, detail="Email already exists")
    
    query = """
        INSERT INTO clients (
            first_name, last_name, email, phone, company, position, 
            industry, status, address, city, state, country, 
            postal_code, website, deal_value, notes
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    
    values = (
        client.first_name, client.last_name, client.email, client.phone,
        client.company, client.position, client.industry, client.status,
        client.address, client.city, client.state, client.country,
        client.postal_code, client.website, client.deal_value, client.notes
    )
    
    try:
        cursor.execute(query, values)
        connection.commit()
        client_id = cursor.lastrowid
        
        cursor.execute("SELECT * FROM clients WHERE id = %s", (client_id,))
        created_client = cursor.fetchone()
        
        return created_client
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Failed to create client: {str(e)}")
    finally:
        cursor.close()
        connection.close()

# READ - Get all clients with optional filters
@app.get("/api/clients", response_model=List[Client])
async def get_clients(
    status: Optional[str] = None,
    industry: Optional[str] = None,
    search: Optional[str] = None,
    limit: int = Query(100, ge=1, le=1000),
    offset: int = Query(0, ge=0)
):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    
    query = "SELECT * FROM clients WHERE 1=1"
    params = []
    
    if status:
        query += " AND status = %s"
        params.append(status)
    
    if industry:
        query += " AND industry = %s"
        params.append(industry)
    
    if search:
        query += """ AND (
            first_name LIKE %s OR 
            last_name LIKE %s OR 
            email LIKE %s OR 
            company LIKE %s
        )"""
        search_pattern = f"%{search}%"
        params.extend([search_pattern] * 4)
    
    query += " ORDER BY created_at DESC LIMIT %s OFFSET %s"
    params.extend([limit, offset])
    
    try:
        cursor.execute(query, params)
        clients = cursor.fetchall()
        return clients
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch clients: {str(e)}")
    finally:
        cursor.close()
        connection.close()

# READ - Get single client by ID
@app.get("/api/clients/{client_id}", response_model=Client)
async def get_client(client_id: int):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM clients WHERE id = %s", (client_id,))
        client = cursor.fetchone()
        
        if not client:
            raise HTTPException(status_code=404, detail="Client not found")
        
        return client
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch client: {str(e)}")
    finally:
        cursor.close()
        connection.close()

# UPDATE - Update client
@app.put("/api/clients/{client_id}", response_model=Client)
async def update_client(client_id: int, client_update: ClientUpdate):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    
    # Check if client exists
    cursor.execute("SELECT * FROM clients WHERE id = %s", (client_id,))
    existing_client = cursor.fetchone()
    
    if not existing_client:
        cursor.close()
        connection.close()
        raise HTTPException(status_code=404, detail="Client not found")
    
    # Check email uniqueness if email is being updated
    if client_update.email and client_update.email != existing_client['email']:
        cursor.execute("SELECT id FROM clients WHERE email = %s AND id != %s", 
                      (client_update.email, client_id))
        if cursor.fetchone():
            cursor.close()
            connection.close()
            raise HTTPException(status_code=400, detail="Email already exists")
    
    # Build update query
    update_fields = []
    values = []
    
    update_data = client_update.dict(exclude_unset=True)
    
    for field, value in update_data.items():
        update_fields.append(f"{field} = %s")
        values.append(value)
    
    if not update_fields:
        return existing_client
    
    values.append(client_id)
    query = f"UPDATE clients SET {', '.join(update_fields)} WHERE id = %s"
    
    try:
        cursor.execute(query, values)
        connection.commit()
        
        cursor.execute("SELECT * FROM clients WHERE id = %s", (client_id,))
        updated_client = cursor.fetchone()
        
        return updated_client
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Failed to update client: {str(e)}")
    finally:
        cursor.close()
        connection.close()

# DELETE - Delete client
@app.delete("/api/clients/{client_id}", status_code=204)
async def delete_client(client_id: int):
    connection = get_db_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("SELECT id FROM clients WHERE id = %s", (client_id,))
        if not cursor.fetchone():
            raise HTTPException(status_code=404, detail="Client not found")
        
        cursor.execute("DELETE FROM clients WHERE id = %s", (client_id,))
        connection.commit()
        
        return None
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete client: {str(e)}")
    finally:
        cursor.close()
        connection.close()

# Statistics and Analytics
@app.get("/api/clients/stats/summary")
async def get_client_stats():
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    
    try:
        # Overall stats
        cursor.execute("""
            SELECT 
                COUNT(*) as total_clients,
                SUM(CASE WHEN status = 'active' THEN 1 ELSE 0 END) as active_clients,
                SUM(CASE WHEN status = 'prospect' THEN 1 ELSE 0 END) as prospects,
                SUM(CASE WHEN status = 'inactive' THEN 1 ELSE 0 END) as inactive_clients,
                COALESCE(SUM(deal_value), 0) as total_revenue,
                COALESCE(AVG(deal_value), 0) as avg_deal_value
            FROM clients
        """)
        overall_stats = cursor.fetchone()
        
        # Industry breakdown
        cursor.execute("""
            SELECT 
                industry,
                COUNT(*) as count,
                COALESCE(SUM(deal_value), 0) as revenue
            FROM clients
            WHERE industry IS NOT NULL
            GROUP BY industry
            ORDER BY count DESC
            LIMIT 10
        """)
        industry_stats = cursor.fetchall()
        
        # Recent clients
        cursor.execute("""
            SELECT id, first_name, last_name, company, created_at
            FROM clients
            ORDER BY created_at DESC
            LIMIT 5
        """)
        recent_clients = cursor.fetchall()
        
        return {
            "overall": overall_stats,
            "by_industry": industry_stats,
            "recent_clients": recent_clients
        }
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch statistics: {str(e)}")
    finally:
        cursor.close()
        connection.close()

# Get unique industries for dropdown
@app.get("/api/clients/meta/industries")
async def get_industries():
    connection = get_db_connection()
    cursor = connection.cursor()
    
    try:
        cursor.execute("""
            SELECT DISTINCT industry 
            FROM clients 
            WHERE industry IS NOT NULL AND industry != ''
            ORDER BY industry
        """)
        industries = [row[0] for row in cursor.fetchall()]
        return {"industries": industries}
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch industries: {str(e)}")
    finally:
        cursor.close()
        connection.close()

# Bulk operations
@app.post("/api/clients/bulk/update-status")
async def bulk_update_status(client_ids: List[int], new_status: str):
    if new_status not in ['prospect', 'active', 'inactive']:
        raise HTTPException(status_code=400, detail="Invalid status")
    
    connection = get_db_connection()
    cursor = connection.cursor()
    
    try:
        placeholders = ','.join(['%s'] * len(client_ids))
        query = f"UPDATE clients SET status = %s WHERE id IN ({placeholders})"
        cursor.execute(query, [new_status] + client_ids)
        connection.commit()
        
        return {"updated": cursor.rowcount, "status": new_status}
    except Error as e:
        raise HTTPException(status_code=500, detail=f"Bulk update failed: {str(e)}")
    finally:
        cursor.close()
        connection.close()
