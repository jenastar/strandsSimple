"""Custom Splunk tools for strands agents."""

from strands import tool
import requests
import json
from typing import Dict, Any, Optional

# Splunk configuration - update these for your environment
SPLUNK_HOST = "localhost"
SPLUNK_PORT = 8000
SPLUNK_TOKEN = "your-hec-token"  # Update with actual token

@tool
def search_splunk(query: str, earliest: str = "-24h", latest: str = "now") -> Dict[str, Any]:
    """Execute a Splunk search query.
    
    Args:
        query: The SPL (Splunk Processing Language) query to execute
        earliest: Start time for the search (e.g., "-24h", "-7d", "2024-01-01T00:00:00")
        latest: End time for the search (e.g., "now", "2024-01-02T00:00:00")
    
    Returns:
        Dictionary containing search results or error information
    """
    # This would connect to your Splunk instance
    # For now, returning a placeholder
    return {
        "status": "pending",
        "query": query,
        "message": "Splunk integration requires configuration",
        "earliest": earliest,
        "latest": latest
    }

@tool
def send_to_splunk_hec(event_data: Dict[str, Any], index: str = "main", source: str = "strands_agent") -> Dict[str, Any]:
    """Send events to Splunk via HTTP Event Collector (HEC).
    
    Args:
        event_data: The event data to send to Splunk
        index: The Splunk index to send data to
        source: The source identifier for the events
    
    Returns:
        Dictionary with success status and response details
    """
    url = f"http://{SPLUNK_HOST}:{SPLUNK_PORT}/services/collector/event"
    
    headers = {
        "Authorization": f"Splunk {SPLUNK_TOKEN}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "event": event_data,
        "index": index,
        "source": source,
        "sourcetype": "json"
    }
    
    try:
        # For testing without actual Splunk connection
        return {
            "status": "simulated",
            "message": "HEC event would be sent to Splunk",
            "payload": payload
        }
        
        # Actual implementation would use:
        # response = requests.post(url, headers=headers, json=payload, verify=False)
        # return {"status": "success", "response": response.json()}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

@tool
def query_splunk_fields(index: str = "main", field_name: Optional[str] = None) -> Dict[str, Any]:
    """Query available fields in a Splunk index.
    
    Args:
        index: The Splunk index to query
        field_name: Optional specific field to get information about
    
    Returns:
        Dictionary containing field information
    """
    if field_name:
        query = f"index={index} | fieldsummary | search field={field_name}"
    else:
        query = f"index={index} | fieldsummary"
    
    return {
        "query": query,
        "index": index,
        "field": field_name,
        "message": "Field summary query prepared"
    }

@tool  
def create_splunk_alert(name: str, search: str, cron_schedule: str = "*/5 * * * *") -> Dict[str, Any]:
    """Create a Splunk alert rule.
    
    Args:
        name: Name of the alert
        search: SPL search query for the alert
        cron_schedule: Cron expression for alert schedule
    
    Returns:
        Dictionary with alert creation status
    """
    return {
        "name": name,
        "search": search,
        "schedule": cron_schedule,
        "status": "prepared",
        "message": "Alert configuration ready for deployment"
    }