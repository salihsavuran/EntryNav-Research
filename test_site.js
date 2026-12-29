// Run with node test_site.js after generating docs/index.html.
const assert=require('node:assert/strict'), vm=require('node:vm');
const source=require('node:fs').readFileSync('docs/index.html','utf8').split('<script>')[1].split('</script>')[0];
class Element {
 constructor(){this.value='';this.children=[]}
 append(el){this.children.push(el)}
 add(el){this.append(el)}
 replaceChildren(){this.children=[]}
 insertRow(){const el=new Element();this.append(el);return el}
 insertCell(){return this.insertRow()}
}
const elements={},document={getElementById:id=>elements[id]??=new Element(),createElement:()=>new Element()};
vm.runInNewContext(source,{document,Option:Element},{timeout:1000});
const {query,nav,cards}=elements;
assert(cards.children.length>=2);
for(const [term,filter,expected] of [['00001705','ROUTE','F55'],['225d','Non-nav','F20'],['225e','ROUTE','F48'],['00002747','','F20']]){
 query.value=term;nav.value=filter;query.oninput();
 assert(cards.children.some(card=>card.children[0].children[0].textContent===expected));
}
query.value='no such device';nav.onchange();assert.equal(cards.children.length,0);
console.log('Search, navigation filters and empty result passed');
