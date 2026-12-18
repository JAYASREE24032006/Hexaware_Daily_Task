const d = db.getSiblingDB('day10retail');
d.products.insertOne({_id: 1, price: 100});
d.products.updateOne({_id: 1}, {$set: {price: 130}});
