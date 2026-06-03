from exchange.cmms.common.dataclass.message import Message

def goTo(item, params={}):
	"""Message sender function to navigate within the CMMS resource
	
	Args:
		path: view path to navigate to (relative to 'Exchange/CMMS')
		params: key-word args to go into the view params
	Returns:
		None
	"""
	PAYLOAD = {
		'home': {'path': 'Exchange/CMMS/Page/Home', 'params': {}}
		
		, 'facility': {'path': 'Exchange/CMMS/Page/Facility', 'params': {}}
		
		, 'work-order': {'path': 'Exchange/CMMS/Page/WorkOrders', 'params': {}}
		, 'work-order-item': {'path': 'Exchange/CMMS/Item/WorkOrder', 'params': {'id': -1}}
		
		, 'tasks': {'path': 'Exchange/CMMS/Page/WorkOrderTasks', 'params': {}}
		, 'work-order-task-item': {'path': 'Exchange/CMMS/Item/WorkOrderTask', 'params': {'id': -1}}
		
		, 'inventory': {'path': 'Exchange/CMMS/Page/Inventory', 'params': {}}
		, 'inventory-location': {'path': 'Exchange/CMMS/Item/Location', 'params': {'id': -1}}
		
		, 'vendor': {'path': 'Exchange/CMMS/Page/Manage', 'params': {'item': 'vendor'}}
		, 'component': {'path': 'Exchange/CMMS/Page/Manage', 'params': {'item': 'component'}}
		, 'vendor-item': {'path': 'Exchange/CMMS/Item/Vendor', 'params': {'id': -1}}
		, 'component-item': {'path': 'Exchange/CMMS/Item/Component', 'params': {'id': -1}}
	}
	item = item.lower().replace(' ', '-')
	if PAYLOAD.get(item):
		payload = PAYLOAD.get(item).copy()
		payload['params'].update(params)
		Message.close()
		system.perspective.sendMessage('cmms-navigate', payload)
	return None