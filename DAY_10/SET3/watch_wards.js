const d = db.getSiblingDB('day10hospital');
const stream = d.ward_alerts.watch([
    {$match: {operationType: 'insert',
              'fullDocument.severity': 'critical'}}
]);
try {
    while (stream.hasNext()) {
        const e = stream.next();
        printjson({ward: e.fullDocument.ward,
                   time: e.wallTime});
    }
} finally { stream.close(); }
