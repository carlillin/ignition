# Imports
from exchange.cmms.common.dataclass.message import Message
from exchange.cmms.db import handler as DbHandler
from exchange.cmms.db import transaction
import java.lang.Exception
from uuid import uuid4

# Logger
logger = exchange.cmms.common.logger.Logger(__name__)

# Functions
isAutoGenerate = lambda x: str(uuid4()) if x.lower() == 'auto' else x

def insertSingle(locationId, identifier):
	"""Insert a single item into inventory"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Generate identifier
		identifier = isAutoGenerate(identifier)
		
		# Execute the actions 
		result = DbHandler.get('inventory').insert(locationId, identifier)
					
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error inserting inventory.')
			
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
	
def insertBulk(locationId, data):
	"""Insert multiple items into inventory"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Get item identifiers
		identifiers = data.getColumnAsList(data.getColumnIndex('identifier'))
		identifiers = list(map(isAutoGenerate, identifiers))
		
		# Execute the actions
		result = DbHandler.get('inventory').insertBulk(locationId, identifiers)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error inserting inventory.')
			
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
	
def delete(inventoryIds):
	"""Delete items from inventory"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		result = DbHandler.get('inventory').remove(inventoryIds)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error deleting inventory.')
			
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