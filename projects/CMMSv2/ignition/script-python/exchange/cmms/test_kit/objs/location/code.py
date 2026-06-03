# Imports 
from exchange.cmms.test_kit.objs.base_class import BaseTestKitClass

class Locations(BaseTestKitClass):
	_query = 'Location'
	_keys = ['name', 'component', 'method_type', 'min_quantity', 'max_quantity']
	_data = [
		['Location A', 'Component A', 'lifo', 1, 10]
		, ['Location B', 'Component B', 'fifo', 10, 100]
		, ['Location C', 'Component C', 'lifo', 5, 10]
		, ['Location D', 'Component D', 'fifo', 7, 7]
	]