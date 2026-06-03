# Imports 
from exchange.cmms.test_kit.objs.base_class import BaseTestKitClass

class Components(BaseTestKitClass):
	_query = 'Component'
	_keys = ['name', 'vendor']
	_data = [
		['Component A', 'Vendor A']
		, ['Component B', 'Vendor B']
		, ['Component C', 'Vendor C']
		, ['Component D', 'Vendor D']
		]
