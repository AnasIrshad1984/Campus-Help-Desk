-- Query 1: Which devices currently need repair?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- Query 2: How many devices of each type are recorded?
SELECT device_type, COUNT(*) AS total_devices
FROM devices
GROUP BY device_type
ORDER BY total_devices DESC, device_type ASC;

-- Query 3: Which devices are currently active?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Active'
ORDER BY device_type ASC, device_id ASC;
