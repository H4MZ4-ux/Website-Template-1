document.getElementById("year").textContent=new Date().getFullYear();
const menu=document.getElementById("menu"),nav=document.querySelector(".nav nav");
menu?.addEventListener("click",()=>nav.classList.toggle("open"));
nav?.querySelectorAll("a").forEach(a=>a.addEventListener("click",()=>nav.classList.remove("open")));
const button=document.querySelector(".checkout"),status=document.querySelector(".status");
button?.addEventListener("click",async()=>{
 const c=window.FACELESS_FORTUNE_CONFIG||{};
 if(!c.supabaseUrl||!c.supabaseAnonKey){status.textContent="Secure checkout is being connected. Please check back shortly.";return;}
 button.disabled=true;status.textContent="Preparing secure checkout…";
 try{
  const r=await fetch(c.supabaseUrl.replace(/\/$/,"")+"/functions/v1/create-checkout",{method:"POST",headers:{"Content-Type":"application/json","apikey":c.supabaseAnonKey,"Authorization":"Bearer "+c.supabaseAnonKey},body:JSON.stringify({origin:location.origin})});
  const data=await r.json();if(!r.ok||!data.url)throw new Error(data.error||"Checkout could not be started.");
  location.assign(data.url);
 }catch(e){status.textContent=e.message||"Please try again.";button.disabled=false;}
});