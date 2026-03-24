# CI/CD Pipeline with Auto Rollback 🚀

[![CI/CD Pipeline](https://github.com/YOUR_USERNAME/cicd-auto-rollback/actions/workflows/deploy.yml/badge.svg)](https://github.com/YOUR_USERNAME/cicd-auto-rollback/actions/workflows/deploy.yml)

## 🔧 Tech Stack
- **FastAPI** — Python web framework
- **Docker** — Containerization
- **GitHub Actions** — CI/CD pipeline
- **AWS EC2** — Cloud deployment

## 🏗️ Architecture
Code Push → GitHub Actions → Docker Build → DockerHub → Deploy to EC2 → Health Check → Auto Rollback if Failed

## ✅ Features
- Automated testing on every push
- Docker image build & push to DockerHub
- Zero-downtime deployment to AWS EC2
- Automatic rollback if health checks fail
- `/health`, `/health/live`, `/health/ready` endpoints

## 🚀 How Rollback Works
1. New Docker container is deployed
2. Health check hits `/health` every 15 seconds (10 retries = 2.5 min window)
3. If any check fails → old container is restored automatically
4. GitHub Actions marks the run as ❌ Failed with details

