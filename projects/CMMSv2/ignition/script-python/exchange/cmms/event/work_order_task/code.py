# Imports
from exchange.cmms.common.dataclass.message import Message
from exchange.cmms.db import handler as DbHandler
from exchange.cmms.db import transaction
import java.lang.Exception

# Logger
logger = exchange.cmms.common.logger.Logger(__name__)

# Functions
def issue(workorderId):
	"""Issue new work orders"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		workorderTask = DbHandler.get('work_order_task')
		result = workorderTask.issueMultiple(workorderId, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error issuing work order task.')
			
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
	
def issueSingle(workorderId, equipmentId, lastMaintenance=None):
	"""Issue new work orders"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		if lastMaintenance:
			DbHandler.get('equipment').setLastMaintenance(equipmentId, lastMaintenance, txId)
		
		workorderTask = DbHandler.get('work_order_task')
		result = workorderTask.issue(workorderId, equipmentId, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error issuing work order task.')
			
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
	
def onHold(id):
	"""Place a work order task in the on hold state"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Get db handlers
		workorderTask = DbHandler.get('work_order_task')
		inventory = DbHandler.get('inventory')
		
		# Release any locked inventory
		inventoryIds = workorderTask.lockedInventory(id)
		if len(inventoryIds) > 0:
			inventoryReleased = inventory.release(inventoryIds, txId)
		
		# Place work order task on hold
		result = workorderTask.onHold(id, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set("Error placing work order task 'on hold'.")
			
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
	
def inProgress(id, owner):
	"""Place a work order task in the in progress state"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Get the db handlers
		workorderTask = DbHandler.get('work_order_task')
		inventory = DbHandler.get('inventory')
		
		# Get the required work order inventory and ids
		requirements = workorderTask.requiredInventory(id)
		inventoryIds = inventory.getRequiredInventoryIds(requirements)
		
		# Lock inventory and place task in progress
		inventoryLocked = inventory.lock(inventoryIds, txId)
		result = workorderTask.inProgress(id, owner, inventoryIds, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set("Error placing work order task 'in progress'.")
			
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
	
def complete(id):
	"""Place a work order task in the complete state"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Get db handlers
		workorderTask = DbHandler.get('work_order_task')
		inventory = DbHandler.get('inventory')
		
		# Retire/Consume the inventory from this work order task
		inventoryIds = workorderTask.lockedInventory(id)
		if len(inventoryIds) > 0:
			inventoryRetired = inventory.retire(inventoryIds, txId)
		
		# Set the work order task into the complete state
		result = workorderTask.complete(id, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set("Error placing work order task 'complete'.")
			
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
	"""Delete a work order"""
	# Start db transaction
	txId = transaction.start()
	message = Message()
	
	# Try/Except Block
	try:
		# Execute the actions
		workorderTask = DbHandler.get('work_order_task')
		result = workorderTask.delete(id, txId)
			
		# Set outcome error
		error = False
	except (Exception, java.lang.Exception), e:
		# Rollback Transaction
		transaction.rollback(txId)
		
		# Log error
		logger.info(str(e))
		
		# Set error message
		message.set('Error deleting work order task.')
			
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
