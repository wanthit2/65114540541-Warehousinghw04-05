#!/bin/sh
pip install 'sqlalchemy<2.0' clickhouse-sqlalchemy clickhouse-driver
superset db upgrade
superset fab create-admin --username admin --firstname Admin --lastname User --email admin@example.com --password admin
superset init
superset run -p 8088 --with-threads --reload --debugger
