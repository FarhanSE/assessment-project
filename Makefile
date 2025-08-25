.SILENT:

install_dependencies:
	pip install -r requirements.txt

run:
	cd src && python manage.py runserver

makemigrations:
	cd src && python manage.py makemigrations

migrate:
	cd src && python manage.py migrate

