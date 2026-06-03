# Imports
from exchange.cmms.common.configs import DB_TYPE, QUERY_PATH

# meta scripts used to build/teardown the database tables
QUERY = {
	'tables': [
		'vendor'
		, 'component'
		, 'site'
		, 'equipment'
		, 'location'
		, 'inventory'
		, 'work_order'
		, 'work_order_task'
	]
}

def build():
	"""Create the database tables needed for the CMMS exchange resource"""
	built = 0
	path = QUERY_PATH.format(DB_TYPE, 'Schema/Build')
	print 'Building CMMS projects database tables...'
	for _ in QUERY['tables']:
		tableName = 'excmms_{0}'.format(_)
		try:
			system.db.runNamedQuery(path.format(_))
			print "Table: '{0}' built...".format(tableName)
			built += 1
		except Exception as e:
			print "Table: '{0}' could not be built...".format(tableName)
			print 'Error: {0}\n'.format(str(e))
	print ' {0}/{1} database tables sucessfully built.'.format(built, len(QUERY['tables']))
	
def teardown():
	"""Tears down the database tables needed for the CMMS exchange resource"""
	teardown = 0
	path = QUERY_PATH.format(DB_TYPE, 'Schema/Teardown').format('Query')
	print 'Tearing down CMMS projects database tables...'
	for _ in reversed(QUERY['tables']):
		tableName = 'excmms_{0}'.format(_)
		try:
			system.db.runNamedQuery(path, {'tableName': tableName})
			print "Table: '{0}' torn down...".format(tableName)
			teardown += 1
		except Exception as e:
			print "Table: '{0}' could not be torn down...".format(tableName)
			print 'Error: {0}\n'.format(str(e))
	print '{0}/{1} database tables sucessfully torn down.'.format(teardown, len(QUERY['tables']))