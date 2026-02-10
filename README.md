# 🏢 Client Manager Pro - Complete VS Code Setup Guide

A professional **Client Management System (CRM)** built with FastAPI, MySQL, and modern frontend technologies.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)


---

## ✨ Features

- ✅ **Complete CRUD Operations** - Create, Read, Update, Delete clients
- 👥 **Client Management** - Full contact information, company details
- 📊 **Real-time Dashboard** - Statistics and analytics
- 🔍 **Advanced Search** - Search by name, email, company
- 🏷️ **Status Tracking** - Prospect, Active, Inactive
- 💰 **Deal Value Tracking** - Revenue and deal management
- 🏭 **Industry Categorization** - Organize by industry
- 📱 **Responsive Design** - Works on all devices
- 🎨 **Beautiful UI** - Modern, professional interface
- ⚡ **Fast API** - High-performance backend

---

## Step 1: Install Prerequisites

### 1.1 Install Visual Studio Code

1. **Download VS Code**
   - Go to [code.visualstudio.com](https://code.visualstudio.com/)
   - Click "Download" for your operating system
   - Install and open VS Code

### 1.2 Install Python 3.8+

**Windows:**
1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Download Python 3.11 or later
3. ✅ **IMPORTANT:** Check "Add Python to PATH" during installation
4. Complete installation

**Mac:**
```bash
brew install python3
```

**Linux:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
```

**Verify Installation:**
```bash
python --version
# or
python3 --version
```

### 1.3 Install MySQL 8.0+

**Windows:**
1. Download [MySQL Installer](https://dev.mysql.com/downloads/installer/)
2. Run installer
3. Choose "Developer Default"
4. Set root password (remember this!)
5. Complete installation

**Mac:**
```bash
brew install mysql
brew services start mysql
```

**Linux:**
```bash
sudo apt-get install mysql-server
sudo systemctl start mysql
```

**Verify Installation:**
```bash
mysql --version
```

---

## Step 2: Setup Visual Studio Code

### 2.1 Install Python Extension

1. Open VS Code
2. Click **Extensions** icon (or press `Ctrl+Shift+X`)
3. Search for **"Python"**
4. Install **"Python"** by Microsoft
5. Wait for installation to complete

### 2.2 Install Recommended Extensions (Optional)

1. **MySQL** (by Jun Han) - For database management
2. **Live Server** (by Ritwick Dey) - For frontend testing
3. **Prettier** - Code formatting
4. **GitLens** - Git integration

---

## Step 3: Create Project in VS Code

### 3.1 Create Project Folder

**Option A: Using VS Code**
1. Open VS Code
2. Click **File** → **Open Folder**
3. Navigate to where you want the project
4. Click **New Folder** button
5. Name it: `client-manager`
6. Click **Select Folder**

**Option B: Using Terminal**
```bash
mkdir client-manager
cd client-manager
code .
```

### 3.2 Add Project Files

1. **Download all project files** (or copy from provided files)
2. **Add them to your project folder:**
   - `main.py` - Backend API
   - `index.html` - Frontend UI
   - `requirements.txt` - Python dependencies
   - `database_setup.sql` - Database schema
   - `.env.example` - Configuration template
   - `README.md` - Documentation

**Your VS Code Explorer should show:**
```
CLIENT-MANAGER-PRO/
├── main.py
├── index.html
├── requirements.txt
├── database_setup.sql
├── .env.example
└── README.md
```

---

## Step 4: Setup MySQL Database

### 4.1 Start MySQL Service

**Windows:**
- MySQL should auto-start
- If not, open Services app → Start MySQL80

**Mac:**
```bash
brew services start mysql
```

**Linux:**
```bash
sudo systemctl start mysql
```

### 4.2 Open Terminal in VS Code

1. Press `` Ctrl+` `` (backtick)
   - Or: **View** → **Terminal**

### 4.3 Login to MySQL

In the VS Code terminal:

```bash
mysql -u root -p
```

Enter your MySQL root password when prompted.

### 4.4 Run Database Setup Script

**Method 1: From MySQL prompt**
```sql
CREATE DATABASE clientmanager;
USE clientmanager;

-- Copy/paste the CREATE TABLE statement from database_setup.sql
-- OR source the file:
source /path/to/database_setup.sql;
```

**Method 2: Manual execution**

1. Open `database_setup.sql` in VS Code
2. Copy all SQL commands
3. Paste into MySQL terminal
4. Press Enter

**Verify Database:**
```sql
SHOW DATABASES;
USE clientmanager;
SHOW TABLES;
SELECT COUNT(*) FROM clients;
```

You should see 10 sample clients.

### 4.5 Exit MySQL

```sql
EXIT;
```

---

## Step 5: Configure Environment Variables

### 5.1 Create .env File

1. **In VS Code Explorer**, right-click in empty space
2. Select **New File**
3. Name it: `.env`

### 5.2 Configure .env

1. Open `.env.example`
2. Copy all contents
3. Paste into `.env`
4. **Update with your MySQL password:**

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_actual_mysql_password_here
DB_NAME=clientmanager

APP_HOST=0.0.0.0
APP_PORT=8000
```

5. **Save** (`Ctrl+S`)

⚠️ **IMPORTANT:** Replace `your_actual_mysql_password_here` with your MySQL root password!

---

## Step 6: Setup Python Virtual Environment

### 6.1 Open Terminal in VS Code

Press `` Ctrl+` ``

### 6.2 Create Virtual Environment

**All Operating Systems:**
```bash
python -m venv venv
```

Or if `python` doesn't work:
```bash
python3 -m venv venv
```

### 6.3 Activate Virtual Environment

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

If you get an error about execution policies:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

**Success:** You should see `(venv)` before your terminal prompt:
```
(venv) C:\Users\YourName\client-manager-pro>
```

---

## Step 7: Install Dependencies

### 7.1 Install Python Packages

With virtual environment activated:

```bash
pip install -r requirements.txt
```

This installs:
- FastAPI - Web framework
- Uvicorn - ASGI server
- MySQL Connector - Database driver
- Pydantic - Data validation

### 7.2 Verify Installation

```bash
pip list
```

You should see all packages listed.

---

## Step 8: Run the Application

### 8.1 Start Backend Server

**In Terminal 1** (with venv activated):

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**You should see:**
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**✅ Backend is now running!**

### 8.2 Test Backend API

1. **Hold Ctrl** and click on `http://0.0.0.0:8000` in terminal
2. Or open browser: `http://localhost:8000/docs`
3. You should see FastAPI Swagger documentation

### 8.3 Open Frontend

**Option 1: Direct Open (Simple)**
1. In VS Code Explorer, right-click `index.html`
2. Select **Reveal in File Explorer** (Windows) / **Reveal in Finder** (Mac)
3. Double-click `index.html`
4. Opens in default browser

**Option 2: Live Server Extension (Recommended)**

1. Install "Live Server" extension
2. Right-click `index.html` in VS Code
3. Select **Open with Live Server**
4. Browser opens automatically at `http://127.0.0.1:5500`

**Option 3: Python HTTP Server**

1. **Open NEW terminal** in VS Code (`Ctrl+Shift+``)
2. Navigate to project folder
3. Run:
```bash
python -m http.server 3000
```
4. Open: `http://localhost:3000`

---

## Step 9: Test the Application

### 9.1 Access the Application

Open browser to:
- **Frontend:** `http://localhost:3000` (or direct file)
- **API Docs:** `http://localhost:8000/docs`

### 9.2 Test CRUD Operations

**CREATE - Add New Client:**
1. Fill in the form:
   - First Name: John
   - Last Name: Smith
   - Email: john.smith@example.com
   - Company: Test Company
   - Status: Prospect
2. Click **Add Client**
3. ✅ Should see success message
4. New client appears in list

**READ - View Clients:**
1. See all clients in the directory
2. Try search: Type company name
3. Use filters: Click "Active", "Prospect", etc.

**UPDATE - Edit Client:**
1. Click **Edit** button on any client
2. Modify information
3. Click **Update Client**
4. ✅ Changes reflected immediately

**DELETE - Remove Client:**
1. Click **Delete** button
2. Confirm deletion
3. ✅ Client removed

### 9.3 Verify Dashboard

- Check statistics at top
- Total clients should update
- Revenue should calculate

---

## 🎯 Daily Workflow

### Starting the Application

1. **Open VS Code**
2. **Open Project Folder:** `client-manager-pro`
3. **Open Terminal** (`` Ctrl+` ``)
4. **Activate Virtual Environment:**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # Mac/Linux
   source venv/bin/activate
   ```
5. **Start Backend:**
   ```bash
   uvicorn main:app --reload
   ```
6. **Open Frontend:** Open `index.html` in browser

### Stopping the Application

1. **Stop Backend:** Press `Ctrl+C` in terminal
2. **Close Browser**
3. **Deactivate venv:** Type `deactivate`

---

## 📊 API Endpoints Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/clients` | Get all clients |
| GET | `/api/clients/{id}` | Get specific client |
| POST | `/api/clients` | Create new client |
| PUT | `/api/clients/{id}` | Update client |
| DELETE | `/api/clients/{id}` | Delete client |
| GET | `/api/clients/stats/summary` | Get statistics |

### Query Parameters

- `?status=active` - Filter by status
- `?industry=Technology` - Filter by industry
- `?search=john` - Search clients

---

## 🐛 Troubleshooting

### Issue 1: "Python not found"

**Solution:**
1. Press `Ctrl+Shift+P`
2. Type: "Python: Select Interpreter"
3. Choose your Python installation

### Issue 2: "MySQL connection failed"

**Solutions:**
- Verify MySQL is running: `sudo systemctl status mysql`
- Check `.env` password is correct
- Test connection: `mysql -u root -p`

### Issue 3: "Cannot activate venv (PowerShell)"

**Solution:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue 4: "Module not found"

**Solution:**
```bash
# Ensure venv is activated (you should see (venv))
pip install -r requirements.txt --upgrade
```

### Issue 5: "Port 8000 already in use"

**Solutions:**

**Option A:** Use different port
```bash
uvicorn main:app --reload --port 8001
```

**Option B:** Kill process
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux
lsof -ti:8000 | xargs kill
```

### Issue 6: "CORS Error in Browser"

**Solution:**
- Make sure backend is running
- Check API URL in `index.html` (line ~500)
- Should be: `const API_URL = 'http://localhost:8000/api';`

### Issue 7: "Email already exists"

**This is expected!** Each email must be unique.
- Use different email
- Or delete existing client first

---

## 🎨 Customization

### Change Colors

Edit CSS variables in `index.html` (lines 10-20):
```css
:root {
    --primary: #2563eb;  /* Change to your brand color */
    --secondary: #10b981;
    --danger: #ef4444;
}
```

### Add More Industries

Edit `main.py` or update dropdown in `index.html`:
```html
<option value="Your Industry">Your Industry</option>
```

### Modify Database

Edit `database_setup.sql` and re-run:
```sql
DROP TABLE clients;
-- Then run CREATE TABLE again
```

---

## 📁 Project Structure

```
client-manager-pro/
│
├── venv/                   # Virtual environment (auto-created)
├── main.py                # FastAPI backend
├── index.html             # Frontend UI
├── requirements.txt       # Python dependencies
├── database_setup.sql     # Database schema
├── .env                   # Configuration (create from .env.example)
├── .env.example          # Configuration template
└── README.md             # This file
```

---

## 🚀 Advanced Features

### Using MySQL Extension in VS Code

1. Install "MySQL" extension
2. Click MySQL icon in sidebar
3. Add connection:
   - Host: `localhost`
   - User: `root`
   - Password: your password
   - Port: `3306`
4. Browse tables visually!

### Debugging in VS Code

1. Click **Run and Debug** icon
2. Create `launch.json`:
```json
{
    "name": "FastAPI",
    "type": "python",
    "request": "launch",
    "module": "uvicorn",
    "args": ["main:app", "--reload"]
}
```
3. Press F5 to debug

---

## 📚 Learning Resources

- **FastAPI:** [fastapi.tiangolo.com](https://fastapi.tiangolo.com/)
- **MySQL:** [dev.mysql.com/doc](https://dev.mysql.com/doc/)
- **Python:** [python.org/doc](https://www.python.org/doc/)
- **VS Code:** [code.visualstudio.com/docs](https://code.visualstudio.com/docs)

---

## 🤝 Support

Having issues? Check:
1. This README troubleshooting section
2. API documentation: `http://localhost:8000/docs`
3. VS Code Python extension documentation

---

## ✅ Checklist

- [ ] Visual Studio Code installed
- [ ] Python 3.8+ installed
- [ ] MySQL installed and running
- [ ] Python extension installed in VS Code
- [ ] Project folder created
- [ ] All files added to project
- [ ] Database created and populated
- [ ] `.env` file configured
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Backend server running
- [ ] Frontend opened in browser
- [ ] Application tested (CRUD operations work)



**Built with ❤️ using FastAPI, MySQL, and modern web technologies**
