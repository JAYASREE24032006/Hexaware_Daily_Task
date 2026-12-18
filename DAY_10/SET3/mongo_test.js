const d = db.getSiblingDB('day10hospital');
d.ward_alerts.insertOne({_id: 1, ward: 'ICU',
    severity: 'critical'});
d.ward_alerts.insertOne({_id: 2, ward: 'General',
    severity: 'normal'});
