def addPart(new_part, wash):
#	new_part = "EMPTY" #self.getSibling("TextField").props.text
#	wash = False #self.getSibling("Checkbox").props.selected

	# urrent tank values
	tank_data_tag = system.tag.readBlocking('[default]ECoat/tank_data')
	tank_data_value = tank_data_tag[0].value
	headers = ["index","slot_name", "part", "wash"]			
  	print(tank_data_value)
	# Convert to a PyDataset
	pyData = system.dataset.toPyDataSet(tank_data_value)
	data = []
	
	data.append([0,"Stage 1", new_part, wash])
	
	for row in pyData:		
		index = len(data)
#		stage = 
		if index < 34:
			
			data.append([pyData[index][0],pyData[index][1], pyData[index-1][2], pyData[index-1][3]])
	
	new_data = system.dataset.toDataSet(headers, data)
	system.tag.writeBlocking('[default]ECoat/tank_data', new_data)