#!/usr/bin/env python3
"""
Test script to verify SQL Server connection and basic functionality.
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config.database import test_connection, get_agent_jobs

def main():
    """Test database connection and basic functionality."""
    print("Testing SQL Server Agent Management System...")
    print("=" * 50)
    
    # Test database connection
    print("1. Testing database connection...")
    if test_connection():
        print("✓ Database connection successful!")
    else:
        print("✗ Database connection failed!")
        print("Please check your .env configuration and SQL Server connection.")
        return False
    
    # Test getting agent jobs
    print("\n2. Testing agent jobs retrieval...")
    try:
        jobs = get_agent_jobs()
        print(f"✓ Successfully retrieved {len(jobs)} agent jobs")
        
        if jobs:
            print("\nSample jobs:")
            for i, job in enumerate(jobs[:3]):  # Show first 3 jobs
                print(f"  {i+1}. {job['name']} (ID: {job['job_id']}, Enabled: {job['enabled']})")
        else:
            print("  No jobs found in the system.")
            
    except Exception as e:
        print(f"✗ Failed to retrieve agent jobs: {e}")
        return False
    
    print("\n" + "=" * 50)
    print("✓ All tests passed! The system is ready to use.")
    print("\nNext steps:")
    print("1. Start the API server: python start_api.py")
    print("2. Test the CLI: python cli/agent_cli.py health")
    print("3. View API docs: http://localhost:8000/docs")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
