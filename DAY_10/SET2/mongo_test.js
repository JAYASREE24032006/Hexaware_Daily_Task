const d = db.getSiblingDB('day10bank');
d.fraud_alerts.insertOne({_id: 1, accountId: 1,
    type: 'Unusual debit'});
