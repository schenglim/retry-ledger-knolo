import { strict as assert } from 'node:assert';
export function reconcile(records) {
  const groups = new Map();
  for (const r of records) {
    if (![r.tenant,r.key,r.currency,r.destination].every(x=>typeof x==="string"&&x.length>0) || !Number.isSafeInteger(r.amountCents)||r.amountCents<0 || !["accepted","timeout","rejected"].includes(r.status)) throw Error("invalid record");
    const id=JSON.stringify([r.tenant,r.key]);
    if(!groups.has(id)) groups.set(id,[]);
    groups.get(id).push(r);
  }
  return [...groups.values()].map(rows=>{
    const r=rows[0];const signatures=new Set(rows.map(x=>JSON.stringify([x.amountCents,x.currency,x.destination])));
    const state=signatures.size>1?"conflict":rows.some(x=>x.status==="accepted")?"accepted":rows.some(x=>x.status==="timeout")?"pending":"rejected";
    return {tenant:r.tenant,key:r.key, state, currency:r.currency,chargeCents:state==="accepted"?r.amountCents:0,attempts:rows.length,rule:state==="conflict"?"payload conflict":state==="pending"?"unknown outcome":state==="accepted"&&rows.length>1?"retry reuse":"settlement evidence"};
  });
}
export function totals(results) {
 const t={};for(const row of results) if(row.state==="accepted") { const n=(t[row.currency]??0)+row.chargeCents;if(!Number.isSafeInteger(n))throw Error("overflow");t[row.currency]=n; } return t;
}
