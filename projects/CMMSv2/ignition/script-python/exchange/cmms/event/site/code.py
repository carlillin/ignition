# Imports
from exchange.cmms.common.dataclass.message import Message
from exchange.cmms.db import handler as DbHandler
from exchange.cmms.db import transaction
import java.lang.Exception

# Logger
logger = exchange.cmms.common.logger.Logger(__name__)

# Functions
def create(name, lat, lng):
	"""Create a new site"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions 
		result = DbHandler.get('site').create(name, lat, lng, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error creating site.')
			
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

def update(id, name, lat, lng, active):
	"""Update an existing site"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		result = DbHandler.get('site').update(id, name, lat, lng, active, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error updating site.')
			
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
	"""Delete site"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		result = DbHandler.get('site').delete(id, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error deleting site.')
			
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