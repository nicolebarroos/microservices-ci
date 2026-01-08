# Microservices – CI Artifact Repository

## Overview

This repository contains a set of simple, stateless microservices designed **exclusively** to serve as build artifacts for demonstrating a complete CI/CD and GitOps workflow.

The primary goal of this repository is **not business logic complexity**, but rather to provide:
- deterministic Docker images
- reproducible builds
- a clean contract between CI and CD
- a realistic foundation for GitOps-based deployments using Argo CD

This repository represents the **“code → build → image → registry”** side of the architecture.

---

## Purpose of This Repository

This repository is intentionally scoped to:

- Implement microservices with a production-grade structure
- Generate versioned Docker images via CI
- Push immutable images to a container registry (AWS ECR)
- Act as the **source of build artifacts**, not deployments

⚠️ **Important:**  
This repository does **not**:
- Deploy applications to Kubernetes
- Contain Helm charts
- Interact directly with Argo CD
- Manage environments (dev, staging, prod)

All deployment and environment concerns are handled by a **separate GitOps repository**.

---

## Services

The repository currently contains the following services:

- **auth-service**  
  A simple authentication service exposing health and mock login endpoints.

- **product-service**  
  A simple product catalog service exposing health and mock product endpoints.

Each service:
- Is fully stateless
- Uses FastAPI
- Is containerized with Docker
- Is built using Poetry (PEP 621 compliant)
- Is ready to be consumed by CI pipelines

---

## Repository Structure

```text
microservices/
  services/
    auth-service/
    product-service/
  README.md
