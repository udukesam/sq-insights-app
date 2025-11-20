from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import os
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


app = FastAPI(title="Real SonarQube API Proxy")

# ----------------------------------------
# Environment Variables
# ----------------------------------------
SONAR_URL = os.getenv("SONARQUBE_URL")   # e.g., https://sonarqube.company.com
SONAR_TOKEN = os.getenv("SONARQUBE_TOKEN")
DEFAULT_PROJECT_KEY = os.getenv("SONARQUBE_PROJECT_KEY")  # NEW

if not SONAR_URL or not SONAR_TOKEN:
    raise RuntimeError("SONARQUBE_URL and SONARQUBE_TOKEN must be set")

# Default project key is optional but recommended
if not DEFAULT_PROJECT_KEY:
    print("⚠ WARNING: SONARQUBE_PROJECT_KEY is not set. Some endpoints require it.")

AUTH = (SONAR_TOKEN, "")


# ----------------------------------------
# Helper to call real SonarQube REST API
# ----------------------------------------
def call_sonar_api(endpoint: str, params: dict = None):
    url = f"{SONAR_URL}{endpoint}"

    try:
        # Disable SSL verification for internal corporate SonarQube
        response = requests.get(
            url,
            params=params,
            auth=AUTH,
            verify=False  # <--- IMPORTANT
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error contacting SonarQube: {str(e)}")

    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail=f"SonarQube API error: {response.text}"
        )

    try:
        return response.json()
    except Exception:
        raise HTTPException(status_code=500, detail="Invalid JSON response from SonarQube")



# ----------------------------------------
# Real SonarQube REST Endpoints
# ----------------------------------------

@app.get('/api/measures/component')
async def measures_component(component: str = None, metricKeys: str = None):
    params = {
        "component": component or DEFAULT_PROJECT_KEY,
        "metricKeys": metricKeys
    }
    data = call_sonar_api("/api/measures/component", params)
    return JSONResponse(content=data)


@app.get('/api/issues/search')
async def issues_search(componentKeys: str = None, types: str = None, severities: str = None):
    params = {
        "componentKeys": componentKeys or DEFAULT_PROJECT_KEY,
        "types": types,
        "severities": severities
    }
    data = call_sonar_api("/api/issues/search", params)
    return JSONResponse(content=data)


@app.get('/api/metrics/search')
async def metrics_search():
    data = call_sonar_api("/api/metrics/search")
    return JSONResponse(content=data)


@app.get('/api/qualitygates/project_status')
async def qualitygate(projectKey: str = None):
    params = {
        "projectKey": projectKey or DEFAULT_PROJECT_KEY
    }
    data = call_sonar_api("/api/qualitygates/project_status", params)
    return JSONResponse(content=data)


@app.get('/api/components/tree')
async def components_tree(component: str = None, metricKeys: str = None):
    params = {
        "component": component or DEFAULT_PROJECT_KEY,
        "metricKeys": metricKeys
    }
    data = call_sonar_api("/api/components/tree", params)
    return JSONResponse(content=data)


@app.get('/api/measures/component_tree')
async def measures_component_tree(component: str = None, metricKeys: str = None):
    params = {
        "component": component or DEFAULT_PROJECT_KEY,
        "metricKeys": metricKeys
    }
    data = call_sonar_api("/api/measures/component_tree", params)
    return JSONResponse(content=data)


@app.get('/')
async def root():
    return {"message": "Real SonarQube API Proxy is running"}
