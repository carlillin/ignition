# Import Test Kit Objects
from exchange.cmms.test_kit.objs.work_order import WorkOrders
from exchange.cmms.test_kit.objs.component import Components
from exchange.cmms.test_kit.objs.equipment import Equipments
from exchange.cmms.test_kit.objs.inventory import Inventorys
from exchange.cmms.test_kit.objs.location import Locations
from exchange.cmms.test_kit.objs.vendor import Vendors
from exchange.cmms.test_kit.objs.site import Sites

# Objects Data List
data = [
	Vendors
	, Components
	, Sites
	, Equipments
	, Locations
	, Inventorys
	, WorkOrders
]

# Other Imports
from exchange.cmms.common.configs import DB_TYPE, QUERY_PATH

# Build Function
def build():
	"""Create CMMS demo data"""
	PATH = QUERY_PATH.format(DB_TYPE, 'TestKit')
	for item in data:
		path = PATH.format(item.getTestKitQuery())
		for i in item.getTestKitData():
			system.db.runNamedQuery(path, i)
		item.doOtherStuff()
