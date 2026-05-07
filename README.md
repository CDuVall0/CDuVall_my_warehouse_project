# my_warehouse_project
I built a Python-based warehouse inventroy system using PostgreSQL and Docker. This project was created using notes and examples from my professor, including concepts learned from the ATM project, which helped strengthen my understanding of this warehouse system. I also used my textbook and other credible resources to help enhance my understanding throughout the process. This project allows users to view, restock, and reduce inventory while enforcing key rules like valid SKUs and preventing negative stock.

## Features
- View inventory 
- Increase inventory stock
- Reduce inventory stock
- Prevent negative inventory
- Validate SKUs

## Required Files
- main.py: The Python CLI application.
- init.sql: The database setup script with 10+ items.
- Dockerfile: For the Python application.
- docker-compose.yml: To orchestrate the App and DB.
- requirements.txt: Listing psycopg2-binary.

## To Run the Project
Open the project folder in the terminal and run:

docker compose up --build

If the menu does not allow terminal input, run:

docker compose down -v --remove-orphans
docker compose up -d --build
docker compose run app



