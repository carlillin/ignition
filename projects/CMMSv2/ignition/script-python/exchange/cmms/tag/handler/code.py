# Imports
from exchange.cmms.common.dataclass.udt import UdtDefinition
from exchange.cmms.common.configs import UDT_TYPE_ID
## TODO: Refactor using new UdtDefinition

# Handler Functions
def create(path, name):
	"""Create a udt instance of of the CMMS/Equipment UDT
	
	Args:
		path: root path to the tag
		name: name of the tag at the root path
	Returns:
		path to udt instance if configured successfully else None
	"""
	tag = UdtDefinition(name)
	result = system.tag.configure(path, [tag.props], 'a')[0]
	if not result.isGood():
		raise Exception(str(result))
	return result.isGood()
	
def move(location, destination):
	"""Move udt instance to a new location
	
	Args:
		currentPath: path to the udt instance (recommended to include tag provider)
		destination: where the instance will be moved to (must include tag provider) 
	Returns:
		bool
	"""
	if location != destination:
		if not system.tag.exists(location):
			raise Exception("Tag does not exist.")
		
		return system.tag.move([location], destination, 'a')[0].isGood()
	else:
		return False

def delete(path):
	"""Delete tag at the provided path
	
	Args:
		paths: path of tag to delete
	Returns:
		bool if all tags were deleted
	"""
	if bool(path):
		if not system.tag.exists(path):
			raise Exception("Tag does not exist.")
		
		if system.tag.getConfiguration(path)[0].get('typeId') != UDT_TYPE_ID:
			raise Exception("Tag type does not match, '{0}' tag.",format(UDT_TYPE_ID))
		
		value = all(system.tag.deleteTags([path]))
	else:
		value = False
	return value
	
def update(currentPath, destination):
	"""Update the tag"""
	# Move Tag
	if bool(currentPath) and bool(destination):
		value = move(currentPath, destination)
	
	# Delete tag
	elif bool(currentPath) and not bool(destination):
		value = delete(currentPath)
	
	# Create a new tag
	elif not bool(currentPath) and bool(destination):
		path, name = destination.rsplit('/', 1)
		value = create(path, name)
		
	else:
		value = False
	return value
