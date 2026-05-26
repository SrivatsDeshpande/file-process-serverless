PACKAGE_NAME=file-processing
TF_DIR=terraform/environments/dev
BACKEND_DIR=backend
FRONTEND_DIR=frontend

.PHONY: install backend dev frontend lint test terraform fmt terraform validate deploy

install:
	python3 -m pip install --upgrade pip
	python3 -m pip install -r $(BACKEND_DIR)/requirements.txt
	cd $(FRONTEND_DIR) && npm install

backend:
	cd $(BACKEND_DIR) && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

frontend:
	cd $(FRONTEND_DIR) && npm run dev -- --host 0.0.0.0

dev: install
	@echo "Run 'make backend' and 'make frontend' in separate terminals."

lint:
	cd $(FRONTEND_DIR) && npm run lint

test:
	@echo "No backend unit tests included yet."

terraform-fmt:
	cd $(TF_DIR) && terraform fmt -recursive

terraform-validate:
	cd $(TF_DIR) && terraform init -backend=false && terraform validate

deploy:
	cd $(TF_DIR) && terraform init && terraform apply -auto-approve
