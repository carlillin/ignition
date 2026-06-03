from exchange.cmms.common.popup import openPopup
	
def deleteConfirmation(item, itemType):
	"""Open DeleteConfirmation popup
	
	Args:
		item: item being deleted
		itemType: type of item being deleted (shown in header)
	Returns:
		None
	"""
	openPopup('delete-confirmation', 'DeleteConfirmation', item=item, itemType=itemType, position={'width': 'auto'})
	return None
	
def userSettings(deviceType='browser'):
	"""Open UserSettings popup
	
	Args:
		None
	Returns:
		None
	"""
	position = {'top': 15, 'right': 15, 'height': 235} if deviceType == 'browser' else {'bottom': 25, 'right': 15, 'height': 235}
	openPopup('popup-user-settings', 'UserSettings', position=position)
	return None
	
def addInventory(id, deviceType='browser'):
	"""Open AddInventory popup
	
	Args:
		-
	Returns:
		None
	"""
	width = '600px' if deviceType == 'browser' else '300px'
	openPopup('cmms-add-inventory', 'AddInventory', location_id=id, position={'width': width})
	return None
	
def deleteInventory(id, data, deviceType):
	"""Open DeleteInventory popup
	
	Args:
		id:
		data:
		deviceType: 
	Returns:
		None
	"""
	width = '600px' if deviceType == 'browser' else '300px'
	openPopup('cmms-delete-inventory', 'DeleteInventory', location_id=id, data=data, position={'width': width})
	return None
	
def cronScheduleBuilder():
	"""Open CronScheduleBuilder popup
	
	Args:
		-
	Returns:
		None
	"""
	pass
	return None
	
def issueWorkOrder():
	"""Open IssueWorkOrder popup
	
	Args:
		-
	Returns:
		None
	"""
	pass
	return None
	
def workOrderInProgress():
	"""Open WorkOrderTaskInProgress popup
	
	Args:
		-
	Returns:
		None
	"""
	pass
	return None
	
def setEquipmentTag():
	"""Open SetEquipmentTag popup
	
	Args:
		-
	Returns:
		None
	"""
	pass
	return None