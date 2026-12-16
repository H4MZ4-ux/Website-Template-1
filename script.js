document.getElementById("year").textContent=new Date().getFullYear();
const menu=document.getElementById("menu"),nav=document.querySelector(".nav nav");
menu?.addEventListener("click",()=>{const open=nav.classList.toggle("open");menu.setAttribute("aria-expanded",String(open));});
nav?.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>{nav.classList.remove("open");menu?.setAttribute("aria-expanded","false");}));

const button=document.querySelector(".checkout"),status=document.querySelector(".status");
const params=new URLSearchParams(location.search);
if(params.get("purchase")==="success"&&status){status.textContent="Payment completed. Check your inbox for your secure guide link.";history.replaceState({},document.title,location.pathname+"#buy");}
button?.addEventListener("click",async()=>{
 const c=window.FACELESS_FORTUNE_CONFIG||{};
 if(!c.supabaseUrl||!c.supabaseAnonKey){if(status)status.textContent="Secure checkout is being connected. Please check back shortly.";return;}
 button.disabled=true;button.setAttribute("aria-busy","true");if(status)status.textContent="Preparing secure checkout…";
 try{
  const r=await fetch(c.supabaseUrl.replace(/\/$/,"")+"/functions/v1/create-checkout",{method:"POST",headers:{"Content-Type":"application/json","apikey":c.supabaseAnonKey,"Authorization":"Bearer "+c.supabaseAnonKey},body:JSON.stringify({})});
  const data=await r.json();if(!r.ok||!data.url)throw new Error(data.error||"Checkout could not be started.");
  location.assign(data.url);
 }catch(e){if(status)status.textContent=e.message||"Please try again.";button.disabled=false;button.removeAttribute("aria-busy");}
});