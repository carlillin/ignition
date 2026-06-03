SELECT
	JSON_BUILD_OBJECT('value', id, 'label', name, 'isDisabled', active) AS item
FROM excmms_component