# Imports
from exchange.cmms.common.dataclass.enum.enum import EquipmentStatus
from exchange.cmms.common.configs import UDT_TYPE_ID

# Functions
def setStatus(path, value):
	"""Set the udt instance status value tag
	
	Args:
		path: path to the udt instance
		value: value to set 'StatusValue' tag to 
	Returns:
		bool
	"""
	if str(value) in ['Idle', 'Running', 'Maintenance', 'Downtime']:
		if not system.tag.exists(path):
			raise Exception("Tag does not exist.")
		
		if system.tag.getConfiguration(path)[0].get('typeId') != 'CMMS/Equipment':
			raise Exception("Tag type does not match, CMMS/Equipment tag.")
		
		statusValueTagPath = '{0}/Status'.format(path)
		return all(system.tag.writeBlocking([statusValueTagPath], [str(value)]))
	else:
		raise Exception("Invalid status '{0}' entered.".format(value))
		
def getMetric(path, status):
	"""Get the equipment metric for the tag at this path
	
	Args:
		path: path to the udt tag
		metric: metric to get {Idle, Running, Downtime, Maintenance}
	Returns:
		value in seconds
	"""
	if not status in EquipmentStatus.getValues():
		raise Exception("Invalid status '{0}' entered.".format(metric))
		
	if not system.tag.exists(path):
		raise Exception("Tag does not exist.")
	
	if system.tag.getConfiguration(path)[0].get('typeId') != UDT_TYPE_ID:
		raise Exception("Tag type does not match, '{0}' tag.".format(UDT_TYPE_ID))
		
	# Get the tag
	tag = system.tag.readBlocking([path])[0].value
	
	# Get the metric value
	currentValue = tag['Metrics'][status]
	
	# Check if equipment is current in that state
	if tag['StartTime'][status]:
		startTime = system.date.fromMillis(tag['StartTime'][status])
		currentValue += system.date.secondsBetween(startTime, system.date.now())
	return int(currentValue)
	
def getRuntime(path):
	"""Get the equipment runtime of this tag
	
	Args:
		path: path to the udt tag
	Returns:
		runtime value in seconds
	"""
	return getMetric(path, 'Running')
	
def getIdle(path):
	"""Get the equipment idle time of this tag
	
	Args:
		path: path to the udt tag
	Returns:
		value in seconds
	"""
	return getMetric(path, 'Idle')
	
def getMaintenance(path):
	"""Get the equipment maintenance time of this tag
	
	Args:
		path: path to the udt tag
	Returns:
		value in seconds
	"""
	return getMetric(path, 'Maintenance')
	
def getDowntime(path):
	"""Get the equipment downtime of this tag
	
	Args:
		path: path to the udt tag
	Returns:
		value in seconds
	"""
	return getMetric(path, 'Downtime')
	
	