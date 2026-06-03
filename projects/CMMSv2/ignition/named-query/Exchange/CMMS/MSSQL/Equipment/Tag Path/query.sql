SELECT
	CASE
		WHEN tag_path != ''
			THEN CONCAT(tag_path, '/', name)
		ELSE ''
	END AS tag_path
FROM excmms_equipment
WHERE id = :id