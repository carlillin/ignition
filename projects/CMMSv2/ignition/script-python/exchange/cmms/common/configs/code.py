### Configuration values shared across the project ###

## Name of the project to use for queries
PROJECT_NAME = system.project.getProjectName()

## Type of database
DB_TYPE = str(system.db.getConnectionInfo().getValueAt(0, 'DBType')).upper()

## Name of the database connection
DB_NAME = str(system.db.getConnectionInfo().getValueAt(0, 'Name'))

## Base query path
QUERY_PATH = 'Exchange/CMMS/{0}/{1}/{{0}}'

## UDT Type
UDT_TYPE_ID = 'CMMS/Equipment'

## Engine Scheduler Name
ENGINE_NAME = 'cmms'