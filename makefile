.PHONY: run start-source all

# Variables
UVICORN = uvicorn

GREEN = \033[0;32m
NC = \033[0m

run:
	@echo "$(GREEN)🚀 Lancement du serveur FastAPI...$(NC)"
	$(UVICORN) 

start-source:
	source venv/bin/activate

# Commande par défaut quand on tape juste "make"
all: runmain:app --reload --host 0.0.0.0 --port 8001