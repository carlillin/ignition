# Imports
from exchange.cmms.common.dataclass.task import AbstractTask
from exchange.cmms.common.configs import PROJECT_NAME

# Classes
class CronScheduleTask(AbstractTask):
	"""Work order executed by a cron schedule"""
	def __init__(self, taskName, workorderId):
		AbstractTask.__init__(self, 'CronScheduleTask', '{0} - Work Order(s) Issued'.format(taskName), True)
		self.taskName = taskName
		self.workorderId = workorderId
		
	def action(self):
		args = {
			'project': PROJECT_NAME
			, 'messageHandler': 'cmms-wo-cron-issue'
			, 'payload': {'workorderId': self.workorderId}
			, 'scope': 'G'
		}
		system.util.sendMessage(**args)
		return None
		
class RuntimeScheduleTask(AbstractTask):
	"""Work order executed by a cron schedule"""
	def __init__(self, taskName, workorderId):
		AbstractTask.__init__(self, 'RunTimeScheduleTask', '{0} - Work Order(s) Issued'.format(taskName), True)
		self.taskName = taskName
		self.workorderId = workorderId
		
	def action(self):
		args = {
			'project': PROJECT_NAME
			, 'messageHandler': 'cmms-wo-runtime-issue'
			, 'payload': {'workorderId': self.workorderId}
			, 'scope': 'G'
		}
		system.util.sendMessage(**args)
		return None
			
class MessageClearTask(AbstractTask):
	""" """
	def __init__(self, sessionId, messageId):
		AbstractTask.__init__(self, 'MessageClearTask', 'Message Cleared.', False)
		self.sessionId = sessionId
		self.messageId = messageId
		
	def action(self):
		""" """
		args = {
			'project': PROJECT_NAME
			, 'messageHandler': 'cmms-message-clear-session'
			, 'payload': {'messageId': self.messageId}
			, 'scope': 'S'
			, 'clientSessionId': self.sessionId
		}
		system.util.sendMessage(**args)
		return None