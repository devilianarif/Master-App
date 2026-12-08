import assert from 'node:assert/strict';
import {normalizeProgress} from '../03-code-library/javascript/normalize-progress.mjs';
for(const [a,b] of [[-1,0],[120,100],[37,37],[NaN,null],[Infinity,null],[null,null],['42',null]]) assert.equal(normalizeProgress(a),b);
console.log('JS reference: 7 assertions PASS');
