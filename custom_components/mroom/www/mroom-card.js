var P=globalThis,D=P.ShadowRoot&&(P.ShadyCSS===void 0||P.ShadyCSS.nativeShadow)&&"adoptedStyleSheets"in Document.prototype&&"replace"in CSSStyleSheet.prototype,K=Symbol(),de=new WeakMap,x=class{constructor(e,t,n){if(this._$cssResult$=!0,n!==K)throw Error("CSSResult is not constructable. Use `unsafeCSS` or `css` instead.");this.cssText=e,this.t=t}get styleSheet(){let e=this.o,t=this.t;if(D&&e===void 0){let n=t!==void 0&&t.length===1;n&&(e=de.get(t)),e===void 0&&((this.o=e=new CSSStyleSheet).replaceSync(this.cssText),n&&de.set(t,e))}return e}toString(){return this.cssText}},he=s=>new x(typeof s=="string"?s:s+"",void 0,K),E=(s,...e)=>{let t=s.length===1?s[0]:e.reduce((n,i,o)=>n+(r=>{if(r._$cssResult$===!0)return r.cssText;if(typeof r=="number")return r;throw Error("Value passed to 'css' function must be a 'css' function result: "+r+". Use 'unsafeCSS' to pass non-literal values, but take care to ensure page security.")})(i)+s[o+1],s[0]);return new x(t,s,K)},pe=(s,e)=>{if(D)s.adoptedStyleSheets=e.map(t=>t instanceof CSSStyleSheet?t:t.styleSheet);else for(let t of e){let n=document.createElement("style"),i=P.litNonce;i!==void 0&&n.setAttribute("nonce",i),n.textContent=t.cssText,s.appendChild(n)}},W=D?s=>s:s=>s instanceof CSSStyleSheet?(e=>{let t="";for(let n of e.cssRules)t+=n.cssText;return he(t)})(s):s;var{is:ze,defineProperty:qe,getOwnPropertyDescriptor:Ie,getOwnPropertyNames:Ve,getOwnPropertySymbols:Fe,getPrototypeOf:Ke}=Object,z=globalThis,me=z.trustedTypes,We=me?me.emptyScript:"",Be=z.reactiveElementPolyfillSupport,C=(s,e)=>s,B={toAttribute(s,e){switch(e){case Boolean:s=s?We:null;break;case Object:case Array:s=s==null?s:JSON.stringify(s)}return s},fromAttribute(s,e){let t=s;switch(e){case Boolean:t=s!==null;break;case Number:t=s===null?null:Number(s);break;case Object:case Array:try{t=JSON.parse(s)}catch{t=null}}return t}},ge=(s,e)=>!ze(s,e),fe={attribute:!0,type:String,converter:B,reflect:!1,useDefault:!1,hasChanged:ge};Symbol.metadata??=Symbol("metadata"),z.litPropertyMetadata??=new WeakMap;var g=class extends HTMLElement{static addInitializer(e){this._$Ei(),(this.l??=[]).push(e)}static get observedAttributes(){return this.finalize(),this._$Eh&&[...this._$Eh.keys()]}static createProperty(e,t=fe){if(t.state&&(t.attribute=!1),this._$Ei(),this.prototype.hasOwnProperty(e)&&((t=Object.create(t)).wrapped=!0),this.elementProperties.set(e,t),!t.noAccessor){let n=Symbol(),i=this.getPropertyDescriptor(e,n,t);i!==void 0&&qe(this.prototype,e,i)}}static getPropertyDescriptor(e,t,n){let{get:i,set:o}=Ie(this.prototype,e)??{get(){return this[t]},set(r){this[t]=r}};return{get:i,set(r){let c=i?.call(this);o?.call(this,r),this.requestUpdate(e,c,n)},configurable:!0,enumerable:!0}}static getPropertyOptions(e){return this.elementProperties.get(e)??fe}static _$Ei(){if(this.hasOwnProperty(C("elementProperties")))return;let e=Ke(this);e.finalize(),e.l!==void 0&&(this.l=[...e.l]),this.elementProperties=new Map(e.elementProperties)}static finalize(){if(this.hasOwnProperty(C("finalized")))return;if(this.finalized=!0,this._$Ei(),this.hasOwnProperty(C("properties"))){let t=this.properties,n=[...Ve(t),...Fe(t)];for(let i of n)this.createProperty(i,t[i])}let e=this[Symbol.metadata];if(e!==null){let t=litPropertyMetadata.get(e);if(t!==void 0)for(let[n,i]of t)this.elementProperties.set(n,i)}this._$Eh=new Map;for(let[t,n]of this.elementProperties){let i=this._$Eu(t,n);i!==void 0&&this._$Eh.set(i,t)}this.elementStyles=this.finalizeStyles(this.styles)}static finalizeStyles(e){let t=[];if(Array.isArray(e)){let n=new Set(e.flat(1/0).reverse());for(let i of n)t.unshift(W(i))}else e!==void 0&&t.push(W(e));return t}static _$Eu(e,t){let n=t.attribute;return n===!1?void 0:typeof n=="string"?n:typeof e=="string"?e.toLowerCase():void 0}constructor(){super(),this._$Ep=void 0,this.isUpdatePending=!1,this.hasUpdated=!1,this._$Em=null,this._$Ev()}_$Ev(){this._$ES=new Promise(e=>this.enableUpdating=e),this._$AL=new Map,this._$E_(),this.requestUpdate(),this.constructor.l?.forEach(e=>e(this))}addController(e){(this._$EO??=new Set).add(e),this.renderRoot!==void 0&&this.isConnected&&e.hostConnected?.()}removeController(e){this._$EO?.delete(e)}_$E_(){let e=new Map,t=this.constructor.elementProperties;for(let n of t.keys())this.hasOwnProperty(n)&&(e.set(n,this[n]),delete this[n]);e.size>0&&(this._$Ep=e)}createRenderRoot(){let e=this.shadowRoot??this.attachShadow(this.constructor.shadowRootOptions);return pe(e,this.constructor.elementStyles),e}connectedCallback(){this.renderRoot??=this.createRenderRoot(),this.enableUpdating(!0),this._$EO?.forEach(e=>e.hostConnected?.())}enableUpdating(e){}disconnectedCallback(){this._$EO?.forEach(e=>e.hostDisconnected?.())}attributeChangedCallback(e,t,n){this._$AK(e,n)}_$ET(e,t){let n=this.constructor.elementProperties.get(e),i=this.constructor._$Eu(e,n);if(i!==void 0&&n.reflect===!0){let o=(n.converter?.toAttribute!==void 0?n.converter:B).toAttribute(t,n.type);this._$Em=e,o==null?this.removeAttribute(i):this.setAttribute(i,o),this._$Em=null}}_$AK(e,t){let n=this.constructor,i=n._$Eh.get(e);if(i!==void 0&&this._$Em!==i){let o=n.getPropertyOptions(i),r=typeof o.converter=="function"?{fromAttribute:o.converter}:o.converter?.fromAttribute!==void 0?o.converter:B;this._$Em=i;let c=r.fromAttribute(t,o.type);this[i]=c??this._$Ej?.get(i)??c,this._$Em=null}}requestUpdate(e,t,n,i=!1,o){if(e!==void 0){let r=this.constructor;if(i===!1&&(o=this[e]),n??=r.getPropertyOptions(e),!((n.hasChanged??ge)(o,t)||n.useDefault&&n.reflect&&o===this._$Ej?.get(e)&&!this.hasAttribute(r._$Eu(e,n))))return;this.C(e,t,n)}this.isUpdatePending===!1&&(this._$ES=this._$EP())}C(e,t,{useDefault:n,reflect:i,wrapped:o},r){n&&!(this._$Ej??=new Map).has(e)&&(this._$Ej.set(e,r??t??this[e]),o!==!0||r!==void 0)||(this._$AL.has(e)||(this.hasUpdated||n||(t=void 0),this._$AL.set(e,t)),i===!0&&this._$Em!==e&&(this._$Eq??=new Set).add(e))}async _$EP(){this.isUpdatePending=!0;try{await this._$ES}catch(t){Promise.reject(t)}let e=this.scheduleUpdate();return e!=null&&await e,!this.isUpdatePending}scheduleUpdate(){return this.performUpdate()}performUpdate(){if(!this.isUpdatePending)return;if(!this.hasUpdated){if(this.renderRoot??=this.createRenderRoot(),this._$Ep){for(let[i,o]of this._$Ep)this[i]=o;this._$Ep=void 0}let n=this.constructor.elementProperties;if(n.size>0)for(let[i,o]of n){let{wrapped:r}=o,c=this[i];r!==!0||this._$AL.has(i)||c===void 0||this.C(i,void 0,o,c)}}let e=!1,t=this._$AL;try{e=this.shouldUpdate(t),e?(this.willUpdate(t),this._$EO?.forEach(n=>n.hostUpdate?.()),this.update(t)):this._$EM()}catch(n){throw e=!1,this._$EM(),n}e&&this._$AE(t)}willUpdate(e){}_$AE(e){this._$EO?.forEach(t=>t.hostUpdated?.()),this.hasUpdated||(this.hasUpdated=!0,this.firstUpdated(e)),this.updated(e)}_$EM(){this._$AL=new Map,this.isUpdatePending=!1}get updateComplete(){return this.getUpdateComplete()}getUpdateComplete(){return this._$ES}shouldUpdate(e){return!0}update(e){this._$Eq&&=this._$Eq.forEach(t=>this._$ET(t,this[t])),this._$EM()}updated(e){}firstUpdated(e){}};g.elementStyles=[],g.shadowRootOptions={mode:"open"},g[C("elementProperties")]=new Map,g[C("finalized")]=new Map,Be?.({ReactiveElement:g}),(z.reactiveElementVersions??=[]).push("2.1.2");var ee=globalThis,_e=s=>s,q=ee.trustedTypes,be=q?q.createPolicy("lit-html",{createHTML:s=>s}):void 0,Se="$lit$",b=`lit$${Math.random().toFixed(9).slice(2)}$`,xe="?"+b,Je=`<${xe}>`,v=document,O=()=>v.createComment(""),N=s=>s===null||typeof s!="object"&&typeof s!="function",te=Array.isArray,Qe=s=>te(s)||typeof s?.[Symbol.iterator]=="function",J=`[ 	
\f\r]`,k=/<(?:(!--|\/[^a-zA-Z])|(\/?[a-zA-Z][^>\s]*)|(\/?$))/g,ye=/-->/g,$e=/>/g,y=RegExp(`>|${J}(?:([^\\s"'>=/]+)(${J}*=${J}*(?:[^ 	
\f\r"'\`<>=]|("|')|))|$)`,"g"),ve=/'/g,we=/"/g,Ee=/^(?:script|style|textarea|title)$/i,ne=s=>(e,...t)=>({_$litType$:s,strings:e,values:t}),p=ne(1),ht=ne(2),pt=ne(3),w=Symbol.for("lit-noChange"),l=Symbol.for("lit-nothing"),Ae=new WeakMap,$=v.createTreeWalker(v,129);function Ce(s,e){if(!te(s)||!s.hasOwnProperty("raw"))throw Error("invalid template strings array");return be!==void 0?be.createHTML(e):e}var Ge=(s,e)=>{let t=s.length-1,n=[],i,o=e===2?"<svg>":e===3?"<math>":"",r=k;for(let c=0;c<t;c++){let a=s[c],d,h,u=-1,f=0;for(;f<a.length&&(r.lastIndex=f,h=r.exec(a),h!==null);)f=r.lastIndex,r===k?h[1]==="!--"?r=ye:h[1]!==void 0?r=$e:h[2]!==void 0?(Ee.test(h[2])&&(i=RegExp("</"+h[2],"g")),r=y):h[3]!==void 0&&(r=y):r===y?h[0]===">"?(r=i??k,u=-1):h[1]===void 0?u=-2:(u=r.lastIndex-h[2].length,d=h[1],r=h[3]===void 0?y:h[3]==='"'?we:ve):r===we||r===ve?r=y:r===ye||r===$e?r=k:(r=y,i=void 0);let _=r===y&&s[c+1].startsWith("/>")?" ":"";o+=r===k?a+Je:u>=0?(n.push(d),a.slice(0,u)+Se+a.slice(u)+b+_):a+b+(u===-2?c:_)}return[Ce(s,o+(s[t]||"<?>")+(e===2?"</svg>":e===3?"</math>":"")),n]},R=class s{constructor({strings:e,_$litType$:t},n){let i;this.parts=[];let o=0,r=0,c=e.length-1,a=this.parts,[d,h]=Ge(e,t);if(this.el=s.createElement(d,n),$.currentNode=this.el.content,t===2||t===3){let u=this.el.content.firstChild;u.replaceWith(...u.childNodes)}for(;(i=$.nextNode())!==null&&a.length<c;){if(i.nodeType===1){if(i.hasAttributes())for(let u of i.getAttributeNames())if(u.endsWith(Se)){let f=h[r++],_=i.getAttribute(u).split(b),j=/([.?@])?(.*)/.exec(f);a.push({type:1,index:o,name:j[2],strings:_,ctor:j[1]==="."?G:j[1]==="?"?Z:j[1]==="@"?Y:S}),i.removeAttribute(u)}else u.startsWith(b)&&(a.push({type:6,index:o}),i.removeAttribute(u));if(Ee.test(i.tagName)){let u=i.textContent.split(b),f=u.length-1;if(f>0){i.textContent=q?q.emptyScript:"";for(let _=0;_<f;_++)i.append(u[_],O()),$.nextNode(),a.push({type:2,index:++o});i.append(u[f],O())}}}else if(i.nodeType===8)if(i.data===xe)a.push({type:2,index:o});else{let u=-1;for(;(u=i.data.indexOf(b,u+1))!==-1;)a.push({type:7,index:o}),u+=b.length-1}o++}}static createElement(e,t){let n=v.createElement("template");return n.innerHTML=e,n}};function A(s,e,t=s,n){if(e===w)return e;let i=n!==void 0?t._$Co?.[n]:t._$Cl,o=N(e)?void 0:e._$litDirective$;return i?.constructor!==o&&(i?._$AO?.(!1),o===void 0?i=void 0:(i=new o(s),i._$AT(s,t,n)),n!==void 0?(t._$Co??=[])[n]=i:t._$Cl=i),i!==void 0&&(e=A(s,i._$AS(s,e.values),i,n)),e}var Q=class{constructor(e,t){this._$AV=[],this._$AN=void 0,this._$AD=e,this._$AM=t}get parentNode(){return this._$AM.parentNode}get _$AU(){return this._$AM._$AU}u(e){let{el:{content:t},parts:n}=this._$AD,i=(e?.creationScope??v).importNode(t,!0);$.currentNode=i;let o=$.nextNode(),r=0,c=0,a=n[0];for(;a!==void 0;){if(r===a.index){let d;a.type===2?d=new H(o,o.nextSibling,this,e):a.type===1?d=new a.ctor(o,a.name,a.strings,this,e):a.type===6&&(d=new X(o,this,e)),this._$AV.push(d),a=n[++c]}r!==a?.index&&(o=$.nextNode(),r++)}return $.currentNode=v,i}p(e){let t=0;for(let n of this._$AV)n!==void 0&&(n.strings!==void 0?(n._$AI(e,n,t),t+=n.strings.length-2):n._$AI(e[t])),t++}},H=class s{get _$AU(){return this._$AM?._$AU??this._$Cv}constructor(e,t,n,i){this.type=2,this._$AH=l,this._$AN=void 0,this._$AA=e,this._$AB=t,this._$AM=n,this.options=i,this._$Cv=i?.isConnected??!0}get parentNode(){let e=this._$AA.parentNode,t=this._$AM;return t!==void 0&&e?.nodeType===11&&(e=t.parentNode),e}get startNode(){return this._$AA}get endNode(){return this._$AB}_$AI(e,t=this){e=A(this,e,t),N(e)?e===l||e==null||e===""?(this._$AH!==l&&this._$AR(),this._$AH=l):e!==this._$AH&&e!==w&&this._(e):e._$litType$!==void 0?this.$(e):e.nodeType!==void 0?this.T(e):Qe(e)?this.k(e):this._(e)}O(e){return this._$AA.parentNode.insertBefore(e,this._$AB)}T(e){this._$AH!==e&&(this._$AR(),this._$AH=this.O(e))}_(e){this._$AH!==l&&N(this._$AH)?this._$AA.nextSibling.data=e:this.T(v.createTextNode(e)),this._$AH=e}$(e){let{values:t,_$litType$:n}=e,i=typeof n=="number"?this._$AC(e):(n.el===void 0&&(n.el=R.createElement(Ce(n.h,n.h[0]),this.options)),n);if(this._$AH?._$AD===i)this._$AH.p(t);else{let o=new Q(i,this),r=o.u(this.options);o.p(t),this.T(r),this._$AH=o}}_$AC(e){let t=Ae.get(e.strings);return t===void 0&&Ae.set(e.strings,t=new R(e)),t}k(e){te(this._$AH)||(this._$AH=[],this._$AR());let t=this._$AH,n,i=0;for(let o of e)i===t.length?t.push(n=new s(this.O(O()),this.O(O()),this,this.options)):n=t[i],n._$AI(o),i++;i<t.length&&(this._$AR(n&&n._$AB.nextSibling,i),t.length=i)}_$AR(e=this._$AA.nextSibling,t){for(this._$AP?.(!1,!0,t);e!==this._$AB;){let n=_e(e).nextSibling;_e(e).remove(),e=n}}setConnected(e){this._$AM===void 0&&(this._$Cv=e,this._$AP?.(e))}},S=class{get tagName(){return this.element.tagName}get _$AU(){return this._$AM._$AU}constructor(e,t,n,i,o){this.type=1,this._$AH=l,this._$AN=void 0,this.element=e,this.name=t,this._$AM=i,this.options=o,n.length>2||n[0]!==""||n[1]!==""?(this._$AH=Array(n.length-1).fill(new String),this.strings=n):this._$AH=l}_$AI(e,t=this,n,i){let o=this.strings,r=!1;if(o===void 0)e=A(this,e,t,0),r=!N(e)||e!==this._$AH&&e!==w,r&&(this._$AH=e);else{let c=e,a,d;for(e=o[0],a=0;a<o.length-1;a++)d=A(this,c[n+a],t,a),d===w&&(d=this._$AH[a]),r||=!N(d)||d!==this._$AH[a],d===l?e=l:e!==l&&(e+=(d??"")+o[a+1]),this._$AH[a]=d}r&&!i&&this.j(e)}j(e){e===l?this.element.removeAttribute(this.name):this.element.setAttribute(this.name,e??"")}},G=class extends S{constructor(){super(...arguments),this.type=3}j(e){this.element[this.name]=e===l?void 0:e}},Z=class extends S{constructor(){super(...arguments),this.type=4}j(e){this.element.toggleAttribute(this.name,!!e&&e!==l)}},Y=class extends S{constructor(e,t,n,i,o){super(e,t,n,i,o),this.type=5}_$AI(e,t=this){if((e=A(this,e,t,0)??l)===w)return;let n=this._$AH,i=e===l&&n!==l||e.capture!==n.capture||e.once!==n.once||e.passive!==n.passive,o=e!==l&&(n===l||i);i&&this.element.removeEventListener(this.name,this,n),o&&this.element.addEventListener(this.name,this,e),this._$AH=e}handleEvent(e){typeof this._$AH=="function"?this._$AH.call(this.options?.host??this.element,e):this._$AH.handleEvent(e)}},X=class{constructor(e,t,n){this.element=e,this.type=6,this._$AN=void 0,this._$AM=t,this.options=n}get _$AU(){return this._$AM._$AU}_$AI(e){A(this,e)}};var Ze=ee.litHtmlPolyfillSupport;Ze?.(R,H),(ee.litHtmlVersions??=[]).push("3.3.3");var ke=(s,e,t)=>{let n=t?.renderBefore??e,i=n._$litPart$;if(i===void 0){let o=t?.renderBefore??null;n._$litPart$=i=new H(e.insertBefore(O(),o),o,void 0,t??{})}return i._$AI(s),i};var se=globalThis,m=class extends g{constructor(){super(...arguments),this.renderOptions={host:this},this._$Do=void 0}createRenderRoot(){let e=super.createRenderRoot();return this.renderOptions.renderBefore??=e.firstChild,e}update(e){let t=this.render();this.hasUpdated||(this.renderOptions.isConnected=this.isConnected),super.update(e),this._$Do=ke(t,this.renderRoot,this.renderOptions)}connectedCallback(){super.connectedCallback(),this._$Do?.setConnected(!0)}disconnectedCallback(){super.disconnectedCallback(),this._$Do?.setConnected(!1)}render(){return w}};m._$litElement$=!0,m.finalized=!0,se.litElementHydrateSupport?.({LitElement:m});var Ye=se.litElementPolyfillSupport;Ye?.({LitElement:m});(se.litElementVersions??=[]).push("4.2.2");function Oe(s){let e=s?.locale?.language??s?.language;switch(s?.locale?.number_format){case"comma_decimal":return"en-US";case"decimal_comma":return"de-DE";case"space_comma":return"fr-FR";case"system":return;default:return e}}function I(s,e){return s?.locale?.number_format==="none"?String(e):new Intl.NumberFormat(Oe(s),{maximumFractionDigits:0}).format(e)}function Ne(s,e,t){let n=e<10?1:0;return`${s?.locale?.number_format==="none"?e.toFixed(n):new Intl.NumberFormat(Oe(s),{minimumFractionDigits:n,maximumFractionDigits:n}).format(e)}\xA0${t}`}function Re(s){if(s?.locale?.time_zone!=="local")return s?.config?.time_zone||void 0}function Xe(s){switch(s?.locale?.time_format){case"12":return!0;case"24":return!1;default:return}}function ie(s,e){let t=new Date(e);if(Number.isNaN(t.getTime()))return"";let n=s?.locale?.time_format==="system"?void 0:s?.locale?.language;return new Intl.DateTimeFormat(n??s?.language,{hour:"numeric",minute:"2-digit",hour12:Xe(s),timeZone:Re(s)}).format(t)}function He(s,e,t=new Date){let n=new Date(e);if(Number.isNaN(n.getTime()))return"";let i=Re(s),o=a=>new Intl.DateTimeFormat("en-CA",{timeZone:i}).format(a),r=ie(s,e);return o(n)===o(t)?r:`${new Intl.DateTimeFormat(s?.locale?.language??s?.language,{weekday:"short",timeZone:i}).format(n)} ${r}`}var Le={title:"M Room",no_shops:"No M Room shops found. Add the M Room integration first.",entity_missing:"Entity not found: {entity}",minutes:"min",shortest:"Shortest",shortest_barber:"Shortest queue: {name}",in_queue:"{count} in queue",in_service:"{count} being served",barbers:"{count} barbers",barbers_one:"1 barber",open_hours:"Open {opens}\u2013{closes}",closing_soon:"Closing soon, closes {closes}",queue_full:"Queue full",closed:"Closed",closed_today:"Closed today",closes_at:"closes {time}",opens_at:"Opens {time}",opens_in:"Opens in {count} min, at {time}",sign_closed:"Closed",sign_opening:"Soon",join:"Join the queue",unavailable:"No data","editor.entities":"Shops (wait time sensors, empty = all)","editor.title":"Title (optional)","editor.green_below":"Green below (min)","editor.yellow_below":"Yellow below (min)","editor.show_details":"Show queue details","editor.show_join":"Show join link","editor.show_shortest":"Mark the shortest queue","editor.show_distance":"Show distance","editor.show_barber":"Show the barber of the shortest queue","editor.sort":"Order","editor.sort.distance":"Nearest first","editor.sort.wait":"Shortest wait first","editor.sort.manual":"As listed","editor.language":"Language","editor.language.auto":"Same as Home Assistant","editor.language.fi":"Suomi","editor.language.en":"English",description:"M Room queues: wait times in colour, shortest queue marked, distance to each shop."},et={title:"M Room",no_shops:"M Room -liikkeit\xE4 ei l\xF6ytynyt. Lis\xE4\xE4 ensin M Room -integraatio.",entity_missing:"Entiteetti\xE4 ei l\xF6ydy: {entity}",minutes:"min",shortest:"Lyhin",shortest_barber:"Lyhin jono: {name}",in_queue:"{count} jonossa",in_service:"{count} palveltavana",barbers:"{count} parturia",barbers_one:"1 parturi",open_hours:"Auki {opens}\u2013{closes}",closing_soon:"Sulkeutuu pian, klo {closes}",queue_full:"Jono t\xE4ynn\xE4",closed:"Suljettu",closed_today:"T\xE4n\xE4\xE4n suljettu",closes_at:"sulkeutuu {time}",opens_at:"Aukeaa {time}",opens_in:"Aukeaa {count} min p\xE4\xE4st\xE4, klo {time}",sign_closed:"Kiinni",sign_opening:"Kohta",join:"Liity jonoon",unavailable:"Ei tietoja","editor.entities":"Liikkeet (odotusaika-anturit, tyhj\xE4 = kaikki)","editor.title":"Otsikko (valinnainen)","editor.green_below":"Vihre\xE4 alle (min)","editor.yellow_below":"Keltainen alle (min)","editor.show_details":"N\xE4yt\xE4 jonon tiedot","editor.show_join":"N\xE4yt\xE4 jonoon liittymisen linkki","editor.show_shortest":"Merkitse lyhin jono","editor.show_distance":"N\xE4yt\xE4 et\xE4isyys","editor.show_barber":"N\xE4yt\xE4 lyhimm\xE4n jonon parturi","editor.sort":"J\xE4rjestys","editor.sort.distance":"L\xE4hin ensin","editor.sort.wait":"Lyhin odotus ensin","editor.sort.manual":"Valitussa j\xE4rjestyksess\xE4","editor.language":"Kieli","editor.language.auto":"Sama kuin Home Assistantissa","editor.language.fi":"Suomi","editor.language.en":"English",description:"M Roomin jonot: odotusaika v\xE4rein, lyhin jono merkittyn\xE4 ja et\xE4isyys liikkeisiin."},tt={fi:et,en:Le};function L(s,e){return e==="fi"||e==="en"?e:(s?.locale?.language??s?.language??navigator.language??"en").toLowerCase().startsWith("fi")?"fi":"en"}function M(s){let e=tt[s];return(t,n)=>{let i=e[t]??Le[t]??t;for(let[o,r]of Object.entries(n??{}))i=i.replaceAll(`{${o}}`,String(r));return i}}var oe="mroom",T=s=>{if(!s)return null;let e=Number(s.state);return s.state===""||Number.isNaN(e)?null:e},U=s=>s&&!["unknown","unavailable",""].includes(s.state)?s.state:null;function Me(s){let t=Object.values(s.entities??{}).filter(n=>n.platform===oe&&n.translation_key==="wait_time").map(n=>n.entity_id);return t.length?t.sort():Object.keys(s.states).filter(n=>n.startsWith("sensor.m_room_")&&n.endsWith("_wait_time")).sort()}function nt(s,e){let t={},n=s.entities?.[e]?.device_id;if(n){for(let r of Object.values(s.entities??{}))r.device_id===n&&r.translation_key&&(t[r.translation_key]=s.states[r.entity_id]);return t}let i=e.replace(/^sensor\./,"").replace(/_wait_time$/,""),o={queue_state:`sensor.${i}_queue`,clients_in_queue:`sensor.${i}_in_queue`,clients_in_service:`sensor.${i}_being_served`,barbers:`sensor.${i}_barbers_working`,opens:`sensor.${i}_opens_today`,closes:`sensor.${i}_closes_today`,next_opening:`sensor.${i}_next_opening`,distance:`sensor.${i}_distance`,open:`binary_sensor.${i}_open`,closing_soon:`binary_sensor.${i}_closing_soon`};for(let[r,c]of Object.entries(o))t[r]=s.states[c];return t}function st(s,e,t){let n=s.entities?.[e]?.device_id,i=n?s.devices?.[n]:void 0;return(i?.name_by_user||i?.name||t?.attributes.shop||String(t?.attributes.friendly_name??e)).replace(/^M Room\s+/,"")}function Te(s,e){let t=s.states[e],n=nt(s,e),i=o=>U(o)===null?null:o.state==="on";return{entity:e,name:st(s,e,t),wait:T(t),queueState:U(n.queue_state),inQueue:T(n.clients_in_queue),inService:T(n.clients_in_service),barbers:T(n.barbers),open:i(n.open),closingSoon:i(n.closing_soon)===!0,opens:U(n.opens),closes:U(n.closes),nextOpening:U(n.next_opening)??t?.attributes.next_opening??null,joinUrl:t?.attributes.join_url??null,barber:t?.attributes.barber||null,distance:T(n.distance),distanceUnit:n.distance?.attributes.unit_of_measurement??"km",available:!!t&&t.state!=="unavailable"}}function Ue(s,e,t){return s===null?"none":s<e?"green":s<t?"yellow":"red"}var it=60;function re(s){return s.available&&s.open===!1}function V(s){return s.open!==!1&&s.queueState==="open"}function ae(s,e=new Date){return s.opens&&new Date(s.opens)>e?s.opens:s.nextOpening&&new Date(s.nextOpening)>e?s.nextOpening:null}function le(s,e=new Date){if(!re(s))return null;let t=ae(s,e);if(!t)return null;let n=Math.ceil((new Date(t).getTime()-e.getTime())/6e4);return n>0&&n<=it?n:null}function je(s){let e=s.filter(t=>t.wait!==null&&V(t));return e.length?(e.sort((t,n)=>t.wait-n.wait||(t.inQueue??0)-(n.inQueue??0)),e[0].entity):null}function Pe(s,e){if(e==="manual")return s;let t=n=>e==="distance"?n.distance:V(n)?n.wait:null;return s.map((n,i)=>({shop:n,index:i,value:t(n)})).sort((n,i)=>n.value===null||i.value===null?n.value===i.value?n.index-i.index:n.value===null?1:-1:n.value-i.value||n.index-i.index).map(n=>n.shop)}function F(s,e){let t=()=>{customElements.get(s)||customElements.define(s,e)};document.querySelector("home-assistant")&&!customElements.get("home-assistant")?customElements.whenDefined("home-assistant").then(t):t()}var De={green_below:20,yellow_below:60,show_details:!0,show_join:!0,show_shortest:!0,show_distance:!0,show_barber:!0,sort:"distance",language:"auto"};function ot(s){return[{name:"entities",selector:{entity:{multiple:!0,filter:[{integration:oe,domain:"sensor"}]}}},{name:"title",selector:{text:{}}},{type:"grid",name:"",schema:[{name:"green_below",selector:{number:{min:1,max:240,mode:"box",unit_of_measurement:"min"}}},{name:"yellow_below",selector:{number:{min:1,max:480,mode:"box",unit_of_measurement:"min"}}}]},{type:"grid",name:"",schema:[{name:"show_details",selector:{boolean:{}}},{name:"show_join",selector:{boolean:{}}},{name:"show_shortest",selector:{boolean:{}}},{name:"show_distance",selector:{boolean:{}}},{name:"show_barber",selector:{boolean:{}}}]},{name:"sort",selector:{select:{mode:"dropdown",options:["distance","wait","manual"].map(e=>({value:e,label:s(`editor.sort.${e}`)}))}}},{name:"language",selector:{select:{mode:"dropdown",options:["auto","fi","en"].map(e=>({value:e,label:s(`editor.language.${e}`)}))}}}]}var ce=class extends m{static{this.properties={hass:{attribute:!1},_config:{state:!0}}}setConfig(e){this._config=e}render(){if(!this.hass||!this._config)return l;let e=M(L(this.hass,this._config.language)),t={...De,...this._config};return p`
      <ha-form
        .hass=${this.hass}
        .data=${t}
        .schema=${ot(e)}
        .computeLabel=${n=>e(`editor.${n.name}`)}
        @value-changed=${this._valueChanged}
      ></ha-form>
    `}_valueChanged(e){e.stopPropagation();let t={...e.detail.value};for(let[i,o]of Object.entries(De))JSON.stringify(t[i])===JSON.stringify(o)&&delete t[i];t.title||delete t.title,Array.isArray(t.entities)&&!t.entities.length&&delete t.entities;let n={...t,type:this._config?.type??"custom:mroom-card"};this.dispatchEvent(new CustomEvent("config-changed",{detail:{config:n},bubbles:!0,composed:!0}))}static{this.styles=E`
    :host {
      display: block;
    }
  `}};F("mroom-card-editor",ce);var rt="1.4.1",at={green_below:20,yellow_below:60,show_details:!0,show_join:!0,show_shortest:!0,show_distance:!0,show_barber:!0,sort:"distance"},ue=class extends m{static{this.properties={hass:{attribute:!1},_config:{state:!0}}}static getConfigElement(){return document.createElement("mroom-card-editor")}static getStubConfig(){return{}}setConfig(e){if(!e)throw new Error("Invalid configuration");if(e.entities&&!Array.isArray(e.entities))throw new Error("entities must be a list of wait time sensors");for(let t of e.entities??[])if(typeof t!="string"||!t.startsWith("sensor."))throw new Error("entities must be M Room wait time sensors (sensor.*)");this._config={...e}}getCardSize(){return 1+this._entities().length*2}getGridOptions(){return{columns:6,min_columns:4,min_rows:2}}_entities(){return this.hass?this._config?.entities?.length?this._config.entities:Me(this.hass):[]}_option(e){return this._config?.[e]??at[e]}_moreInfo(e){this.dispatchEvent(new CustomEvent("hass-more-info",{detail:{entityId:e},bubbles:!0,composed:!0}))}render(){if(!this.hass||!this._config)return l;let e=M(L(this.hass,this._config.language)),t=this._entities(),n=this._config.title??e("title");if(!t.length)return p`<ha-card .header=${n}><div class="warning">${e("no_shops")}</div></ha-card>`;let i=Pe(t.map(r=>Te(this.hass,r)),this._option("sort")),o=this._option("show_shortest")&&i.length>1?je(i):null;return p`
      <ha-card .header=${n}>
        <div class="shops">
          ${i.map(r=>this._renderShop(r,r.entity===o,e))}
        </div>
      </ha-card>
    `}_status(e,t){let n=this.hass,i=o=>o?ie(n,o):"";if(!e.available)return t("unavailable");if(e.open&&e.queueState==="full")return e.closes?`${t("queue_full")} \xB7 ${t("closes_at",{time:i(e.closes)})}`:t("queue_full");if(e.open&&e.closingSoon&&e.closes)return t("closing_soon",{closes:i(e.closes)});if(e.open&&e.opens&&e.closes)return t("open_hours",{opens:i(e.opens),closes:i(e.closes)});if(e.open===!1){let o=ae(e),r=le(e);return o&&r!==null?t("opens_in",{count:I(n,r),time:i(o)}):o?t("opens_at",{time:He(n,o)}):e.opens||e.closes?t("closed"):t("closed_today")}return e.queueState==="full"?t("queue_full"):""}_details(e,t){let n=o=>I(this.hass,o),i=[];return e.inQueue!==null&&i.push(t("in_queue",{count:n(e.inQueue)})),e.inService!==null&&i.push(t("in_service",{count:n(e.inService)})),e.barbers&&i.push(e.barbers===1?t("barbers_one"):t("barbers",{count:n(e.barbers)})),i.join(" \xB7 ")}_renderShop(e,t,n){let i=re(e),o=i?"none":Ue(e.wait,this._option("green_below"),this._option("yellow_below")),c=this._option("show_details")&&e.open!==!1?this._details(e,n):"",a=this._option("show_join")&&e.joinUrl&&V(e);return p`
      <div
        class="shop ${o} ${i?"closed":""}"
        role="button"
        tabindex="0"
        @click=${()=>this._moreInfo(e.entity)}
        @keydown=${d=>{(d.key==="Enter"||d.key===" ")&&this._moreInfo(e.entity)}}
      >
        <div class="info">
          <div class="name">
            <span class="label">${e.name}</span>
            ${this._option("show_distance")&&e.distance!==null?p`<span class="distance"
                    >${Ne(this.hass,e.distance,e.distanceUnit)}</span
                  >`:l}
            ${t?p`<span class="badge">${n("shortest")}</span>`:l}
          </div>
          <div class="status">${this._status(e,n)}</div>
          ${t&&this._option("show_barber")&&e.barber?p`<div class="barber">${n("shortest_barber",{name:e.barber})}</div>`:l}
          ${c?p`<div class="details">${c}</div>`:l}
          ${a?p`<a
                  class="join"
                  href=${e.joinUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  @click=${d=>d.stopPropagation()}
                  >${n("join")}</a
                >`:l}
        </div>
        <div class="wait">
          ${i?this._closedSign(le(e)!==null,n):e.wait===null?p`<span class="value">–</span>`:p`<span class="value">${I(this.hass,e.wait)}</span
                    ><span class="unit">${n("minutes")}</span>`}
        </div>
      </div>
    `}_closedSign(e,t){return p`<div class="sign ${e?"soon":"night"}">
      <ha-icon icon=${e?"mdi:weather-sunset-up":"mdi:weather-night"}></ha-icon>
      <span class="sign-text">${t(e?"sign_opening":"sign_closed")}</span>
    </div>`}static{this.styles=E`
    :host {
      --mroom-green: var(--success-color, #43a047);
      --mroom-yellow: var(--warning-color, #ffa000);
      --mroom-red: var(--error-color, #db4437);
      --mroom-none: var(--disabled-text-color, #9e9e9e);
    }
    .shops {
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding: 0 16px 16px;
    }
    .shop {
      display: flex;
      align-items: center;
      gap: 12px;
      padding: 10px 12px;
      border-radius: var(--ha-card-border-radius, 12px);
      border-left: 6px solid var(--level);
      background: color-mix(in srgb, var(--level) 10%, transparent);
      cursor: pointer;
    }
    .shop:focus-visible {
      outline: 2px solid var(--primary-color);
    }
    .green {
      --level: var(--mroom-green);
    }
    .yellow {
      --level: var(--mroom-yellow);
    }
    .red {
      --level: var(--mroom-red);
    }
    .none {
      --level: var(--mroom-none);
    }
    .info {
      flex: 1;
      min-width: 0;
    }
    .name {
      font-weight: 600;
      font-size: 1.05em;
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }
    .distance {
      font-weight: 400;
      font-size: 0.85em;
      color: var(--secondary-text-color);
      white-space: nowrap;
    }
    .badge {
      font-size: 0.7em;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      padding: 1px 6px;
      border-radius: 8px;
      background: var(--level);
      color: var(--text-primary-color, #fff);
    }
    .barber {
      font-size: 0.9em;
      font-weight: 500;
      color: var(--primary-text-color);
    }
    .status,
    .details {
      color: var(--secondary-text-color);
      font-size: 0.9em;
    }
    .join {
      display: inline-block;
      margin-top: 4px;
      font-size: 0.9em;
      color: var(--primary-color);
      text-decoration: none;
    }
    .join:hover {
      text-decoration: underline;
    }
    .wait {
      text-align: right;
      color: var(--level);
      white-space: nowrap;
    }
    .value {
      font-size: 2.2em;
      font-weight: 700;
      line-height: 1;
    }
    .unit {
      margin-left: 2px;
      font-size: 0.9em;
      font-weight: 600;
    }
    .closed .name {
      color: var(--secondary-text-color);
    }
    .sign {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 2px;
      min-width: 56px;
    }
    .sign ha-icon {
      --mdc-icon-size: 32px;
    }
    .sign.soon ha-icon {
      color: var(--mroom-yellow);
    }
    .sign-text {
      font-size: 0.75em;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.04em;
    }
    .warning {
      padding: 0 16px 16px;
      color: var(--warning-color);
    }
  `}};F("mroom-card",ue);window.customCards=window.customCards??[];window.customCards.some(s=>s.type==="mroom-card")||window.customCards.push({type:"mroom-card",name:"M Room Card",description:M(L(void 0))("description"),preview:!0,documentationURL:"https://github.com/PilcQ/ha-mroom-card"});console.info(`%c M ROOM CARD %c ${rt} `,"color: white; background: #18181b; font-weight: 700;","color: #18181b; background: #22c55e; font-weight: 700;");export{rt as CARD_VERSION,at as DEFAULTS,ue as MroomCard};
