const d = db.getSiblingDB('day10retail');
const stream = d.products.watch([
    {$match: {operationType: 'update',
      'updateDescription.updatedFields.price':
          {$exists: true}}}
]);
try {
    while (stream.hasNext()) {
        const e = stream.next();
        printjson({id: e.documentKey._id,
          price: e.updateDescription.updatedFields.price,
          time: e.wallTime});
    }
} finally { stream.close(); }
