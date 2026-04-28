# Deployment Instructions

## Dockerizing the System

### Backend (FastAPI)
`backend/Dockerfile`
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", 8080]
```

### Frontend (React)
`frontend/Dockerfile`
```dockerfile
FROM node:18-slim AS build
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

## Google Cloud Deployment

1. **Build Container Images**:
   ```bash
   gcloud builds submit --tag gcr.io/[PROJECT_ID]/supply-chain-backend ./backend
   gcloud builds submit --tag gcr.io/[PROJECT_ID]/supply-chain-frontend ./frontend
   ```

2. **Deploy to Cloud Run**:
   ```bash
   gcloud run deploy supply-chain-backend --image gcr.io/[PROJECT_ID]/supply-chain-backend --platform managed
   gcloud run deploy supply-chain-frontend --image gcr.io/[PROJECT_ID]/supply-chain-frontend --platform managed
   ```

3. **Vertex AI Integration**:
   Ensure the service account has `aiplatform.user` role. The `ml_service.py` connects via:
   ```python
   from google.cloud import aiplatform
   aiplatform.init(project='[PROJECT_ID]', location='us-central1')
   endpoint = aiplatform.Endpoint(endpoint_name='[ENDPOINT_ID]')
   ```
