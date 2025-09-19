# SQL Server Agent Management System

A comprehensive API-first system for managing SQL Server Agent jobs programmatically with both REST API and CLI interfaces.

## Features

- **REST API**: Full CRUD operations for SQL Agent jobs
- **CLI Interface**: Command-line tool for job management
- **Job Management**: Create, read, update, delete jobs
- **Job Control**: Start, stop, enable, disable jobs
- **Monitoring**: View job history and status
- **Scheduling**: Manage job schedules
- **Steps**: Configure job steps with different types (TSQL, CmdExec, PowerShell)

## Project Structure

```
SQLDB Agent using gemini/
├── api/                    # FastAPI application
│   ├── main.py            # Main API application
│   ├── models.py          # Pydantic models
│   └── database_service.py # Database operations
├── cli/                   # CLI application
│   └── agent_cli.py       # Command-line interface
├── config/                # Configuration
│   └── database.py        # Database configuration
├── tests/                 # Test files
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
└── README.md             # This file
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd "SQLDB Agent using gemini"
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your SQL Server connection details
   ```

4. **Install SQL Server ODBC Driver** (if not already installed):
   - Windows: Download from Microsoft
   - Linux: Follow Microsoft's installation guide
   - macOS: Use Homebrew: `brew install microsoft/mssql-release/mssql-tools`

## Configuration

Edit the `.env` file with your SQL Server connection details:

```env
# SQL Server Configuration
SQL_SERVER_HOST=localhost
SQL_SERVER_PORT=1433
SQL_SERVER_DATABASE=msdb
SQL_SERVER_USERNAME=your_username
SQL_SERVER_PASSWORD=your_password
SQL_SERVER_DRIVER=ODBC Driver 17 for SQL Server

# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_DEBUG=True

# Logging
LOG_LEVEL=INFO
```

## Usage

### Starting the API Server

```bash
# From the project root directory
python -m api.main
```

The API will be available at `http://localhost:8000`

### Using the CLI

```bash
# Make the CLI executable
chmod +x cli/agent_cli.py

# Check API health
python cli/agent_cli.py health

# List all jobs
python cli/agent_cli.py job list

# Get job details
python cli/agent_cli.py job details <job_id>

# Create a new job
python cli/agent_cli.py job create --name "MyJob" --desc "Test Job" --step-name "Step1" --command "SELECT GETDATE()" --type TSQL --db "master"

# Start a job
python cli/agent_cli.py job start <job_id>

# Enable/disable a job
python cli/agent_cli.py job enable <job_id>
python cli/agent_cli.py job disable <job_id>

# Get job history
python cli/agent_cli.py job history <job_id>

# Get job status
python cli/agent_cli.py job status <job_id>
```

### API Endpoints

#### Health Check
- `GET /health` - Check API and database health

#### Job Management
- `GET /jobs` - List all jobs
- `GET /jobs/{job_id}` - Get job details
- `POST /jobs` - Create new job
- `PUT /jobs/{job_id}` - Update job
- `DELETE /jobs/{job_id}` - Delete job

#### Job Control
- `POST /jobs/{job_id}/start` - Start job
- `POST /jobs/{job_id}/stop` - Stop job
- `POST /jobs/{job_id}/enable` - Enable job
- `POST /jobs/{job_id}/disable` - Disable job

#### Job Monitoring
- `GET /jobs/{job_id}/history` - Get execution history
- `GET /jobs/{job_id}/status` - Get current status

## API Documentation

Once the API server is running, visit `http://localhost:8000/docs` for interactive API documentation.

## Requirements

- Python 3.8+
- SQL Server with SQL Server Agent enabled
- Appropriate permissions to manage SQL Agent jobs
- ODBC Driver for SQL Server

## Permissions Required

The SQL Server user needs the following permissions:
- `sysadmin` role or equivalent
- Access to `msdb` database
- Ability to execute SQL Agent stored procedures

## Error Handling

The system includes comprehensive error handling:
- Database connection errors
- SQL Agent operation failures
- Invalid job IDs
- Permission errors
- Network connectivity issues

## Logging

Logs are written to the console with configurable levels. Set `LOG_LEVEL` in your `.env` file to control verbosity.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
