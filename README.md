# GCP Serverless Data Pipeline Template

This repository provides a structured for implementing a fully serverless ETL (Extract, Transform, Load) data pipeline on the Google Cloud Platform (GCP).

The project follows the **Medallion Architecture** pattern (Bronze, Silver, and Gold layers) and is designed to be containerized with Docker, deployed on Cloud Run, and automatically orchestrated through scheduled triggers using Cloud Scheduler.

---

# 📐 Project Architecture

```text
[ Cloud Scheduler ]
          │
          ▼
( HTTP Request + Token )
          │
          ▼
[ Cloud Run (Flask API) ]
          │
 ┌────────┴────────────┐
 ▼                     ▼
[   Medallion Pipeline   ]
(Bronze ➜ Silver ➜ Gold)
```

#### Orchestration
Cloud Scheduler triggers a secure HTTP request (`GET` or `POST`) to the Cloud Run endpoint at predefined intervals.

#### Serverless Processing
Cloud Run receives the request, validates the security token, and sequentially executes the ETL pipeline.

#### Layer Persistence
During the processing of the Bronze, Silver, and Gold layers, the application can be modified to connect with Cloud SQL or any other data base to storage the data.

---

# 📂 Repository Structure

```text
src/
│
├── app.py
│   └── Flask application entry point exposing the /run_etl endpoint.
│
├── api/
│   └── auth.py
│       └── Authentication layer that validates the security token via query string.
│
├── pipelines/
│   └── Contains the orchestration scripts responsible for the Bronze, Silver, and Gold flows.
│
├── processing/
│   └── Contains business rules, cleaning logic, and transformation functions for each layer.
│
└── utils/
    └── setup_enviroment.py
        └── Initializes logging configuration and local environment variables.
```

---

# ☁️ GCP Deployment Instructions (Using Interface)

## 1. Deploying to Cloud Run

#### Clone and Customize the Repository

Before deploying, create a private personal repository based on this template:

- Clone or fork this repository into your personal GitHub account.
- Update the `requirements.txt` file according to the libraries required by your specific pipeline.
- Adjust the `Dockerfile` if your project requires additional dependencies, OS packages, custom ports, or runtime configurations.
- Implement all necessary business rules, transformations, integrations, and environment settings required for your ETL pipeline use case.

---

#### Deploy Using the Cloud Run Interface

Inside the Google Cloud Console:

1. Navigate to **Cloud Run**.
2. Click **Create Service**.
3. Select the option:
   - **Continuously deploy from a repository (GitHub)**.
4. Connect your GitHub account and select the private repository containing your pipeline project based on the structure of this repository.
5. Configure the branch and deployment settings.

---

#### Recommended Cloud Run Instance Configuration

For ETL and scheduled workloads, the following configuration is recommended:

- **Maximum number of instances:** `1`
- **Maximum requests per container instance:** `1`

This configuration helps prevent concurrent executions of the same pipeline and reduces risks of duplicated processing.

You may also configure:

- CPU and memory according to the workload size.
- Request timeout based on expected ETL execution duration.
- Minimum instances as `0` to optimize costs in serverless environments.

---

#### Configure Environment Variables and Secrets

Inside the Cloud Run configuration panel:

1. Open the **Variables & Secrets** section.
2. Add all variables defined in your local `.env` file (inside the 'src/config' folder).
3. For sensitive credentials, use **Secret Manager** whenever possible.

Example variables:

```env
API_TOKEN=YOUR_SECRET_TOKEN
```

After configuration, finalize and deploy the Cloud Run service.

---

## 2. Scheduling with Cloud Scheduler

After the Cloud Run deployment is completed:

1. Copy the generated Cloud Run service URL.
2. Configure the URL with the endpoint and the auth token.
2. Navigate to **Cloud Scheduler**.
3. Create a new scheduled job.
4. Configure:
   - The desired execution frequency (Cron format).
   - HTTP method (`POST` recommended).
   - The Cloud Run trigger URL.
   - Authentication token or query string parameter if applicable.

#### Example Trigger URL

```text
https://your-cloud-run-service.run.app/run_etl?token=YOUR_SECRET_TOKEN
```

#### Example Schedule

```text
0 0 * * *
```

The example above executes the pipeline every day at midnight.

After saving the job, Cloud Scheduler will automatically trigger the ETL pipeline according to the configured schedule.

---

# 💻 Local Development and Testing

## 1. Environment Variables

Add a `.env` file on the folder src/config.

#### Example

```env
API_TOKEN=my_local_token
```

---

## 2. Running Locally with Docker

It's important to test the local development with Docker, if dont work there, the Cloud Run will not work too.
Check the requirements.txt to see if all librarys used are there.

#### Build the Local Image

```bash
docker build -t etl_docker .
```

#### Run the Container

```bash
docker run -p 5000:5000 etl_docker
```

#### Trigger the Pipeline Locally

```bash
curl http://127.0.0.1:5000/run_etl?token=my_local_token
```

---

# 📦 Technologies Used

- Python 3.12
- Flask (API exposure and integrations)
- Docker
- Google Cloud Run
- Google Cloud Scheduler

---

# ✅ Key Features

- Fully serverless architecture on GCP
- Medallion architecture implementation
- Docker-based deployment
- Automated orchestration with Cloud Scheduler
- Secure execution using token validation
- Cloud SQL integration support
- Easy local development and testing workflow