SELECT
	JSON_BUILD_OBJECT('value', location.id, 'label', CONCAT(component.name, ' (', location.name, ')'), 'isDisabled', location.active) AS item
FROM excmms_location AS location
	LEFT JOIN excmms_component AS component
		ON location.component_id = component.id
ORDER BY component.name, location.name