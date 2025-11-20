# SonarQube Insights API

A FastAPI-based microservice that provides a simplified wrapper around real SonarQube REST API endpoints.  
It is designed for integration with Watsonx Orchestrate agents (Effort Insights Agent, Delivery Insights Agent, Project Facilitator Agent) and exposes clean APIs to fetch SonarQube metrics, issues, quality gate status, and component structures for the **customer-onboarding-portal** project.

---

## 🚀 Features

The service retrieves **live SonarQube data** using your provided API token and forwards the results in a simplified, agent-friendly format.

### Supported API Endpoints

| Endpoint | Description |
|---------|-------------|
| `/api/measures/component` | Retrieves metric values (bugs, vulnerabilities, coverage, etc.) for a component. |
| `/api/measures/component_tree` | Retrieves hierarchical measures for modules and files. |
| `/api/issues/search` | Returns issues such as bugs, vulnerabilities, and code smells. |
| `/api/metrics/search` | Lists all available SonarQube metric definitions. |
| `/api/qualitygates/project_status` | Returns quality gate status for the project. |
| `/api/components/tree` | Returns component/module/file structure of the project. |
| `/` | Health check endpoint. |

---

## 📁 Project Structure

```
.
├── main.py                # FastAPI app with SonarQube proxy endpoints
├── requirements.txt       # Python packages
├── Dockerfile             # Container build file
└── README.md              # Project documentation
```

---

## 🔧 Environment Variables

The service requires **three environment variables**:

| Variable | Description |
|----------|-------------|
| `SONAR_URL` | Base URL of the SonarQube instance. Example: `https://sonarqube-prod.apps.wdc-sonarqube-prod.core.cirrus.ibm.com` |
| `SONAR_TOKEN` | Personal access token with read access. |
| `SONAR_PROJECT_KEY` | The project key in SonarQube. Example: `customer-onboarding-portal` |

Example `.env`:

```
SONAR_URL=https://sonarqube-prod.apps.wdc-sonarqube-prod.core.cirrus.ibm.com
SONAR_TOKEN=squ_xxxxxxxx
SONAR_PROJECT_KEY=customer-onboarding-portal
```

---

## ▶️ Running Locally (Without Docker)

Install dependencies:

```
pip install -r requirements.txt
```

Export environment variables:

```
export SONAR_URL=https://sonarqube-prod.apps.wdc-sonarqube-prod.core.cirrus.ibm.com
export SONAR_TOKEN=squ_xxxxxxxx
export SONAR_PROJECT_KEY=xxxxxx-xxxxxxx
```

Start the server:

```
uvicorn main:app --reload --host 0.0.0.0 --port 8080
```

---

## 🐳 Running with Docker

### 1. Build the Docker image

```
docker build -t sonar-insights-api .
```

### 2. Run the container

```
docker run -d \
  -p 8080:8080 \
  -e SONAR_URL="https://sonarqube-prod.apps.wdc-sonarqube-prod.core.cirrus.ibm.com" \
  -e SONAR_TOKEN="squ_xxxxxxxx" \
  -e SONAR_PROJECT_KEY="xxxxxx-xxxxxxx" \
  --name sonar-insights \
  sonar-insights-api
```

---

## 🧪 Example API Calls

### Get metrics definition
```
curl http://localhost:8080/api/metrics/search
```

### Get project measures
```
curl "http://localhost:8080/api/measures/component?component=customer-onboarding-portal&metricKeys=bugs,code_smells"
```

### Get quality gate status
```
curl "http://localhost:8080/api/qualitygates/project_status?projectKey=xxxxxx-xxxxxxx"
```

### Search issues
```
curl "http://localhost:8080/api/issues/search?componentKeys=customer-onboarding-portal"
```

---

## 📜 Logs

```
docker logs -f sonar-insights
```

---

## ❗ Troubleshooting

### **401 Unauthorized**
- Token expired → regenerate from SonarQube → My Account → Security.
- Token not passed correctly to Docker.

### **SSL Certificate Errors**
For internal IBM SonarQube servers:

```
export REQUESTS_CA_BUNDLE=/etc/ssl/certs/ca-certificates.crt
```

Or run insecure mode by editing code to disable SSL validation.

### **Empty curl response**
- VPN required.
- Corporate network blocking traffic.
- DNS/Proxy issues.

Use:

```
curl -v SONAR_URL
```

to diagnose connectivity.

---

## 📘 License

Internal project. Not for external distribution.
