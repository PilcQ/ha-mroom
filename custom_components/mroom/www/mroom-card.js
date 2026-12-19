var P=globalThis,D=P.ShadowRoot&&(P.ShadyCSS===void 0||P.ShadyCSS.nativeShadow)&&"adoptedStyleSheets"in Document.prototype&&"replace"in CSSStyleSheet.prototype,I=Symbol(),re=new WeakMap,E=class{constructor(e,t,s){if(this._$cssResult$=!0,s!==I)throw Error("CSSResult is not constructable. Use `unsafeCSS` or `css` instead.");this.cssText=e,this.t=t}get styleSheet(){let e=this.o,t=this.t;if(D&&e===void 0){let s=t!==void 0&&t.length===1;s&&(e=re.get(t)),e===void 0&&((this.o=e=new CSSStyleSheet).replaceSync(this.cssText),s&&re.set(t,e))}return e}toString(){return this.cssText}},ae=i=>new E(typeof i=="string"?i:i+"",void 0,I),x=(i,...e)=>{let t=i.length===1?i[0]:e.reduce((s,n,o)=>s+(r=>{if(r._$cssResult$===!0)return r.cssText;if(typeof r=="number")return r;throw Error("Value passed to 'css' function must be a 'css' function result: "+r+". Use 'unsafeCSS' to pass non-literal values, but take care to ensure page security.")})(n)+i[o+1],i[0]);return new E(t,i,I)},le=(i,e)=>{if(D)i.adoptedStyleSheets=e.map(t=>t instanceof CSSStyleSheet?t:t.styleSheet);else for(let t of e){let s=document.createElement("style"),n=P.litNonce;n!==void 0&&s.setAttribute("nonce",n),s.textContent=t.cssText,i.appendChild(s)}},V=D?i=>i:i=>i instanceof CSSStyleSheet?(e=>{let t="";for(let s of e.cssRules)t+=s.cssText;return ae(t)})(i):i;var{is:Te,defineProperty:Me,getOwnPropertyDescriptor:je,getOwnPropertyNames:Pe,getOwnPropertySymbols:De,getPrototypeOf:ze}=Object,z=globalThis,ce=z.trustedTypes,qe=ce?ce.emptyScript:"",Ie=z.reactiveElementPolyfillSupport,C=(i,e)=>i,F={toAttribute(i,e){switch(e){case Boolean:i=i?qe:null;break;case Object:case Array:i=i==null?i:JSON.stringify(i)}return i},fromAttribute(i,e){let t=i;switch(e){case Boolean:t=i!==null;break;case Number:t=i===null?null:Number(i);break;case Object:case Array:try{t=JSON.parse(i)}catch{t=null}}return t}},de=(i,e)=>!Te(i,e),ue={attribute:!0,type:String,converter:F,reflect:!1,useDefault:!1,hasChanged:de};Symbol.metadata??=Symbol("metadata"),z.litPropertyMetadata??=new WeakMap;var _=class extends HTMLElement{static addInitializer(e){this._$Ei(),(this.l??=[]).push(e)}static get observedAttributes(){return this.finalize(),this._$Eh&&[...this._$Eh.keys()]}static createProperty(e,t=ue){if(t.state&&(t.attribute=!1),this._$Ei(),this.prototype.hasOwnProperty(e)&&((t=Object.create(t)).wrapped=!0),this.elementProperties.set(e,t),!t.noAccessor){let s=Symbol(),n=this.getPropertyDescriptor(e,s,t);n!==void 0&&Me(this.prototype,e,n)}}static getPropertyDescriptor(e,t,s){let{get:n,set:o}=je(this.prototype,e)??{get(){return this[t]},set(r){this[t]=r}};return{get:n,set(r){let c=n?.call(this);o?.call(this,r),this.requestUpdate(e,c,s)},configurable:!0,enumerable:!0}}static getPropertyOptions(e){return this.elementProperties.get(e)??ue}static _$Ei(){if(this.hasOwnProperty(C("elementProperties")))return;let e=ze(this);e.finalize(),e.l!==void 0&&(this.l=[...e.l]),this.elementProperties=new Map(e.elementProperties)}static finalize(){if(this.hasOwnProperty(C("finalized")))return;if(this.finalized=!0,this._$Ei(),this.hasOwnProperty(C("properties"))){let t=this.properties,s=[...Pe(t),...De(t)];for(let n of s)this.createProperty(n,t[n])}let e=this[Symbol.metadata];if(e!==null){let t=litPropertyMetadata.get(e);if(t!==void 0)for(let[s,n]of t)this.elementProperties.set(s,n)}this._$Eh=new Map;for(let[t,s]of this.elementProperties){let n=this._$Eu(t,s);n!==void 0&&this._$Eh.set(n,t)}this.elementStyles=this.finalizeStyles(this.styles)}static finalizeStyles(e){let t=[];if(Array.isArray(e)){let s=new Set(e.flat(1/0).reverse());for(let n of s)t.unshift(V(n))}else e!==void 0&&t.push(V(e));return t}static _$Eu(e,t){let s=t.attribute;return s===!1?void 0:typeof s=="string"?s:typeof e=="string"?e.toLowerCase():void 0}constructor(){super(),this._$Ep=void 0,this.isUpdatePending=!1,this.hasUpdated=!1,this._$Em=null,this._$Ev()}_$Ev(){this._$ES=new Promise(e=>this.enableUpdating=e),this._$AL=new Map,this._$E_(),this.requestUpdate(),this.constructor.l?.forEach(e=>e(this))}addController(e){(this._$EO??=new Set).add(e),this.renderRoot!==void 0&&this.isConnected&&e.hostConnected?.()}removeController(e){this._$EO?.delete(e)}_$E_(){let e=new Map,t=this.constructor.elementProperties;for(let s of t.keys())this.hasOwnProperty(s)&&(e.set(s,this[s]),delete this[s]);e.size>0&&(this._$Ep=e)}createRenderRoot(){let e=this.shadowRoot??this.attachShadow(this.constructor.shadowRootOptions);return le(e,this.constructor.elementStyles),e}connectedCallback(){this.renderRoot??=this.createRenderRoot(),this.enableUpdating(!0),this._$EO?.forEach(e=>e.hostConnected?.())}enableUpdating(e){}disconnectedCallback(){this._$EO?.forEach(e=>e.hostDisconnected?.())}attributeChangedCallback(e,t,s){this._$AK(e,s)}_$ET(e,t){let s=this.constructor.elementProperties.get(e),n=this.constructor._$Eu(e,s);if(n!==void 0&&s.reflect===!0){let o=(s.converter?.toAttribute!==void 0?s.converter:F).toAttribute(t,s.type);this._$Em=e,o==null?this.removeAttribute(n):this.setAttribute(n,o),this._$Em=null}}_$AK(e,t){let s=this.constructor,n=s._$Eh.get(e);if(n!==void 0&&this._$Em!==n){let o=s.getPropertyOptions(n),r=typeof o.converter=="function"?{fromAttribute:o.converter}:o.converter?.fromAttribute!==void 0?o.converter:F;this._$Em=n;let c=r.fromAttribute(t,o.type);this[n]=c??this._$Ej?.get(n)??c,this._$Em=null}}requestUpdate(e,t,s,n=!1,o){if(e!==void 0){let r=this.constructor;if(n===!1&&(o=this[e]),s??=r.getPropertyOptions(e),!((s.hasChanged??de)(o,t)||s.useDefault&&s.reflect&&o===this._$Ej?.get(e)&&!this.hasAttribute(r._$Eu(e,s))))return;this.C(e,t,s)}this.isUpdatePending===!1&&(this._$ES=this._$EP())}C(e,t,{useDefault:s,reflect:n,wrapped:o},r){s&&!(this._$Ej??=new Map).has(e)&&(this._$Ej.set(e,r??t??this[e]),o!==!0||r!==void 0)||(this._$AL.has(e)||(this.hasUpdated||s||(t=void 0),this._$AL.set(e,t)),n===!0&&this._$Em!==e&&(this._$Eq??=new Set).add(e))}async _$EP(){this.isUpdatePending=!0;try{await this._$ES}catch(t){Promise.reject(t)}let e=this.scheduleUpdate();return e!=null&&await e,!this.isUpdatePending}scheduleUpdate(){return this.performUpdate()}performUpdate(){if(!this.isUpdatePending)return;if(!this.hasUpdated){if(this.renderRoot??=this.createRenderRoot(),this._$Ep){for(let[n,o]of this._$Ep)this[n]=o;this._$Ep=void 0}let s=this.constructor.elementProperties;if(s.size>0)for(let[n,o]of s){let{wrapped:r}=o,c=this[n];r!==!0||this._$AL.has(n)||c===void 0||this.C(n,void 0,o,c)}}let e=!1,t=this._$AL;try{e=this.shouldUpdate(t),e?(this.willUpdate(t),this._$EO?.forEach(s=>s.hostUpdate?.()),this.update(t)):this._$EM()}catch(s){throw e=!1,this._$EM(),s}e&&this._$AE(t)}willUpdate(e){}_$AE(e){this._$EO?.forEach(t=>t.hostUpdated?.()),this.hasUpdated||(this.hasUpdated=!0,this.firstUpdated(e)),this.updated(e)}_$EM(){this._$AL=new Map,this.isUpdatePending=!1}get updateComplete(){return this.getUpdateComplete()}getUpdateComplete(){return this._$ES}shouldUpdate(e){return!0}update(e){this._$Eq&&=this._$Eq.forEach(t=>this._$ET(t,this[t])),this._$EM()}updated(e){}firstUpdated(e){}};_.elementStyles=[],_.shadowRootOptions={mode:"open"},_[C("elementProperties")]=new Map,_[C("finalized")]=new Map,Ie?.({ReactiveElement:_}),(z.reactiveElementVersions??=[]).push("2.1.2");var G=globalThis,he=i=>i,q=G.trustedTypes,pe=q?q.createPolicy("lit-html",{createHTML:i=>i}):void 0,$e="$lit$",y=`lit$${Math.random().toFixed(9).slice(2)}$`,ve="?"+y,Ve=`<${ve}>`,b=document,N=()=>b.createComment(""),R=i=>i===null||typeof i!="object"&&typeof i!="function",Y=Array.isArray,Fe=i=>Y(i)||typeof i?.[Symbol.iterator]=="function",K=`[ 	
\f\r]`,k=/<(?:(!--|\/[^a-zA-Z])|(\/?[a-zA-Z][^>\s]*)|(\/?$))/g,me=/-->/g,fe=/>/g,$=RegExp(`>|${K}(?:([^\\s"'>=/]+)(${K}*=${K}*(?:[^ 	
\f\r"'\`<>=]|("|')|))|$)`,"g"),_e=/'/g,ge=/"/g,be=/^(?:script|style|textarea|title)$/i,X=i=>(e,...t)=>({_$litType$:i,strings:e,values:t}),p=X(1),rt=X(2),at=X(3),w=Symbol.for("lit-noChange"),l=Symbol.for("lit-nothing"),ye=new WeakMap,v=b.createTreeWalker(b,129);function we(i,e){if(!Y(i)||!i.hasOwnProperty("raw"))throw Error("invalid template strings array");return pe!==void 0?pe.createHTML(e):e}var Ke=(i,e)=>{let t=i.length-1,s=[],n,o=e===2?"<svg>":e===3?"<math>":"",r=k;for(let c=0;c<t;c++){let a=i[c],d,h,u=-1,f=0;for(;f<a.length&&(r.lastIndex=f,h=r.exec(a),h!==null);)f=r.lastIndex,r===k?h[1]==="!--"?r=me:h[1]!==void 0?r=fe:h[2]!==void 0?(be.test(h[2])&&(n=RegExp("</"+h[2],"g")),r=$):h[3]!==void 0&&(r=$):r===$?h[0]===">"?(r=n??k,u=-1):h[1]===void 0?u=-2:(u=r.lastIndex-h[2].length,d=h[1],r=h[3]===void 0?$:h[3]==='"'?ge:_e):r===ge||r===_e?r=$:r===me||r===fe?r=k:(r=$,n=void 0);let g=r===$&&i[c+1].startsWith("/>")?" ":"";o+=r===k?a+Ve:u>=0?(s.push(d),a.slice(0,u)+$e+a.slice(u)+y+g):a+y+(u===-2?c:g)}return[we(i,o+(i[t]||"<?>")+(e===2?"</svg>":e===3?"</math>":"")),s]},O=class i{constructor({strings:e,_$litType$:t},s){let n;this.parts=[];let o=0,r=0,c=e.length-1,a=this.parts,[d,h]=Ke(e,t);if(this.el=i.createElement(d,s),v.currentNode=this.el.content,t===2||t===3){let u=this.el.content.firstChild;u.replaceWith(...u.childNodes)}for(;(n=v.nextNode())!==null&&a.length<c;){if(n.nodeType===1){if(n.hasAttributes())for(let u of n.getAttributeNames())if(u.endsWith($e)){let f=h[r++],g=n.getAttribute(u).split(y),j=/([.?@])?(.*)/.exec(f);a.push({type:1,index:o,name:j[2],strings:g,ctor:j[1]==="."?B:j[1]==="?"?J:j[1]==="@"?Q:S}),n.removeAttribute(u)}else u.startsWith(y)&&(a.push({type:6,index:o}),n.removeAttribute(u));if(be.test(n.tagName)){let u=n.textContent.split(y),f=u.length-1;if(f>0){n.textContent=q?q.emptyScript:"";for(let g=0;g<f;g++)n.append(u[g],N()),v.nextNode(),a.push({type:2,index:++o});n.append(u[f],N())}}}else if(n.nodeType===8)if(n.data===ve)a.push({type:2,index:o});else{let u=-1;for(;(u=n.data.indexOf(y,u+1))!==-1;)a.push({type:7,index:o}),u+=y.length-1}o++}}static createElement(e,t){let s=b.createElement("template");return s.innerHTML=e,s}};function A(i,e,t=i,s){if(e===w)return e;let n=s!==void 0?t._$Co?.[s]:t._$Cl,o=R(e)?void 0:e._$litDirective$;return n?.constructor!==o&&(n?._$AO?.(!1),o===void 0?n=void 0:(n=new o(i),n._$AT(i,t,s)),s!==void 0?(t._$Co??=[])[s]=n:t._$Cl=n),n!==void 0&&(e=A(i,n._$AS(i,e.values),n,s)),e}var W=class{constructor(e,t){this._$AV=[],this._$AN=void 0,this._$AD=e,this._$AM=t}get parentNode(){return this._$AM.parentNode}get _$AU(){return this._$AM._$AU}u(e){let{el:{content:t},parts:s}=this._$AD,n=(e?.creationScope??b).importNode(t,!0);v.currentNode=n;let o=v.nextNode(),r=0,c=0,a=s[0];for(;a!==void 0;){if(r===a.index){let d;a.type===2?d=new H(o,o.nextSibling,this,e):a.type===1?d=new a.ctor(o,a.name,a.strings,this,e):a.type===6&&(d=new Z(o,this,e)),this._$AV.push(d),a=s[++c]}r!==a?.index&&(o=v.nextNode(),r++)}return v.currentNode=b,n}p(e){let t=0;for(let s of this._$AV)s!==void 0&&(s.strings!==void 0?(s._$AI(e,s,t),t+=s.strings.length-2):s._$AI(e[t])),t++}},H=class i{get _$AU(){return this._$AM?._$AU??this._$Cv}constructor(e,t,s,n){this.type=2,this._$AH=l,this._$AN=void 0,this._$AA=e,this._$AB=t,this._$AM=s,this.options=n,this._$Cv=n?.isConnected??!0}get parentNode(){let e=this._$AA.parentNode,t=this._$AM;return t!==void 0&&e?.nodeType===11&&(e=t.parentNode),e}get startNode(){return this._$AA}get endNode(){return this._$AB}_$AI(e,t=this){e=A(this,e,t),R(e)?e===l||e==null||e===""?(this._$AH!==l&&this._$AR(),this._$AH=l):e!==this._$AH&&e!==w&&this._(e):e._$litType$!==void 0?this.$(e):e.nodeType!==void 0?this.T(e):Fe(e)?this.k(e):this._(e)}O(e){return this._$AA.parentNode.insertBefore(e,this._$AB)}T(e){this._$AH!==e&&(this._$AR(),this._$AH=this.O(e))}_(e){this._$AH!==l&&R(this._$AH)?this._$AA.nextSibling.data=e:this.T(b.createTextNode(e)),this._$AH=e}$(e){let{values:t,_$litType$:s}=e,n=typeof s=="number"?this._$AC(e):(s.el===void 0&&(s.el=O.createElement(we(s.h,s.h[0]),this.options)),s);if(this._$AH?._$AD===n)this._$AH.p(t);else{let o=new W(n,this),r=o.u(this.options);o.p(t),this.T(r),this._$AH=o}}_$AC(e){let t=ye.get(e.strings);return t===void 0&&ye.set(e.strings,t=new O(e)),t}k(e){Y(this._$AH)||(this._$AH=[],this._$AR());let t=this._$AH,s,n=0;for(let o of e)n===t.length?t.push(s=new i(this.O(N()),this.O(N()),this,this.options)):s=t[n],s._$AI(o),n++;n<t.length&&(this._$AR(s&&s._$AB.nextSibling,n),t.length=n)}_$AR(e=this._$AA.nextSibling,t){for(this._$AP?.(!1,!0,t);e!==this._$AB;){let s=he(e).nextSibling;he(e).remove(),e=s}}setConnected(e){this._$AM===void 0&&(this._$Cv=e,this._$AP?.(e))}},S=class{get tagName(){return this.element.tagName}get _$AU(){return this._$AM._$AU}constructor(e,t,s,n,o){this.type=1,this._$AH=l,this._$AN=void 0,this.element=e,this.name=t,this._$AM=n,this.options=o,s.length>2||s[0]!==""||s[1]!==""?(this._$AH=Array(s.length-1).fill(new String),this.strings=s):this._$AH=l}_$AI(e,t=this,s,n){let o=this.strings,r=!1;if(o===void 0)e=A(this,e,t,0),r=!R(e)||e!==this._$AH&&e!==w,r&&(this._$AH=e);else{let c=e,a,d;for(e=o[0],a=0;a<o.length-1;a++)d=A(this,c[s+a],t,a),d===w&&(d=this._$AH[a]),r||=!R(d)||d!==this._$AH[a],d===l?e=l:e!==l&&(e+=(d??"")+o[a+1]),this._$AH[a]=d}r&&!n&&this.j(e)}j(e){e===l?this.element.removeAttribute(this.name):this.element.setAttribute(this.name,e??"")}},B=class extends S{constructor(){super(...arguments),this.type=3}j(e){this.element[this.name]=e===l?void 0:e}},J=class extends S{constructor(){super(...arguments),this.type=4}j(e){this.element.toggleAttribute(this.name,!!e&&e!==l)}},Q=class extends S{constructor(e,t,s,n,o){super(e,t,s,n,o),this.type=5}_$AI(e,t=this){if((e=A(this,e,t,0)??l)===w)return;let s=this._$AH,n=e===l&&s!==l||e.capture!==s.capture||e.once!==s.once||e.passive!==s.passive,o=e!==l&&(s===l||n);n&&this.element.removeEventListener(this.name,this,s),o&&this.element.addEventListener(this.name,this,e),this._$AH=e}handleEvent(e){typeof this._$AH=="function"?this._$AH.call(this.options?.host??this.element,e):this._$AH.handleEvent(e)}},Z=class{constructor(e,t,s){this.element=e,this.type=6,this._$AN=void 0,this._$AM=t,this.options=s}get _$AU(){return this._$AM._$AU}_$AI(e){A(this,e)}};var We=G.litHtmlPolyfillSupport;We?.(O,H),(G.litHtmlVersions??=[]).push("3.3.3");var Ae=(i,e,t)=>{let s=t?.renderBefore??e,n=s._$litPart$;if(n===void 0){let o=t?.renderBefore??null;s._$litPart$=n=new H(e.insertBefore(N(),o),o,void 0,t??{})}return n._$AI(i),n};var ee=globalThis,m=class extends _{constructor(){super(...arguments),this.renderOptions={host:this},this._$Do=void 0}createRenderRoot(){let e=super.createRenderRoot();return this.renderOptions.renderBefore??=e.firstChild,e}update(e){let t=this.render();this.hasUpdated||(this.renderOptions.isConnected=this.isConnected),super.update(e),this._$Do=Ae(t,this.renderRoot,this.renderOptions)}connectedCallback(){super.connectedCallback(),this._$Do?.setConnected(!0)}disconnectedCallback(){super.disconnectedCallback(),this._$Do?.setConnected(!1)}render(){return w}};m._$litElement$=!0,m.finalized=!0,ee.litElementHydrateSupport?.({LitElement:m});var Be=ee.litElementPolyfillSupport;Be?.({LitElement:m});(ee.litElementVersions??=[]).push("4.2.2");function Se(i){let e=i?.locale?.language??i?.language;switch(i?.locale?.number_format){case"comma_decimal":return"en-US";case"decimal_comma":return"de-DE";case"space_comma":return"fr-FR";case"system":return;default:return e}}function te(i,e){return i?.locale?.number_format==="none"?String(e):new Intl.NumberFormat(Se(i),{maximumFractionDigits:0}).format(e)}function Ee(i,e,t){let s=e<10?1:0;return`${i?.locale?.number_format==="none"?e.toFixed(s):new Intl.NumberFormat(Se(i),{minimumFractionDigits:s,maximumFractionDigits:s}).format(e)}\xA0${t}`}function xe(i){if(i?.locale?.time_zone!=="local")return i?.config?.time_zone||void 0}function Je(i){switch(i?.locale?.time_format){case"12":return!0;case"24":return!1;default:return}}function se(i,e){let t=new Date(e);if(Number.isNaN(t.getTime()))return"";let s=i?.locale?.time_format==="system"?void 0:i?.locale?.language;return new Intl.DateTimeFormat(s??i?.language,{hour:"numeric",minute:"2-digit",hour12:Je(i),timeZone:xe(i)}).format(t)}function Ce(i,e,t=new Date){let s=new Date(e);if(Number.isNaN(s.getTime()))return"";let n=xe(i),o=a=>new Intl.DateTimeFormat("en-CA",{timeZone:n}).format(a),r=se(i,e);return o(s)===o(t)?r:`${new Intl.DateTimeFormat(i?.locale?.language??i?.language,{weekday:"short",timeZone:n}).format(s)} ${r}`}var ke={title:"M Room",no_shops:"No M Room shops found. Add the M Room integration first.",entity_missing:"Entity not found: {entity}",minutes:"min",shortest:"Shortest",in_queue:"{count} in queue",in_service:"{count} being served",barbers:"{count} barbers",barbers_one:"1 barber",open_hours:"Open {opens}\u2013{closes}",closing_soon:"Closing soon, closes {closes}",queue_full:"Queue full",closed:"Closed",closed_today:"Closed today",closes_at:"closes {time}",opens_at:"Opens {time}",join:"Join the queue",unavailable:"No data","editor.entities":"Shops (wait time sensors, empty = all)","editor.title":"Title (optional)","editor.green_below":"Green below (min)","editor.yellow_below":"Yellow below (min)","editor.show_details":"Show queue details","editor.show_join":"Show join link","editor.show_shortest":"Mark the shortest queue","editor.show_distance":"Show distance","editor.sort":"Order","editor.sort.distance":"Nearest first","editor.sort.wait":"Shortest wait first","editor.sort.manual":"As listed","editor.language":"Language","editor.language.auto":"Same as Home Assistant","editor.language.fi":"Suomi","editor.language.en":"English",description:"M Room queues: wait times in colour, shortest queue marked, distance to each shop."},Qe={title:"M Room",no_shops:"M Room -liikkeit\xE4 ei l\xF6ytynyt. Lis\xE4\xE4 ensin M Room -integraatio.",entity_missing:"Entiteetti\xE4 ei l\xF6ydy: {entity}",minutes:"min",shortest:"Lyhin",in_queue:"{count} jonossa",in_service:"{count} palveltavana",barbers:"{count} parturia",barbers_one:"1 parturi",open_hours:"Auki {opens}\u2013{closes}",closing_soon:"Sulkeutuu pian, klo {closes}",queue_full:"Jono t\xE4ynn\xE4",closed:"Suljettu",closed_today:"T\xE4n\xE4\xE4n suljettu",closes_at:"sulkeutuu {time}",opens_at:"Aukeaa {time}",join:"Liity jonoon",unavailable:"Ei tietoja","editor.entities":"Liikkeet (odotusaika-anturit, tyhj\xE4 = kaikki)","editor.title":"Otsikko (valinnainen)","editor.green_below":"Vihre\xE4 alle (min)","editor.yellow_below":"Keltainen alle (min)","editor.show_details":"N\xE4yt\xE4 jonon tiedot","editor.show_join":"N\xE4yt\xE4 jonoon liittymisen linkki","editor.show_shortest":"Merkitse lyhin jono","editor.show_distance":"N\xE4yt\xE4 et\xE4isyys","editor.sort":"J\xE4rjestys","editor.sort.distance":"L\xE4hin ensin","editor.sort.wait":"Lyhin odotus ensin","editor.sort.manual":"Valitussa j\xE4rjestyksess\xE4","editor.language":"Kieli","editor.language.auto":"Sama kuin Home Assistantissa","editor.language.fi":"Suomi","editor.language.en":"English",description:"M Roomin jonot: odotusaika v\xE4rein, lyhin jono merkittyn\xE4 ja et\xE4isyys liikkeisiin."},Ze={fi:Qe,en:ke};function L(i,e){return e==="fi"||e==="en"?e:(i?.locale?.language??i?.language??navigator.language??"en").toLowerCase().startsWith("fi")?"fi":"en"}function U(i){let e=Ze[i];return(t,s)=>{let n=e[t]??ke[t]??t;for(let[o,r]of Object.entries(s??{}))n=n.replaceAll(`{${o}}`,String(r));return n}}var ne="mroom",T=i=>{if(!i)return null;let e=Number(i.state);return i.state===""||Number.isNaN(e)?null:e},M=i=>i&&!["unknown","unavailable",""].includes(i.state)?i.state:null;function Ne(i){let t=Object.values(i.entities??{}).filter(s=>s.platform===ne&&s.translation_key==="wait_time").map(s=>s.entity_id);return t.length?t.sort():Object.keys(i.states).filter(s=>s.startsWith("sensor.m_room_")&&s.endsWith("_wait_time")).sort()}function Ge(i,e){let t={},s=i.entities?.[e]?.device_id;if(s){for(let r of Object.values(i.entities??{}))r.device_id===s&&r.translation_key&&(t[r.translation_key]=i.states[r.entity_id]);return t}let n=e.replace(/^sensor\./,"").replace(/_wait_time$/,""),o={queue_state:`sensor.${n}_queue`,clients_in_queue:`sensor.${n}_in_queue`,clients_in_service:`sensor.${n}_being_served`,barbers:`sensor.${n}_barbers_working`,opens:`sensor.${n}_opens_today`,closes:`sensor.${n}_closes_today`,next_opening:`sensor.${n}_next_opening`,distance:`sensor.${n}_distance`,open:`binary_sensor.${n}_open`,closing_soon:`binary_sensor.${n}_closing_soon`};for(let[r,c]of Object.entries(o))t[r]=i.states[c];return t}function Ye(i,e,t){let s=i.entities?.[e]?.device_id,n=s?i.devices?.[s]:void 0;return(n?.name_by_user||n?.name||t?.attributes.shop||String(t?.attributes.friendly_name??e)).replace(/^M Room\s+/,"")}function Re(i,e){let t=i.states[e],s=Ge(i,e),n=o=>M(o)===null?null:o.state==="on";return{entity:e,name:Ye(i,e,t),wait:T(t),queueState:M(s.queue_state),inQueue:T(s.clients_in_queue),inService:T(s.clients_in_service),barbers:T(s.barbers),open:n(s.open),closingSoon:n(s.closing_soon)===!0,opens:M(s.opens),closes:M(s.closes),nextOpening:M(s.next_opening)??t?.attributes.next_opening??null,joinUrl:t?.attributes.join_url??null,distance:T(s.distance),distanceUnit:s.distance?.attributes.unit_of_measurement??"km",available:!!t&&t.state!=="unavailable"}}function Oe(i,e,t){return i===null?"none":i<e?"green":i<t?"yellow":"red"}function He(i){let e=i.filter(t=>t.wait!==null&&t.queueState==="open");return e.length?(e.sort((t,s)=>t.wait-s.wait||(t.inQueue??0)-(s.inQueue??0)),e[0].entity):null}function Le(i,e){if(e==="manual")return i;let t=s=>e==="distance"?s.distance:s.queueState==="open"?s.wait:null;return i.map((s,n)=>({shop:s,index:n,value:t(s)})).sort((s,n)=>s.value===null||n.value===null?s.value===n.value?s.index-n.index:s.value===null?1:-1:s.value-n.value||s.index-n.index).map(s=>s.shop)}var Ue={green_below:20,yellow_below:60,show_details:!0,show_join:!0,show_shortest:!0,show_distance:!0,sort:"distance",language:"auto"};function Xe(i){return[{name:"entities",selector:{entity:{multiple:!0,filter:[{integration:ne,domain:"sensor"}]}}},{name:"title",selector:{text:{}}},{type:"grid",name:"",schema:[{name:"green_below",selector:{number:{min:1,max:240,mode:"box",unit_of_measurement:"min"}}},{name:"yellow_below",selector:{number:{min:1,max:480,mode:"box",unit_of_measurement:"min"}}}]},{type:"grid",name:"",schema:[{name:"show_details",selector:{boolean:{}}},{name:"show_join",selector:{boolean:{}}},{name:"show_shortest",selector:{boolean:{}}},{name:"show_distance",selector:{boolean:{}}}]},{name:"sort",selector:{select:{mode:"dropdown",options:["distance","wait","manual"].map(e=>({value:e,label:i(`editor.sort.${e}`)}))}}},{name:"language",selector:{select:{mode:"dropdown",options:["auto","fi","en"].map(e=>({value:e,label:i(`editor.language.${e}`)}))}}}]}var ie=class extends m{static{this.properties={hass:{attribute:!1},_config:{state:!0}}}setConfig(e){this._config=e}render(){if(!this.hass||!this._config)return l;let e=U(L(this.hass,this._config.language)),t={...Ue,...this._config};return p`
      <ha-form
        .hass=${this.hass}
        .data=${t}
        .schema=${Xe(e)}
        .computeLabel=${s=>e(`editor.${s.name}`)}
        @value-changed=${this._valueChanged}
      ></ha-form>
    `}_valueChanged(e){e.stopPropagation();let t={...e.detail.value};for(let[n,o]of Object.entries(Ue))JSON.stringify(t[n])===JSON.stringify(o)&&delete t[n];t.title||delete t.title,Array.isArray(t.entities)&&!t.entities.length&&delete t.entities;let s={...t,type:this._config?.type??"custom:mroom-card"};this.dispatchEvent(new CustomEvent("config-changed",{detail:{config:s},bubbles:!0,composed:!0}))}static{this.styles=x`
    :host {
      display: block;
    }
  `}};customElements.get("mroom-card-editor")||customElements.define("mroom-card-editor",ie);var et="1.2.0",tt={green_below:20,yellow_below:60,show_details:!0,show_join:!0,show_shortest:!0,show_distance:!0,sort:"distance"},oe=class extends m{static{this.properties={hass:{attribute:!1},_config:{state:!0}}}static getConfigElement(){return document.createElement("mroom-card-editor")}static getStubConfig(){return{}}setConfig(e){if(!e)throw new Error("Invalid configuration");if(e.entities&&!Array.isArray(e.entities))throw new Error("entities must be a list of wait time sensors");for(let t of e.entities??[])if(typeof t!="string"||!t.startsWith("sensor."))throw new Error("entities must be M Room wait time sensors (sensor.*)");this._config={...e}}getCardSize(){return 1+this._entities().length*2}getGridOptions(){return{columns:6,min_columns:4,min_rows:2}}_entities(){return this.hass?this._config?.entities?.length?this._config.entities:Ne(this.hass):[]}_option(e){return this._config?.[e]??tt[e]}_moreInfo(e){this.dispatchEvent(new CustomEvent("hass-more-info",{detail:{entityId:e},bubbles:!0,composed:!0}))}render(){if(!this.hass||!this._config)return l;let e=U(L(this.hass,this._config.language)),t=this._entities(),s=this._config.title??e("title");if(!t.length)return p`<ha-card .header=${s}><div class="warning">${e("no_shops")}</div></ha-card>`;let n=Le(t.map(r=>Re(this.hass,r)),this._option("sort")),o=this._option("show_shortest")&&n.length>1?He(n):null;return p`
      <ha-card .header=${s}>
        <div class="shops">
          ${n.map(r=>this._renderShop(r,r.entity===o,e))}
        </div>
      </ha-card>
    `}_status(e,t){let s=this.hass,n=o=>o?se(s,o):"";if(!e.available)return t("unavailable");if(e.open&&e.queueState==="full")return e.closes?`${t("queue_full")} \xB7 ${t("closes_at",{time:n(e.closes)})}`:t("queue_full");if(e.open&&e.closingSoon&&e.closes)return t("closing_soon",{closes:n(e.closes)});if(e.open&&e.opens&&e.closes)return t("open_hours",{opens:n(e.opens),closes:n(e.closes)});if(e.open===!1){let o=e.opens&&new Date(e.opens)>new Date?e.opens:e.nextOpening;return o?t("opens_at",{time:Ce(s,o)}):e.opens||e.closes?t("closed"):t("closed_today")}return e.queueState==="full"?t("queue_full"):""}_details(e,t){let s=o=>te(this.hass,o),n=[];return e.inQueue!==null&&n.push(t("in_queue",{count:s(e.inQueue)})),e.inService!==null&&n.push(t("in_service",{count:s(e.inService)})),e.barbers&&n.push(e.barbers===1?t("barbers_one"):t("barbers",{count:s(e.barbers)})),n.join(" \xB7 ")}_renderShop(e,t,s){let n=Oe(e.wait,this._option("green_below"),this._option("yellow_below")),r=this._option("show_details")&&e.open!==!1?this._details(e,s):"",c=this._option("show_join")&&e.joinUrl&&e.queueState==="open";return p`
      <div
        class="shop ${n}"
        role="button"
        tabindex="0"
        @click=${()=>this._moreInfo(e.entity)}
        @keydown=${a=>{(a.key==="Enter"||a.key===" ")&&this._moreInfo(e.entity)}}
      >
        <div class="info">
          <div class="name">
            <span class="label">${e.name}</span>
            ${this._option("show_distance")&&e.distance!==null?p`<span class="distance"
                    >${Ee(this.hass,e.distance,e.distanceUnit)}</span
                  >`:l}
            ${t?p`<span class="badge">${s("shortest")}</span>`:l}
          </div>
          <div class="status">${this._status(e,s)}</div>
          ${r?p`<div class="details">${r}</div>`:l}
          ${c?p`<a
                  class="join"
                  href=${e.joinUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  @click=${a=>a.stopPropagation()}
                  >${s("join")}</a
                >`:l}
        </div>
        <div class="wait">
          ${e.wait===null?p`<span class="value">–</span>`:p`<span class="value">${te(this.hass,e.wait)}</span
                  ><span class="unit">${s("minutes")}</span>`}
        </div>
      </div>
    `}static{this.styles=x`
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
    .warning {
      padding: 0 16px 16px;
      color: var(--warning-color);
    }
  `}};customElements.get("mroom-card")||customElements.define("mroom-card",oe);window.customCards=window.customCards??[];window.customCards.some(i=>i.type==="mroom-card")||window.customCards.push({type:"mroom-card",name:"M Room Card",description:U(L(void 0))("description"),preview:!0,documentationURL:"https://github.com/PilcQ/ha-mroom-card"});console.info(`%c M ROOM CARD %c ${et} `,"color: white; background: #18181b; font-weight: 700;","color: #18181b; background: #22c55e; font-weight: 700;");export{et as CARD_VERSION,tt as DEFAULTS,oe as MroomCard};
