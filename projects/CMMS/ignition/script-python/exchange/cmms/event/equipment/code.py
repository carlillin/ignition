# Imports
from exchange.cmms.common.dataclass.message import Message
from exchange.cmms.tag import handler as TagHandler	
from exchange.cmms.db import handler as DbHandler
from exchange.cmms.db import transaction
import java.lang.Exception

# Logger
logger = exchange.cmms.common.logger.Logger(__name__)

# Functions
def create(name, siteId, vendorId, tagPath):
	"""Create a new equipment"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		if tagPath:
			TagHandler.create(tagPath, name)
		result = DbHandler.get('equipment').create(name, siteId, vendorId, tagPath, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error creating equipment.')
			
		# Set result/error outcome
		result, error = -1, True
	else:
		# Commit Transaction
		transaction.commit(txId)
	finally:
		# Close Transaction
		transaction.close(txId)
		
	if bool(message):
		message.send()
	return result, error
	
def update(id, name, siteId, vendorId, tagPath, active):
	"""Update existing equipment"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Get the db equipment handler
		equipment = DbHandler.get('equipment')
		
		# Get current tag path
		currentPath = equipment.getTagPath(id)
		TagHandler.update(currentPath, tagPath)
		
		result = equipment.update(id, name, siteId, vendorId, tagPath, active, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error updating equipment.')
			
		# Set result/error outcome
		result, error = -1, True
	else:
		# Commit Transaction
		transaction.commit(txId)
	finally:
		# Close Transaction
		transaction.close(txId)
		
	if bool(message):
		message.send()
	return result, error
	
def delete(id):
	"""Create a new equipment"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		equipment = DbHandler.get('equipment')
		
		# Delet current udt instance if exists
		tagPath = equipment.getTagPath(id)
		if tagPath:
			tagPath = TagHandler.delete(tagPath)
			
		result = equipment.delete(id, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error deleting equipment.')
			
		# Set result/error outcome
		result, error = -1, True
	else:
		# Commit Transaction
		transaction.commit(txId)
	finally:
		# Close Transaction
		transaction.close(txId)
		
	if bool(message):
		message.send()
	return result, error