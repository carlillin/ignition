# Imports
from exchange.cmms.common.dataclass.message import Message
from exchange.cmms.db import handler as DbHandler
from exchange.cmms.db import transaction
import java.lang.Exception

# Logger
logger = exchange.cmms.common.logger.Logger(__name__)

# Functions
def create(name, vendorId):
	"""Create a new component"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions 
		result = DbHandler.get('component').create(name, vendorId, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error creating component.')
			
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

def update(id, name, vendorId, active):
	"""Update an existing component"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		result = DbHandler.get('component').update(id, name, vendorId, active, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error updating component.')
			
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
	"""Delete component"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		result = DbHandler.get('component').delete(id, txId)
		
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error deleting component.')
			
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