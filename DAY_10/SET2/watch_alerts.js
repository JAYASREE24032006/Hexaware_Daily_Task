const d = db.getSiblingDB('day10bank');
const stream = d.fraud_alerts.watch([
    {$match: {operationType: 'insert'}}
]);
try {
    while (stream.hasNext()) {
        printjson(stream.next().fullDocument);
    }
} finally { stream.close(); }
