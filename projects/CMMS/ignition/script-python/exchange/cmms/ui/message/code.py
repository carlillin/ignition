from exchange.cmms.engine.tasks import MessageClearTask
from exchange.cmms.engine import handler
from uuid import uuid4

def scheduleMessageClear(sessionId, messageId, timeout):
	""" """
	task = MessageClearTask(sessionId, messageId)
	isScheduled = handler.get('scheduler').schedule('one-shot', task, timeout, 'cmms-message')
	return isScheduled.get('scheduled', False)