(function(){
  function rand(min,max){return Math.random()*(max-min)+min}
  function makeHeart(){
    var d=document.createElement('div'); d.className='heart'; d.style.fontSize=(rand(12,36))+'px'; d.style.left=(rand(2,98))+'%'; d.style.top=(rand(10,80))+'%'; d.style.color='rgba(212,175,55,'+rand(0.4,0.9)+')'; d.textContent='❤'; d.classList.add(Math.random()>0.5?'slow':'fast'); document.body.appendChild(d);
    setTimeout(function(){ d.remove() }, 8000);
  }
  setInterval(makeHeart, 1200);
})();


